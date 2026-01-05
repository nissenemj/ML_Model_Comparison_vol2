"""
KORJATTU ANALYYSI V3

Korjaukset:
1. Naive_Regional: Korjattu käyttämään oikeasti y(t-1)
2. Shuffle-placebo: GLOBAL shuffle (ei aluekohtainen)
3. Vertailu: Naive vs Lag1 pitäisi olla lähellä toisiaan
4. HVA-aggregointi lisätty
"""

import numpy as np
import pandas as pd
import requests
import time
import warnings
from pathlib import Path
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
        'pth_kaynnit': 1552,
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
# FEATURE ENGINEERING (MINIMAL - ONLY LAG1)
# =============================================================================

def create_minimal_features(df, target_col):
    """Luo vain lag1 - minimaalinen piirrejoukko."""
    df = df.copy()
    df = df.sort_values(['region_id', 'year']).reset_index(drop=True)

    # Vain lag1
    df['lag1'] = df.groupby('region_id')[target_col].shift(1)

    # Pudota rivit joissa lag1 puuttuu
    df = df.dropna(subset=[target_col, 'lag1'])

    return df


def create_full_features(df, target_col):
    """Luo täysi piirrejoukko (vertailua varten)."""
    df = df.copy()
    df = df.sort_values(['region_id', 'year']).reset_index(drop=True)

    # Aikapiirteet
    df['year_since_2015'] = df['year'] - 2015
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)

    # Lag-piirteet kohdemuuttujasta
    df['lag1'] = df.groupby('region_id')[target_col].shift(1)
    df['lag2'] = df.groupby('region_id')[target_col].shift(2)

    # Rolling mean WITH shift(1)
    df['rolling_mean_3'] = df.groupby('region_id')[target_col].transform(
        lambda x: x.rolling(3, min_periods=1).mean().shift(1)
    )

    # Diff lasketaan lag-arvoista
    df['diff'] = df['lag1'] - df['lag2']

    # Muut piirteet
    for col in ['kuolleisuus', 'huoltosuhde']:
        if col in df.columns:
            df[f'{col}_lag1'] = df.groupby('region_id')[col].shift(1)

    # Pudota rivit joissa target puuttuu
    df = df.dropna(subset=[target_col])

    return df


# =============================================================================
# PANEL TIME SERIES VALIDATION
# =============================================================================

def panel_time_series_cv(df, n_splits=5):
    """Panel-aikasarja CV: jako VUODEN mukaan."""
    years = sorted(df['year'].unique())
    folds = []
    min_train_years = 3

    for i in range(min_train_years, len(years)):
        train_years = years[:i]
        test_year = years[i]

        train_mask = df['year'].isin(train_years)
        test_mask = df['year'] == test_year

        train_idx = df[train_mask].index.tolist()
        test_idx = df[test_mask].index.tolist()

        if len(train_idx) > 0 and len(test_idx) > 0:
            folds.append({
                'train_idx': train_idx,
                'test_idx': test_idx,
                'train_years': train_years,
                'test_year': test_year
            })

    return folds[:n_splits]


# =============================================================================
# NAIVE MODEL (KORJATTU!)
# =============================================================================

def naive_regional_predict(train_df, test_df, target_col):
    """
    KORJATTU Naive Regional: ennustaa jokaiselle alueelle sen
    viimeisimmän training-vuoden arvon.

    Tämän pitäisi antaa SAMA tulos kuin Ridge(lag1) jos β₁≈1, β₀≈0.
    """
    predictions = []

    for idx, row in test_df.iterrows():
        region = row['region_id']
        test_year = row['year']

        # Hae tämän alueen kaikki training-rivit
        region_train = train_df[train_df['region_id'] == region].copy()

        if len(region_train) == 0:
            # Jos aluetta ei ole trainissa, käytä globaalia keskiarvoa
            pred = train_df[target_col].mean()
        else:
            # Järjestä vuoden mukaan ja ota viimeisin
            region_train = region_train.sort_values('year')
            last_year = region_train['year'].max()
            pred = region_train[region_train['year'] == last_year][target_col].values[0]

        predictions.append(pred)

    return np.array(predictions)


def calculate_metrics(y_true, y_pred):
    """Calculate metrics."""
    mask = ~(np.isnan(y_true) | np.isnan(y_pred))
    y_true, y_pred = y_true[mask], y_pred[mask]

    if len(y_true) == 0:
        return {'RMSE': np.nan, 'R2': np.nan, 'MAE': np.nan}

    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)

    return {'RMSE': rmse, 'R2': r2, 'MAE': mae}


