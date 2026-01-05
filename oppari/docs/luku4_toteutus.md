# 4. TOTEUTUS

Tässä luvussa kuvataan tutkimuksen tekninen toteutus. Ensin esitellään käytetty tekninen ympäristö, jonka jälkeen käydään läpi ETL-prosessi, mallinnusputki ja ennusteiden generointi.

## 4.1 Tekninen ympäristö

### 4.1.1 Ohjelmointikieli ja ympäristö

Tutkimus toteutettiin Python 3.11+ -ympäristössä. Kehitysalustoina käytettiin:

- **Jupyter Notebook**: Interaktiivinen kehitys ja visualisoinnit
- **Google Colab**: Pilviympäristö GPU-laskentaan (LSTM-mallille)
- **VS Code**: Python-skriptien kehitys

### 4.1.2 Kirjastot

**Taulukko 4.1.** Käytetyt Python-kirjastot

| Kirjasto | Versio | Käyttötarkoitus |
|----------|--------|-----------------|
| pandas | 2.0+ | Datan käsittely |
| numpy | 1.24+ | Numeerinen laskenta |
| scikit-learn | 1.3+ | ML-mallit, validointi |
| statsmodels | 0.14+ | SARIMAX |
| xgboost | 2.0+ | XGBoost |
| lightgbm | 4.0+ | LightGBM |
| tensorflow | 2.14+ | LSTM |
| shap | 0.43+ | Mallin tulkinta |
| requests | 2.31+ | API-kutsut |
| matplotlib | 3.7+ | Visualisoinnit |

### 4.1.3 Laitteisto

Mallinnus suoritettiin:
- **CPU**: Intel Core i7 (paikallinen)
- **GPU**: NVIDIA T4 (Colab, LSTM:lle)
- **RAM**: 16 GB

## 4.2 ETL-prosessi

### 4.2.1 Datan keruu: SotkanetClient

Datan keruu toteutettiin ohjelmallisesti Sotkanet REST API:n kautta. API käyttää toistettuja `years`-parametreja:

```python
class SotkanetClient:
    """THL Sotkanet API -asiakas."""

    BASE_URL = "https://sotkanet.fi/rest/1.1"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 Thesis-ML-Analysis",
            "Accept": "application/json"
        })

    def get_indicator_data(
        self,
        indicator_id: int,
        years: list
    ) -> pd.DataFrame:
        """Hae indikaattorin data."""

        # API vaatii years-parametrin toistamisen
        params = [("indicator", indicator_id), ("genders", "total")]
        for y in years:
            params.append(("years", y))

        response = self.session.get(
            f"{self.BASE_URL}/json",
            params=params,
            timeout=30
        )
        response.raise_for_status()

        return pd.DataFrame(response.json())
```

**Huomio**: Sotkanet API ei hyväksy pilkulla erotettuja vuosia (`years=2020,2021`), vaan vaatii erilliset parametrit (`years=2020&years=2021`).

### 4.2.2 Datan puhdistus

Puuttuvat arvot käsiteltiin aluekohtaisesti säilyttäen aikasarjan jatkuvuus:

```python
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Käsittele puuttuvat arvot."""

    # Aluekohtainen forward-fill ja backward-fill
    df = df.sort_values(["region_id", "year"])
    df = df.groupby("region_id").apply(
        lambda x: x.ffill().bfill()
    ).reset_index(drop=True)

    # Täytä jäljelle jääneet nollalla
    df = df.fillna(0)

    return df
```

Forward-fill täyttää puuttuvat arvot edellisen vuoden arvolla, backward-fill ensimmäisten vuosien puuttuvat arvot seuraavalla saatavilla olevalla arvolla. Tämä säilyttää aikasarjan luonteen eikä vuoda tulevaisuuden tietoa.

### 4.2.3 Datan yhdistäminen

Indikaattorit yhdistettiin region_id- ja year-avaimilla:

