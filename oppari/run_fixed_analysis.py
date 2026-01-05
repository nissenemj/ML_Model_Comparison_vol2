"""
KORJATTU ML-ANALYYSI - Tietovuodon korjaus

Hakee datan Sotkanetista ja ajaa mallit OIKEIN (ilman tietovuotoa).
"""

import numpy as np
import pandas as pd
import requests
import time
import warnings
from pathlib import Path
from sklearn.model_selection import TimeSeriesSplit
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from scipy import stats

try:
    import xgboost as xgb
    HAS_XGB = True
except:
    HAS_XGB = False

try:
    import lightgbm as lgb
    HAS_LGB = True
except:
    HAS_LGB = False

warnings.filterwarnings('ignore')
RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)

# Output directory
OUTPUT_DIR = Path("outputs/tables")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# =============================================================================
# DATA FETCHING
# =============================================================================

class SotkanetClient:
    BASE_URL = "https://sotkanet.fi/rest/1.1"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 Thesis-Analysis",
            "Accept": "application/json"
        })

    def fetch_indicator(self, indicator_id, years):
        """Fetch single indicator with repeated years params."""
        years_params = "&".join([f"years={y}" for y in years])
        url = f"{self.BASE_URL}/json?indicator={indicator_id}&{years_params}&genders=total"

        try:
            response = self.session.get(url, timeout=60)
            response.raise_for_status()
            data = response.json()
            if not data:
                return pd.DataFrame()

            df = pd.DataFrame(data)
            df = df.rename(columns={'region': 'region_id', 'indicator': 'indicator_id'})
            for col in ['region_id', 'year', 'value']:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
            return df[['region_id', 'year', 'value']].dropna()

        except Exception as e:
            print(f"  Error fetching {indicator_id}: {e}")
            return pd.DataFrame()


def fetch_data():
    """Fetch all required indicators."""
    client = SotkanetClient()
    years = list(range(2015, 2024))

    indicators = {
        'esh_hoitojaksot': 2846,  # Target
        'vaesto': 127,
        'vaesto_65plus': 181,
        'huoltosuhde': 169,
        'kuolleisuus': 186,
        'pth_kaynnt': 1552,
    }

    print("Fetching data from Sotkanet...")
    result = None

    for name, ind_id in indicators.items():
        print(f"  {name} (ID: {ind_id})...", end=" ", flush=True)
        df = client.fetch_indicator(ind_id, years)

        if df.empty:
            print("FAILED")
            continue

        df = df.rename(columns={'value': name})
        print(f"OK ({len(df)} rows)")

        if result is None:
            result = df
        else:
            result = result.merge(df[['region_id', 'year', name]],
                                  on=['region_id', 'year'], how='outer')
        time.sleep(0.3)

    return result


# =============================================================================
# FEATURE ENGINEERING (FIXED!)
# =============================================================================

def create_features_FIXED(df):
    """
    KORJATTU feature engineering - EI TIETOVUOTOA!

    Kriittinen korjaus:
    - Rolling mean: .shift(1) LISÄTTY jotta keskiarvo ei sisällä nykyhetkeä
    - Diff/pct_change: lasketaan LAG-arvoista
    """
    df = df.copy()
    df = df.sort_values(['region_id', 'year'])

    # Aikapiirteet (OK)
    df['year_since_2015'] = df['year'] - 2015
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
    df['post_covid'] = (df['year'] >= 2022).astype(int)

    # Lag-piirteet (OK - käyttää vain menneisyyttä)
    for col in ['esh_hoitojaksot', 'kuolleisuus']:
        if col in df.columns:
            df[f'{col}_lag1'] = df.groupby('region_id')[col].shift(1)
            df[f'{col}_lag2'] = df.groupby('region_id')[col].shift(2)

    # KORJATTU Rolling mean: shift(1) LISÄTTY!
    # Ennustettaessa vuotta t, käytetään keskiarvoa vuosilta t-1, t-2, t-3
    if 'esh_hoitojaksot' in df.columns:
        df['esh_rolling_mean_3'] = df.groupby('region_id')['esh_hoitojaksot'].transform(
            lambda x: x.rolling(3, min_periods=1).mean().shift(1)  # <-- SHIFT LISÄTTY!
        )

    # KORJATTU Diff: lasketaan lag-arvoista (ei vuodesta t)
    if 'esh_hoitojaksot_lag1' in df.columns and 'esh_hoitojaksot_lag2' in df.columns:
        df['esh_diff'] = df['esh_hoitojaksot_lag1'] - df['esh_hoitojaksot_lag2']

    return df


