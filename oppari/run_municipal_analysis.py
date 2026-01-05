"""
KUNTA-ANALYYSI - Vain kuntatason data (region_id >= 100)

Sisaltaa:
1. Kuntasuodatus (ei HVA/maakunta-tasoa)
2. Korjattu feature engineering (shift(1))
3. Panel-aikasarja validointi (vuoden mukaan)
4. Sanity check -kokeet
5. Aluekohtaiset baseline-mallit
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
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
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
    """Fetch data and filter to MUNICIPALITIES ONLY (region_id >= 100)."""
    client = SotkanetClient()
    years = list(range(2015, 2024))

    indicators = {
        'esh_hoitojaksot': 2846,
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

    if result is not None:
        # FILTER TO MUNICIPALITIES ONLY (region_id >= 100)
        n_before = len(result)
        result = result[result['region_id'] >= 100]
        n_after = len(result)
        n_regions = result['region_id'].nunique()
        print(f"\n  KUNTASUODATUS: {n_before} -> {n_after} riviä ({n_regions} kuntaa)")

    return result


# =============================================================================
# FEATURE ENGINEERING (FIXED)
# =============================================================================

def create_features(df, include_target_derived=True):
    """
    Korjattu feature engineering.

    Args:
        include_target_derived: Jos False, ei sisällä kohdemuuttujasta johdettuja piirteitä
                               (sanity check -koetta varten)
    """
    df = df.copy()
    df = df.sort_values(['region_id', 'year'])

    # Aikapiirteet
    df['year_since_2015'] = df['year'] - 2015
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
    df['post_covid'] = (df['year'] >= 2022).astype(int)

    # Lag-piirteet kohdemuuttujasta (jos sallittu)
    if include_target_derived and 'esh_hoitojaksot' in df.columns:
        df['esh_lag1'] = df.groupby('region_id')['esh_hoitojaksot'].shift(1)
        df['esh_lag2'] = df.groupby('region_id')['esh_hoitojaksot'].shift(2)

        # Rolling mean WITH shift(1) - EI TIETOVUOTOA
        df['esh_rolling_mean_3'] = df.groupby('region_id')['esh_hoitojaksot'].transform(
            lambda x: x.rolling(3, min_periods=1).mean().shift(1)
        )

        # Diff lasketaan lag-arvoista
        df['esh_diff'] = df['esh_lag1'] - df['esh_lag2']

    # Lag-piirteet muista muuttujista
    for col in ['kuolleisuus', 'huoltosuhde']:
        if col in df.columns:
            df[f'{col}_lag1'] = df.groupby('region_id')[col].shift(1)

    return df


# =============================================================================
# PANEL TIME SERIES VALIDATION (YEAR-BASED)
# =============================================================================

def panel_time_series_cv(df, n_splits=5):
    """
    Panel-aikasarja CV: jako VUODEN mukaan, ei indeksin.

    Varmistaa:
    - Testijoukko = kaikki alueet samalta vuodelta
    - Train = vain aiemmat vuodet
    """
    years = sorted(df['year'].unique())

    # Fold-jako vuosittain
    # Fold 1: Train 2015-2017, Test 2018
    # Fold 2: Train 2015-2018, Test 2019
    # etc.

    folds = []
    min_train_years = 3

    for i in range(min_train_years, len(years)):
        train_years = years[:i]
        test_years = [years[i]]

        train_idx = df[df['year'].isin(train_years)].index.tolist()
        test_idx = df[df['year'].isin(test_years)].index.tolist()

        if len(train_idx) > 0 and len(test_idx) > 0:
            folds.append((train_idx, test_idx, train_years, test_years))

    return folds[:n_splits]


# =============================================================================
# MODEL EVALUATION
# =============================================================================

def calculate_metrics(y_true, y_pred, original_scale=True):
    """Calculate metrics, optionally in original scale."""
    mask = ~(np.isnan(y_true) | np.isnan(y_pred))
    y_true, y_pred = y_true[mask], y_pred[mask]

    if len(y_true) == 0:
        return {'RMSE': np.nan, 'R2': np.nan, 'MAE': np.nan, 'MAPE': np.nan}

    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)

    # MAPE (avoid division by zero)
    mape = np.mean(np.abs((y_true - y_pred) / np.maximum(y_true, 1e-10))) * 100

    return {'RMSE': rmse, 'R2': r2, 'MAE': mae, 'MAPE': mape}


def run_analysis(df, feature_cols, target_col, label=""):
    """Run panel time series CV with proper year-based splits."""
    results = []

    # Get folds
    folds = panel_time_series_cv(df, n_splits=5)

    print(f"\n  Panel CV folds:")
    for i, (_, _, train_yrs, test_yrs) in enumerate(folds):
        print(f"    Fold {i+1}: Train {train_yrs} -> Test {test_yrs}")

    # Models
    models = {
        'Mean': 'mean',
        'Naive_Global': 'naive_global',
        'Naive_Regional': 'naive_regional',  # Aluekohtainen!
        'Ridge': Pipeline([('scaler', StandardScaler()), ('ridge', Ridge(alpha=1.0))]),
        'RandomForest': RandomForestRegressor(n_estimators=100, max_depth=8, random_state=RANDOM_SEED),
    }
    if HAS_XGB:
        models['XGBoost'] = xgb.XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1,
                                              random_state=RANDOM_SEED, verbosity=0)
    if HAS_LGB:
        models['LightGBM'] = lgb.LGBMRegressor(n_estimators=100, max_depth=5, learning_rate=0.1,
                                                random_state=RANDOM_SEED, verbose=-1)

    for fold_idx, (train_idx, test_idx, train_yrs, test_yrs) in enumerate(folds):
        train_df = df.loc[train_idx]
        test_df = df.loc[test_idx]

        X_train = train_df[feature_cols].values
        y_train = train_df[target_col].values
        X_test = test_df[feature_cols].values
        y_test = test_df[target_col].values

        for name, model in models.items():
            try:
                if model == 'mean':
                    # Global mean baseline
                    y_pred = np.full(len(y_test), y_train.mean())

                elif model == 'naive_global':
                    # Global naive: last value from training
                    y_pred = np.full(len(y_test), y_train[-1])

                elif model == 'naive_regional':
                    # ALUEKOHTAINEN naive: edellisen vuoden arvo per alue
                    y_pred = []
                    for _, row in test_df.iterrows():
                        region = row['region_id']
                        # Hae viimeisin arvo tältä alueelta trainista
                        region_train = train_df[train_df['region_id'] == region]
                        if len(region_train) > 0:
                            last_val = region_train.iloc[-1][target_col]
                        else:
                            last_val = y_train.mean()
                        y_pred.append(last_val)
                    y_pred = np.array(y_pred)

                else:
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)

                metrics = calculate_metrics(y_test, y_pred)
                metrics['model'] = name
                metrics['fold'] = fold_idx + 1
                metrics['train_years'] = str(train_yrs)
                metrics['test_year'] = str(test_yrs)
                metrics['version'] = label
                results.append(metrics)

            except Exception as e:
                print(f"  {name} fold {fold_idx+1}: ERROR - {e}")

    return pd.DataFrame(results)


# =============================================================================
# SANITY CHECKS
# =============================================================================

def run_sanity_checks(df, target_col):
    """
    Sanity check -kokeet:
    1. Shuffle-placebo: sekoita y -> R² pitäisi romahtaa
    2. Malli ilman kohteesta johdettuja piirteitä
    3. Vain y(t-1) baseline
    """
    print("\n" + "=" * 70)
    print("SANITY CHECK -KOKEET")
    print("=" * 70)

    results = []

    # --- Koe 1: Shuffle-placebo ---
    print("\n1. SHUFFLE-PLACEBO (sekoitettu y)")
    df_shuffle = df.copy()
    # Sekoita y aluekohtaisesti (säilytä aluerakenne mutta sekoita vuodet)
    df_shuffle[target_col] = df_shuffle.groupby('region_id')[target_col].transform(
        lambda x: np.random.permutation(x.values)
    )

    df_shuffle_feat = create_features(df_shuffle, include_target_derived=True)
    exclude = ['region_id', 'year', target_col]
    features = [c for c in df_shuffle_feat.columns if c not in exclude
                and df_shuffle_feat[c].dtype in ['float64', 'int64']]

    df_shuffle_feat = df_shuffle_feat.dropna(subset=[target_col])
    df_shuffle_feat[features] = df_shuffle_feat[features].replace([np.inf, -np.inf], np.nan)
    imputer = SimpleImputer(strategy='median')
    df_shuffle_feat[features] = imputer.fit_transform(df_shuffle_feat[features])

    shuffle_results = run_analysis(df_shuffle_feat, features, target_col, "SHUFFLE")
    ridge_shuffle = shuffle_results[shuffle_results['model'] == 'Ridge']['R2'].mean()
    print(f"  Ridge R² (shuffle): {ridge_shuffle:.3f} (odotettu: ~0 tai negatiivinen)")
    results.append({'test': 'shuffle_placebo', 'R2': ridge_shuffle})

    # --- Koe 2: Ilman kohteesta johdettuja piirteitä ---
    print("\n2. MALLI ILMAN KOHTEESTA JOHDETTUJA PIIRTEITÄ")
    df_no_target = create_features(df, include_target_derived=False)
    features_no_target = [c for c in df_no_target.columns if c not in exclude
                          and df_no_target[c].dtype in ['float64', 'int64']
                          and 'esh' not in c.lower()]

    if len(features_no_target) > 0:
        df_no_target = df_no_target.dropna(subset=[target_col])
        df_no_target[features_no_target] = df_no_target[features_no_target].replace([np.inf, -np.inf], np.nan)
        df_no_target[features_no_target] = imputer.fit_transform(df_no_target[features_no_target])

        print(f"  Piirteet: {features_no_target}")
        no_target_results = run_analysis(df_no_target, features_no_target, target_col, "NO_TARGET_FEATURES")
        ridge_no_target = no_target_results[no_target_results['model'] == 'Ridge']['R2'].mean()
        print(f"  Ridge R² (ilman target-piirteitä): {ridge_no_target:.3f}")
        results.append({'test': 'no_target_features', 'R2': ridge_no_target})

    # --- Koe 3: Vain y(t-1) ---
    print("\n3. VAIN y(t-1) PIIRTEENÄ")
    df_lag_only = df.copy()
    df_lag_only = df_lag_only.sort_values(['region_id', 'year'])
    df_lag_only['esh_lag1'] = df_lag_only.groupby('region_id')[target_col].shift(1)
    df_lag_only = df_lag_only.dropna(subset=[target_col, 'esh_lag1'])

    lag_only_results = run_analysis(df_lag_only, ['esh_lag1'], target_col, "LAG1_ONLY")
    ridge_lag_only = lag_only_results[lag_only_results['model'] == 'Ridge']['R2'].mean()
    print(f"  Ridge R² (vain lag1): {ridge_lag_only:.3f}")
    results.append({'test': 'lag1_only', 'R2': ridge_lag_only})

    return pd.DataFrame(results)


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("=" * 70)
    print("KUNTA-ANALYYSI (region_id >= 100)")
    print("=" * 70)

    # Fetch and filter data
    raw_data = fetch_data()
    if raw_data is None or raw_data.empty:
        print("ERROR: Could not fetch data")
        return

    print(f"\nData: {raw_data.shape}")
    print(f"Kunnat: {raw_data['region_id'].nunique()}")
    print(f"Vuodet: {sorted(raw_data['year'].unique())}")

    TARGET = 'esh_hoitojaksot'

    # Create features
    df = create_features(raw_data, include_target_derived=True)
    exclude = ['region_id', 'year', TARGET]
    features = [c for c in df.columns if c not in exclude
                and df[c].dtype in ['float64', 'int64']]

    print(f"\nPiirteet ({len(features)}): {features}")

    # Prepare data
    df = df.dropna(subset=[TARGET])
    df[features] = df[features].replace([np.inf, -np.inf], np.nan)
    imputer = SimpleImputer(strategy='median')
    df[features] = imputer.fit_transform(df[features])

    print(f"Mallinnusdata: {df.shape}")

    # Run main analysis
    print("\n" + "=" * 70)
    print("PÄÄANALYYSI (korjattu, kuntadata)")
    print("=" * 70)

    results = run_analysis(df, features, TARGET, "MUNICIPAL_FIXED")

    # Summary
    print("\n" + "=" * 70)
    print("TULOKSET")
    print("=" * 70)

    summary = results.groupby('model').agg({
        'RMSE': ['mean', 'std'],
        'R2': ['mean', 'std'],
        'MAE': ['mean', 'std'],
        'MAPE': ['mean', 'std']
    }).round(3)
    summary.columns = ['_'.join(col) for col in summary.columns]
    summary = summary.sort_values('RMSE_mean')

    print("\n" + summary.to_string())

    # Friedman test
    print("\n" + "=" * 70)
    print("FRIEDMAN-TESTI")
    print("=" * 70)

    pivot = results.pivot(index='fold', columns='model', values='RMSE')
    if len(pivot) >= 3:
        try:
            stat, p = stats.friedmanchisquare(*[pivot[c].dropna().values for c in pivot.columns])
            print(f"  Chi-square: {stat:.3f}")
            print(f"  P-value: {p:.6f}")
            if p < 0.05:
                print("  => Mallien välillä tilastollisesti merkitsevä ero")
        except Exception as e:
            print(f"  Friedman test failed: {e}")

    # Run sanity checks
    sanity_results = run_sanity_checks(raw_data, TARGET)

    # Save results
    results.to_csv(OUTPUT_DIR / "cv_results_municipal.csv", index=False)
    summary.to_csv(OUTPUT_DIR / "model_comparison_municipal.csv")
    sanity_results.to_csv(OUTPUT_DIR / "sanity_checks.csv", index=False)

    print(f"\nTulokset tallennettu:")
    print(f"  - {OUTPUT_DIR / 'cv_results_municipal.csv'}")
    print(f"  - {OUTPUT_DIR / 'model_comparison_municipal.csv'}")
    print(f"  - {OUTPUT_DIR / 'sanity_checks.csv'}")

    # Final summary
    print("\n" + "=" * 70)
    print("YHTEENVETO")
    print("=" * 70)

    ridge_r2 = results[results['model'] == 'Ridge']['R2'].mean()
    naive_r2 = results[results['model'] == 'Naive_Regional']['R2'].mean()

    print(f"""
  KUNTADATA TULOKSET:
  - Kunnat: {raw_data['region_id'].nunique()}
  - Havaintoja: {len(df)}

  PARAS MALLI (Ridge):
  - R² = {ridge_r2:.3f}
  - Voittaa aluekohtaisen naiven: {ridge_r2 > naive_r2}

  SANITY CHECKS:
  - Shuffle R² = {sanity_results[sanity_results['test']=='shuffle_placebo']['R2'].values[0]:.3f} (ok jos ~0)
    """)


if __name__ == '__main__':
    main()