```python
def merge_indicators(
    target_df: pd.DataFrame,
    feature_dfs: list[pd.DataFrame]
) -> pd.DataFrame:
    """Yhdistä indikaattorit yhdeksi DataFrameksi."""

    merged = target_df.copy()

    for df in feature_dfs:
        merged = merged.merge(
            df,
            on=["region_id", "year"],
            how="left"
        )

    return merged
```

### 4.2.4 Välimuistitus

Toistuvien API-kutsujen välttämiseksi data välimuistitettiin Parquet-tiedostoihin:

```python
CACHE_DIR = Path("data/raw")

def cached_fetch(indicator_id: int, years: list) -> pd.DataFrame:
    """Hae data välimuistista tai API:sta."""

    cache_key = f"ind_{indicator_id}_{min(years)}_{max(years)}"
    cache_path = CACHE_DIR / f"{cache_key}.parquet"

    if cache_path.exists():
        return pd.read_parquet(cache_path)

    df = client.get_indicator_data(indicator_id, years)
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(cache_path)

    return df
```

## 4.3 Mallinnusputki

### 4.3.1 Piirteiden muodostaminen

Piirteiden muodostaminen toteutettiin yhtenäisellä funktiolla:

```python
def create_healthcare_features(df: pd.DataFrame) -> pd.DataFrame:
    """Luo terveysalan piirteet."""

    df = df.copy()
    df = df.sort_values(["region_id", "year"])

    # Ikärakenne
    df['elderly_ratio'] = df['ind_181'] / 100
    df['child_ratio'] = df['ind_175'] / 100

    # Sairastavuus normalisoitu
    df['morbidity_normalized'] = df['ind_244'] / 100

    # Aikasarjapiirteet
    df['year_since_2017'] = df['year'] - 2017
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
    df['post_covid'] = (df['year'] >= 2022).astype(int)

    # Rolling mean
    df['esh_rolling_mean_3'] = df.groupby('region_id')['esh_hoitojaksot'].transform(
        lambda x: x.rolling(3, min_periods=1).mean()
    )

    # Differenssi
    df['esh_diff'] = df.groupby('region_id')['esh_hoitojaksot'].diff()
    df['esh_pct_change'] = df.groupby('region_id')['esh_hoitojaksot'].pct_change()

    # Lag-piirteet
    for lag in [1, 2]:
        df[f'esh_lag{lag}'] = df.groupby('region_id')['esh_hoitojaksot'].shift(lag)

    return df
```

### 4.3.2 Train/Test Split

Aikasarjaristvalidointi toteutettiin TimeSeriesSplit-luokalla:

```python
from sklearn.model_selection import TimeSeriesSplit

def evaluate_model(model, X, y, n_splits=5):
    """Evaluoi malli TimeSeriesSplit-validoinnilla."""

    tscv = TimeSeriesSplit(n_splits=n_splits)
    scores = []

    for fold, (train_idx, test_idx) in enumerate(tscv.split(X)):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)

        scores.append({'fold': fold, 'rmse': rmse, 'r2': r2})

    return pd.DataFrame(scores)
```

### 4.3.3 Mallien koulutus

Kaikille malleille toteutettiin yhtenäinen rajapinta:

```python
MODELS = {
    'Ridge': Ridge(alpha=1.0),
    'RandomForest': RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42
    ),
    'XGBoost': XGBRegressor(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.05,
        random_state=42
    ),
    'LightGBM': LGBMRegressor(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.05,
        random_state=42
    )
}

results = {}
for name, model in MODELS.items():
    scores = evaluate_model(model, X, y)
    results[name] = scores
```

### 4.3.4 Hyperparametrit

**Taulukko 4.2.** Käytetyt hyperparametrit

| Malli | Hyperparametri | Arvo |
|-------|----------------|------|
| Ridge | alpha | 1.0 |
| Random Forest | n_estimators | 100 |
| | max_depth | 10 |
| XGBoost | n_estimators | 200 |
| | max_depth | 5 |
| | learning_rate | 0.05 |
| LightGBM | n_estimators | 200 |
| | max_depth | 5 |
| | learning_rate | 0.05 |
| SARIMAX | order | (1, 1, 1) |
| LSTM | units | 50 |
| | epochs | 100 |