def create_features_WRONG(df):
    """
    VIRHEELLINEN feature engineering - TIETOVUOTO!
    (Demonstraatio - näin alkuperäinen koodi toimi)
    """
    df = df.copy()
    df = df.sort_values(['region_id', 'year'])

    df['year_since_2015'] = df['year'] - 2015
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
    df['post_covid'] = (df['year'] >= 2022).astype(int)

    for col in ['esh_hoitojaksot', 'kuolleisuus']:
        if col in df.columns:
            df[f'{col}_lag1'] = df.groupby('region_id')[col].shift(1)
            df[f'{col}_lag2'] = df.groupby('region_id')[col].shift(2)

    # VIRHE: Ei shift(1)! Rolling mean sisältää ennustettavan vuoden!
    if 'esh_hoitojaksot' in df.columns:
        df['esh_rolling_mean_3'] = df.groupby('region_id')['esh_hoitojaksot'].transform(
            lambda x: x.rolling(3, min_periods=1).mean()  # <-- SHIFT PUUTTUU!
        )

    # VIRHE: diff() käyttää nykyhetkeä
    if 'esh_hoitojaksot' in df.columns:
        df['esh_diff'] = df.groupby('region_id')['esh_hoitojaksot'].diff()

    return df


# =============================================================================
# MODEL EVALUATION
# =============================================================================

def calculate_metrics(y_true, y_pred):
    mask = ~(np.isnan(y_true) | np.isnan(y_pred))
    y_true, y_pred = y_true[mask], y_pred[mask]
    if len(y_true) == 0:
        return {'RMSE': np.nan, 'R2': np.nan, 'MAE': np.nan}
    return {
        'RMSE': np.sqrt(mean_squared_error(y_true, y_pred)),
        'R2': r2_score(y_true, y_pred),
        'MAE': np.mean(np.abs(y_true - y_pred))
    }


