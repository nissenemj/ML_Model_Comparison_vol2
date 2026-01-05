---
name: ml-modeling
description: Koneoppimismallinnus terveydenhuollon palvelutarpeen ennustamiseen. Käytä kun tarvitset aikasarjamallinnusta (SARIMAX), Gradient Boosting -malleja, validointiprotokollia, hyperparametrien optimointia tai feature engineeringiä terveysdata-analyysiin.
---

# ML Modeling Skill

Koneoppimismallinnus erikoissairaanhoidon palvelutarpeen ennustamiseen.

## Mallityypit

| Malli | Käyttö | Vahvuudet |
|-------|--------|-----------|
| SARIMAX | Aikasarjaennusteet | Kausivaihtelu, trendi |
| Gradient Boosting | Poikkileikkaus + piirteet | Epälineaarisuus, feature importance |
| Ensemble | Yhdistelmä | Robustius, tarkkuus |

## Nopea aloitus

### SARIMAX-malli

```python
from statsmodels.tsa.statespace.sarimax import SARIMAX
import pandas as pd

# ESH-käyntien ennustaminen
model = SARIMAX(
    y,                          # Aikasarja
    exog=X,                     # Ulkoiset muuttujat
    order=(1, 1, 1),           # (p, d, q)
    seasonal_order=(1, 1, 1, 12)  # Kuukausikausivaihtelu
)

results = model.fit(disp=False)
forecast = results.forecast(steps=12, exog=X_future)
```

### Gradient Boosting

```python
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import TimeSeriesSplit

model = GradientBoostingRegressor(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.05,
    random_state=42
)

# Aikasarja-CV
tscv = TimeSeriesSplit(n_splits=5)
for train_idx, test_idx in tscv.split(X):
    model.fit(X.iloc[train_idx], y.iloc[train_idx])
    score = model.score(X.iloc[test_idx], y.iloc[test_idx])
```

## Validointiprotokolla

```
|-------- Train (70%) --------|-- Val (15%) --|-- Test (15%) --|
|         2015-2020           |     2021      |      2022      |
```

### Metriikat

| Metriikka | Kaava | Tavoite |
|-----------|-------|---------|
| RMSE | √(Σ(y-ŷ)²/n) | < 10% keskiarvosta |
| MAE | Σ\|y-ŷ\|/n | < 8% keskiarvosta |
| MAPE | Σ\|y-ŷ\|/y/n | < 15% |
| R² | 1 - SS_res/SS_tot | > 0.70 |

## Feature Engineering

### Terveydenhuollon piirteet

```python
def create_healthcare_features(df: pd.DataFrame) -> pd.DataFrame:
    """Luo terveysalan piirteet."""
    
    # Ikärakenne
    df['elderly_ratio'] = df['pop_65plus'] / df['population']
    df['dependency_ratio'] = (df['pop_0_14'] + df['pop_65plus']) / df['pop_15_64']
    
    # Sairastavuus
    df['morbidity_normalized'] = df['morbidity_index'] / 100
    
    # Aikasarjapiirteet
    df['month'] = df['date'].dt.month
    df['quarter'] = df['date'].dt.quarter
    df['year'] = df['date'].dt.year
    
    return df
```

### Lag-piirteet

```python
def create_lag_features(df, col, lags=[1, 3, 6, 12]):
    for lag in lags:
        df[f'{col}_lag_{lag}'] = df.groupby('region')[col].shift(lag)
    return df
```

## Referenssit

- [validation.md](references/validation.md) - Validointiprotokollat
- [hyperparameters.md](references/hyperparameters.md) - Hyperparametrien optimointi
- [interpretation.md](references/interpretation.md) - Mallin tulkinta (SHAP)