Hyperparametrit valittiin alustavien kokeilujen perusteella. Täysmittainen hyperparametrien optimointi (esim. GridSearchCV) jätettiin jatkotutkimuksen aiheeksi.

## 4.4 Ennusteiden generointi

### 4.4.1 Iteratiivinen ennustaminen

Ennusteet vuosille 2024–2026 generoitiin iteratiivisesti:

```python
def generate_forecasts(
    model,
    last_data: pd.DataFrame,
    feature_cols: list,
    years: list = [2024, 2025, 2026]
) -> dict:
    """Generoi iteratiiviset ennusteet."""

    curr = last_data.copy()
    predictions = {}

    for year in years:
        # Päivitä aikapiirteet
        row = curr.copy()
        row['year'] = year
        row['year_since_2017'] = year - 2017
        row['covid_period'] = 0
        row['post_covid'] = 1

        # Päivitä lag-piirteet edellisellä ennusteella
        if year > years[0]:
            row['esh_lag1'] = predictions[year - 1]

        # Ennusta
        X_input = row[feature_cols].to_frame().T.fillna(0)
        pred = model.predict(X_input)[0]
        predictions[year] = pred

        # Päivitä seuraavaa kierrosta varten
        curr = row.copy()
        curr['esh_hoitojaksot'] = pred

    return predictions
```

### 4.4.2 Aluekohtaiset ennusteet

Ennusteet generoitiin kaikille hyvinvointialueille:

```python
forecasts = []

for region_id in data['region_id'].unique():
    region_data = data[data['region_id'] == region_id]
    last_row = region_data.sort_values('year').iloc[-1]

    preds = generate_forecasts(model, last_row, feature_cols)

    forecasts.append({
        'region_id': region_id,
        'region_name': get_region_name(region_id),
        '2023_actual': last_row['esh_hoitojaksot'],
        '2024_pred': preds[2024],
        '2025_pred': preds[2025],
        '2026_pred': preds[2026]
    })

forecast_df = pd.DataFrame(forecasts)
```

### 4.4.3 Trendiluokittelu

Alueet luokiteltiin ennustetun trendin perusteella:

```python
def classify_trend(pct_change: float) -> tuple[str, str]:
    """Luokittele trendi ja anna suositus."""

    if pct_change > 7.0:
        return "Kriittinen", "Kapasiteetin lisäys tarpeen"
    elif pct_change > 4.0:
        return "Nouseva", "Resurssivarmistus"
    elif pct_change > 1.0:
        return "Stabiili", "Seuranta"
    else:
        return "Laskeva", "Resurssien uudelleenkohdentaminen"
```

## 4.5 Visualisoinnit

### 4.5.1 Mallien vertailukuvaaja

Mallien suorituskyky visualisoitiin box plot -kuvalla:

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 6))
df_results.boxplot(column='rmse', by='model', ax=ax)
ax.set_title('Mallien RMSE-jakauma CV-foldeittain')
ax.set_ylabel('RMSE')
plt.savefig('outputs/figures/model_comparison.png')
```

### 4.5.2 SHAP-visualisoinnit

SHAP-arvot visualisoitiin summary plot -kuvalla:

```python
import shap

explainer = shap.Explainer(model, X_train)
shap_values = explainer(X_test)

shap.summary_plot(shap_values, X_test, show=False)
plt.savefig('outputs/figures/shap_summary.png')
```

## 4.6 Toteutuksen yhteenveto

Toteutus seurasi CRISP-DM -prosessimallia:

1. **ETL**: SotkanetClient → pandas DataFrame → Parquet-välimuisti
2. **Feature Engineering**: 21 alkuperäistä + 6 johdettua piirrettä
3. **Mallintaminen**: 10 mallia, yhtenäinen rajapinta
4. **Validointi**: 5-fold TimeSeriesSplit
5. **Tulkinta**: SHAP-analyysi
6. **Ennusteet**: Iteratiivinen generointi 2024–2026

Koodi on saatavilla projektin GitHub-repositoriossa täydellisine dokumentaatioineen.