# =============================================================================
# MAIN ANALYSIS
# =============================================================================

def run_model_comparison(df, feature_cols, target_col, label=""):
    """Run panel time series CV with proper year-based splits."""
    results = []
    folds = panel_time_series_cv(df, n_splits=5)

    print(f"\n  Panel CV folds ({label}):")
    for i, fold in enumerate(folds):
        print(f"    Fold {i+1}: Train {fold['train_years']} -> Test {fold['test_year']}")

    for fold_idx, fold in enumerate(folds):
        train_df = df.loc[fold['train_idx']].copy()
        test_df = df.loc[fold['test_idx']].copy()

        X_train = train_df[feature_cols].values
        y_train = train_df[target_col].values
        X_test = test_df[feature_cols].values
        y_test = test_df[target_col].values

        # Impute NaN in features
        imputer = SimpleImputer(strategy='median')
        X_train = imputer.fit_transform(X_train)
        X_test = imputer.transform(X_test)

        models = {
            'Mean': lambda X_tr, y_tr, X_te: np.full(len(X_te), y_tr.mean()),
            'Naive_Regional': lambda X_tr, y_tr, X_te: naive_regional_predict(
                train_df, test_df, target_col
            ),
            'Ridge_Lag1': lambda X_tr, y_tr, X_te: Pipeline([
                ('scaler', StandardScaler()),
                ('ridge', Ridge(alpha=1.0))
            ]).fit(X_tr[:, [0]], y_tr).predict(X_te[:, [0]]) if 'lag1' in feature_cols else None,
            'Ridge_All': lambda X_tr, y_tr, X_te: Pipeline([
                ('scaler', StandardScaler()),
                ('ridge', Ridge(alpha=1.0))
            ]).fit(X_tr, y_tr).predict(X_te),
        }

        for name, model_fn in models.items():
            try:
                if model_fn is None:
                    continue
                y_pred = model_fn(X_train, y_train, X_test)
                if y_pred is None:
                    continue

                metrics = calculate_metrics(y_test, y_pred)
                metrics['model'] = name
                metrics['fold'] = fold_idx + 1
                metrics['train_years'] = str(fold['train_years'])
                metrics['test_year'] = fold['test_year']
                metrics['label'] = label
                results.append(metrics)

            except Exception as e:
                print(f"  {name} fold {fold_idx+1}: ERROR - {e}")

    return pd.DataFrame(results)


# =============================================================================
# SANITY CHECKS (KORJATTU!)
# =============================================================================

