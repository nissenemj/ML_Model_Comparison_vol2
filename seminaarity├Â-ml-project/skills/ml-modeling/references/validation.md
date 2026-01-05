# Validointiprotokollat

## Aikasarjojen validointi

### TimeSeriesSplit

Perinteinen k-fold CV ei sovellu aikasarjoille, koska se aiheuttaa data leakagen (tulevaisuuden data train-setissä).

```python
from sklearn.model_selection import TimeSeriesSplit
import numpy as np

def time_series_cv(model, X, y, n_splits=5):
    """Aikasarja-cross-validation."""
    
    tscv = TimeSeriesSplit(n_splits=n_splits)
    scores = {
        'rmse': [],
        'mae': [],
        'r2': []
    }
    
    for fold, (train_idx, test_idx) in enumerate(tscv.split(X)):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        scores['rmse'].append(np.sqrt(mean_squared_error(y_test, y_pred)))
        scores['mae'].append(mean_absolute_error(y_test, y_pred))
        scores['r2'].append(r2_score(y_test, y_pred))
        
        print(f"Fold {fold+1}: RMSE={scores['rmse'][-1]:.2f}, R²={scores['r2'][-1]:.3f}")
    
    return {k: (np.mean(v), np.std(v)) for k, v in scores.items()}
```

### Expanding Window

Kasvava training window, kiinteä test window.

```python
def expanding_window_cv(model, X, y, initial_train_size=0.5, test_size=12):
    """Expanding window cross-validation."""
    
    n = len(X)
    initial_idx = int(n * initial_train_size)
    scores = []
    
    for i in range(initial_idx, n - test_size, test_size):
        train_idx = range(0, i)
        test_idx = range(i, min(i + test_size, n))
        
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        scores.append({
            'train_end': i,
            'rmse': np.sqrt(mean_squared_error(y_test, y_pred)),
            'mae': mean_absolute_error(y_test, y_pred)
        })
    
    return pd.DataFrame(scores)
```

### Sliding Window

Kiinteä training window liikkuu ajan mukana.

```python
def sliding_window_cv(model, X, y, train_size=36, test_size=12, step=12):
    """Sliding window cross-validation."""
    
    n = len(X)
    scores = []
    
    for start in range(0, n - train_size - test_size + 1, step):
        train_idx = range(start, start + train_size)
        test_idx = range(start + train_size, start + train_size + test_size)
        
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        scores.append({
            'window_start': start,
            'rmse': np.sqrt(mean_squared_error(y_test, y_pred))
        })
    
    return pd.DataFrame(scores)
```

## Train/Validation/Test Split

### Aikaperustaiset jaot

```python
def temporal_split(df, date_col='date', train_end='2020-12-31', val_end='2021-12-31'):
    """Aikaperustainen jako."""
    
    train_mask = df[date_col] <= train_end
    val_mask = (df[date_col] > train_end) & (df[date_col] <= val_end)
    test_mask = df[date_col] > val_end
    
    return (
        df[train_mask],
        df[val_mask],
        df[test_mask]
    )
```

### Hyvinvointialue-stratifioitu jako

```python
from sklearn.model_selection import GroupShuffleSplit

def region_stratified_split(X, y, groups, test_size=0.2, random_state=42):
    """Alueryhmitetty jako - ei vuoda alueiden välillä."""
    
    gss = GroupShuffleSplit(n_splits=1, test_size=test_size, random_state=random_state)
    train_idx, test_idx = next(gss.split(X, y, groups))
    
    return (
        X.iloc[train_idx], X.iloc[test_idx],
        y.iloc[train_idx], y.iloc[test_idx]
    )
```

## Metriikat

### Laskentafunktiot

```python
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np

def calculate_metrics(y_true, y_pred):
    """Laske kaikki metriikat."""
    
    metrics = {
        'rmse': np.sqrt(mean_squared_error(y_true, y_pred)),
        'mae': mean_absolute_error(y_true, y_pred),
        'mape': np.mean(np.abs((y_true - y_pred) / y_true)) * 100,
        'r2': r2_score(y_true, y_pred),
        'median_ae': np.median(np.abs(y_true - y_pred))
    }
    
    # Suhteelliset metriikat
    mean_y = np.mean(y_true)
    metrics['rmse_pct'] = metrics['rmse'] / mean_y * 100
    metrics['mae_pct'] = metrics['mae'] / mean_y * 100
    
    return metrics

def print_metrics_table(metrics: dict):
    """Tulosta metriikat taulukkona."""
    
    print("\n" + "="*50)
    print(f"{'Metriikka':<20} {'Arvo':>15} {'Tavoite':>12}")
    print("="*50)
    print(f"{'RMSE':<20} {metrics['rmse']:>15.2f}")
    print(f"{'RMSE %':<20} {metrics['rmse_pct']:>14.1f}% {'< 10%':>12}")
    print(f"{'MAE':<20} {metrics['mae']:>15.2f}")
    print(f"{'MAE %':<20} {metrics['mae_pct']:>14.1f}% {'< 8%':>12}")
    print(f"{'MAPE':<20} {metrics['mape']:>14.1f}% {'< 15%':>12}")
    print(f"{'R²':<20} {metrics['r2']:>15.3f} {'> 0.70':>12}")
    print("="*50)
```