def run_cv(df, feature_cols, target_col, label=""):
    """Run TimeSeriesSplit CV."""
    results = []
    df = df.sort_values('year')
    tscv = TimeSeriesSplit(n_splits=5)

    models = {
        'Naive': 'naive',
        'Mean': 'mean',
        'Ridge': Pipeline([('scaler', StandardScaler()), ('ridge', Ridge(alpha=1.0))]),
        'RandomForest': RandomForestRegressor(n_estimators=100, max_depth=8, random_state=RANDOM_SEED),
    }
    if HAS_XGB:
        models['XGBoost'] = xgb.XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=RANDOM_SEED, verbosity=0)
    if HAS_LGB:
        models['LightGBM'] = lgb.LGBMRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=RANDOM_SEED, verbose=-1)

    for fold, (train_idx, test_idx) in enumerate(tscv.split(df)):
        train_df = df.iloc[train_idx]
        test_df = df.iloc[test_idx]

        X_train = train_df[feature_cols]
        y_train = train_df[target_col]
        X_test = test_df[feature_cols]
        y_test = test_df[target_col]

        for name, model in models.items():
            try:
                if model == 'naive':
                    y_pred = np.full(len(y_test), y_train.iloc[-1])
                elif model == 'mean':
                    y_pred = np.full(len(y_test), y_train.mean())
                else:
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)

                metrics = calculate_metrics(y_test.values, y_pred)
                metrics['model'] = name
                metrics['fold'] = fold + 1
                metrics['version'] = label
                results.append(metrics)
            except Exception as e:
                print(f"  {name} fold {fold+1}: ERROR - {e}")

    return pd.DataFrame(results)


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("=" * 70)
    print("TIETOVUODON KORJAUS - VERTAILU")
    print("=" * 70)

    # Fetch data
    raw_data = fetch_data()
    if raw_data is None or raw_data.empty:
        print("ERROR: Could not fetch data")
        return

    print(f"\nData loaded: {raw_data.shape}")
    print(f"Columns: {raw_data.columns.tolist()}")

    TARGET = 'esh_hoitojaksot'

    # ----- RUN WITH WRONG FEATURES (data leakage) -----
    print("\n" + "=" * 70)
    print("1. VIRHEELLISET PIIRTEET (tietovuoto)")
    print("=" * 70)

    df_wrong = create_features_WRONG(raw_data)
    exclude = ['region_id', 'year', TARGET]
    features_wrong = [c for c in df_wrong.columns if c not in exclude and df_wrong[c].dtype in ['float64', 'int64']]

    df_wrong = df_wrong.dropna(subset=[TARGET])
    df_wrong[features_wrong] = df_wrong[features_wrong].replace([np.inf, -np.inf], np.nan)
    imputer = SimpleImputer(strategy='median')
    df_wrong[features_wrong] = imputer.fit_transform(df_wrong[features_wrong])

    print(f"Features: {features_wrong}")
    results_wrong = run_cv(df_wrong, features_wrong, TARGET, "WRONG (leakage)")

    # ----- RUN WITH FIXED FEATURES (no leakage) -----
    print("\n" + "=" * 70)
    print("2. KORJATUT PIIRTEET (ei tietovuotoa)")
    print("=" * 70)

    df_fixed = create_features_FIXED(raw_data)
    features_fixed = [c for c in df_fixed.columns if c not in exclude and df_fixed[c].dtype in ['float64', 'int64']]

    df_fixed = df_fixed.dropna(subset=[TARGET])
    df_fixed[features_fixed] = df_fixed[features_fixed].replace([np.inf, -np.inf], np.nan)
    df_fixed[features_fixed] = imputer.fit_transform(df_fixed[features_fixed])

    print(f"Features: {features_fixed}")
    results_fixed = run_cv(df_fixed, features_fixed, TARGET, "FIXED (no leakage)")

    # ----- COMPARE RESULTS -----
    print("\n" + "=" * 70)
    print("TULOSTEN VERTAILU")
    print("=" * 70)

    all_results = pd.concat([results_wrong, results_fixed])

    comparison = all_results.groupby(['version', 'model']).agg({
        'RMSE': ['mean', 'std'],
        'R2': ['mean', 'std']
    }).round(3)
    comparison.columns = ['_'.join(col) for col in comparison.columns]

    print("\n" + comparison.to_string())

    # Summary table
    print("\n" + "=" * 70)
    print("YHTEENVETO: Ridge-mallin tulokset")
    print("=" * 70)

    ridge_wrong = results_wrong[results_wrong['model'] == 'Ridge']
    ridge_fixed = results_fixed[results_fixed['model'] == 'Ridge']

    print(f"\n  VIRHEELLINEN (tietovuoto):")
    print(f"    R² = {ridge_wrong['R2'].mean():.3f} (±{ridge_wrong['R2'].std():.3f})")
    print(f"    RMSE = {ridge_wrong['RMSE'].mean():.3f}")

    print(f"\n  KORJATTU (ei vuotoa):")
    print(f"    R² = {ridge_fixed['R2'].mean():.3f} (±{ridge_fixed['R2'].std():.3f})")
    print(f"    RMSE = {ridge_fixed['RMSE'].mean():.3f}")

    print(f"\n  MUUTOS:")
    r2_drop = ridge_wrong['R2'].mean() - ridge_fixed['R2'].mean()
    print(f"    R² laski: {r2_drop:.3f} ({r2_drop/ridge_wrong['R2'].mean()*100:.1f}%)")

    # Save
    all_results.to_csv(OUTPUT_DIR / "cv_comparison_leakage.csv", index=False)
    print(f"\nResults saved to: {OUTPUT_DIR / 'cv_comparison_leakage.csv'}")

    # Friedman test for FIXED results
    print("\n" + "=" * 70)
    print("FRIEDMAN-TESTI (korjatut tulokset)")
    print("=" * 70)

    pivot = results_fixed.pivot(index='fold', columns='model', values='RMSE')
    if len(pivot) >= 3:
        try:
            stat, p = stats.friedmanchisquare(*[pivot[c].values for c in pivot.columns])
            print(f"  Chi-square: {stat:.3f}")
            print(f"  P-value: {p:.6f}")
            if p < 0.05:
                print("  => Mallien välillä tilastollisesti merkitsevä ero")
        except:
            pass


if __name__ == '__main__':
    main()