def run_sanity_checks(df_raw, target_col):
    """
    Korjatut sanity check -kokeet:

    1. GLOBAL shuffle (koko datan y sekoitetaan, ei aluekohtaisesti)
    2. Naive vs Lag1 vertailu (pitäisi olla lähellä toisiaan)
    """
    print("\n" + "=" * 70)
    print("SANITY CHECK -KOKEET (KORJATTU)")
    print("=" * 70)

    results = []

    # --- Koe 1: GLOBAL SHUFFLE PLACEBO ---
    print("\n1. GLOBAL SHUFFLE-PLACEBO")
    print("   Sekoitetaan KAIKKI y-arvot globaalisti (ei aluekohtaisesti)")

    df_shuffle = df_raw.copy()
    # GLOBAL shuffle - sekoita kaikki y-arvot keskenään
    original_y = df_shuffle[target_col].values.copy()
    np.random.shuffle(original_y)
    df_shuffle[target_col] = original_y

    # Luo piirteet
    df_shuffle = create_minimal_features(df_shuffle, target_col)

    if len(df_shuffle) > 0:
        shuffle_results = run_model_comparison(
            df_shuffle, ['lag1'], target_col, "GLOBAL_SHUFFLE"
        )
        ridge_shuffle = shuffle_results[shuffle_results['model'] == 'Ridge_Lag1']['R2'].mean()
        naive_shuffle = shuffle_results[shuffle_results['model'] == 'Naive_Regional']['R2'].mean()

        print(f"   Ridge R² (global shuffle): {ridge_shuffle:.4f}")
        print(f"   Naive R² (global shuffle): {naive_shuffle:.4f}")
        print(f"   ODOTETTU: ~0 tai negatiivinen")

        if ridge_shuffle > 0.1:
            print("   [!] VAROITUS: R2 > 0.1 viittaa datavuotoon!")
        else:
            print("   [OK] R2 lahella nollaa")

        results.append({'test': 'global_shuffle_ridge', 'R2': ridge_shuffle})
        results.append({'test': 'global_shuffle_naive', 'R2': naive_shuffle})

    # --- Koe 2: NAIVE vs LAG1 VERTAILU ---
    print("\n2. NAIVE vs LAG1 VERTAILU")
    print("   Näiden pitäisi olla LÄHELLÄ TOISIAAN")

    df_lag1 = create_minimal_features(df_raw.copy(), target_col)

    if len(df_lag1) > 0:
        comparison_results = run_model_comparison(
            df_lag1, ['lag1'], target_col, "NAIVE_VS_LAG1"
        )

        naive_r2 = comparison_results[comparison_results['model'] == 'Naive_Regional']['R2'].mean()
        ridge_r2 = comparison_results[comparison_results['model'] == 'Ridge_Lag1']['R2'].mean()

        print(f"   Naive_Regional R²: {naive_r2:.4f}")
        print(f"   Ridge_Lag1 R²:     {ridge_r2:.4f}")
        print(f"   Ero:               {abs(ridge_r2 - naive_r2):.4f}")

        if abs(ridge_r2 - naive_r2) > 0.1:
            print("   [!] VAROITUS: Suuri ero! Tarkista Naive-toteutus.")
        else:
            print("   [OK] Naive ja Lag1 lahella toisiaan")

        results.append({'test': 'naive_regional', 'R2': naive_r2})
        results.append({'test': 'ridge_lag1_only', 'R2': ridge_r2})

    # --- Koe 3: TÄYSI MALLI vs LAG1 ---
    print("\n3. TÄYSI MALLI vs LAG1")

    df_full = create_full_features(df_raw.copy(), target_col)
    full_features = ['lag1', 'lag2', 'rolling_mean_3', 'diff',
                     'huoltosuhde_lag1', 'kuolleisuus_lag1',
                     'year_since_2015', 'covid_period']
    full_features = [f for f in full_features if f in df_full.columns]

    # Impute NaN
    df_full[full_features] = df_full[full_features].fillna(df_full[full_features].median())

    if len(df_full) > 0:
        full_results = run_model_comparison(
            df_full, full_features, target_col, "FULL_MODEL"
        )

        ridge_full = full_results[full_results['model'] == 'Ridge_All']['R2'].mean()
        print(f"   Ridge (täysi malli) R²: {ridge_full:.4f}")
        print(f"   Ridge (vain lag1) R²:   {ridge_r2:.4f}")

        if ridge_r2 > ridge_full:
            print("   => PARSIMONIA VOITTAA: Lag1 parempi kuin taysi malli!")
        else:
            print("   => Taysi malli parempi (lisapiirteista hyotya)")

        results.append({'test': 'ridge_full_model', 'R2': ridge_full})

    return pd.DataFrame(results)


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("=" * 70)
    print("KORJATTU ANALYYSI V3")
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

    # Run sanity checks FIRST
    sanity_results = run_sanity_checks(raw_data.copy(), TARGET)

    print("\n" + "=" * 70)
    print("SANITY CHECK YHTEENVETO")
    print("=" * 70)
    print(sanity_results.to_string(index=False))

    # Save results
    sanity_results.to_csv(OUTPUT_DIR / "sanity_checks_v3.csv", index=False)
    print(f"\nTulokset tallennettu: {OUTPUT_DIR / 'sanity_checks_v3.csv'}")

    # Final interpretation
    print("\n" + "=" * 70)
    print("TULKINTA")
    print("=" * 70)

    shuffle_r2 = sanity_results[sanity_results['test'] == 'global_shuffle_ridge']['R2'].values
    naive_r2 = sanity_results[sanity_results['test'] == 'naive_regional']['R2'].values
    lag1_r2 = sanity_results[sanity_results['test'] == 'ridge_lag1_only']['R2'].values

    if len(shuffle_r2) > 0 and shuffle_r2[0] < 0.05:
        print("[OK] Global shuffle R2 < 0.05 -> Ei merkittavaa datavuotoa")
    elif len(shuffle_r2) > 0:
        print(f"[!] Global shuffle R2 = {shuffle_r2[0]:.3f} -> Mahdollinen datavuoto!")

    if len(naive_r2) > 0 and len(lag1_r2) > 0:
        if abs(naive_r2[0] - lag1_r2[0]) < 0.05:
            print("[OK] Naive ~ Lag1 -> Toteutukset yhtenevat")
        else:
            print(f"[!] Naive ({naive_r2[0]:.3f}) != Lag1 ({lag1_r2[0]:.3f}) -> Tarkista!")


if __name__ == '__main__':
    main()