### SARIMAX-diagnostiikka

```python
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

def sarimax_diagnostics(results, lags=20):
    """SARIMAX-mallin diagnostiikka."""
    
    residuals = results.resid
    
    # Ljung-Box testi (residuaalien autokorrelaatio)
    lb_test = acorr_ljungbox(residuals, lags=[12, 24], return_df=True)
    print("Ljung-Box testi:")
    print(lb_test)
    
    # Normaalius (Jarque-Bera)
    from scipy import stats
    jb_stat, jb_pvalue = stats.jarque_bera(residuals)
    print(f"\nJarque-Bera: stat={jb_stat:.2f}, p={jb_pvalue:.4f}")
    
    # Visuaalinen diagnostiikka
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    
    # Residuaalit
    axes[0, 0].plot(residuals)
    axes[0, 0].set_title('Residuaalit')
    
    # Histogrammi
    axes[0, 1].hist(residuals, bins=30, density=True)
    axes[0, 1].set_title('Residuaalien jakauma')
    
    # ACF
    plot_acf(residuals, ax=axes[1, 0], lags=lags)
    
    # PACF
    plot_pacf(residuals, ax=axes[1, 1], lags=lags)
    
    plt.tight_layout()
    return fig
```

## Overfitting-tunnistus

```python
def detect_overfitting(train_scores, val_scores, threshold=0.15):
    """Tunnista overfitting."""
    
    gap = train_scores['r2'] - val_scores['r2']
    
    if gap > threshold:
        print(f"⚠️  VAROITUS: Mahdollinen overfitting")
        print(f"   Train R²: {train_scores['r2']:.3f}")
        print(f"   Val R²:   {val_scores['r2']:.3f}")
        print(f"   Ero:      {gap:.3f} (raja: {threshold})")
        return True
    
    print(f"✅ Ei merkittävää overfittingiä (ero: {gap:.3f})")
    return False
```

## Baseline-mallit

Aina vertaa ML-mallia yksinkertaisiin baselineihin:

```python
def baseline_models(y_train, y_test):
    """Laske baseline-mallit vertailuun."""
    
    baselines = {}
    
    # Keskiarvo
    mean_pred = np.full_like(y_test, y_train.mean())
    baselines['mean'] = calculate_metrics(y_test, mean_pred)
    
    # Edellinen arvo (naive)
    naive_pred = np.full_like(y_test, y_train.iloc[-1])
    baselines['naive'] = calculate_metrics(y_test, naive_pred)
    
    # Kausikeskiarvo (sama kuukausi edellisvuonna)
    # (riippuu datan rakenteesta)
    
    return baselines
```

## Raportointi

```python
def create_validation_report(model_name, metrics, baseline_metrics, cv_results):
    """Luo validointiraportti."""
    
    report = f"""
# Validointiraportti: {model_name}

## Suorituskyky (Test Set)

| Metriikka | Arvo | Baseline (mean) | Parannus |
|-----------|------|-----------------|----------|
| RMSE | {metrics['rmse']:.2f} | {baseline_metrics['mean']['rmse']:.2f} | {(1 - metrics['rmse']/baseline_metrics['mean']['rmse'])*100:.1f}% |
| MAE | {metrics['mae']:.2f} | {baseline_metrics['mean']['mae']:.2f} | {(1 - metrics['mae']/baseline_metrics['mean']['mae'])*100:.1f}% |
| R² | {metrics['r2']:.3f} | {baseline_metrics['mean']['r2']:.3f} | +{metrics['r2'] - baseline_metrics['mean']['r2']:.3f} |

## Cross-Validation

| Fold | RMSE | MAE | R² |
|------|------|-----|-----|
"""
    
    for i, fold in enumerate(cv_results):
        report += f"| {i+1} | {fold['rmse']:.2f} | {fold['mae']:.2f} | {fold['r2']:.3f} |\n"
    
    return report
```
