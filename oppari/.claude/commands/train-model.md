# /train-model - Kouluta ja validoi malli

Kouluta ML-malli palvelutarpeen ennustamiseen.

## Käyttö

```
/train-model [mallityyppi] [parametrit]
```

## Mallityypit

| Tyyppi | Kuvaus | Käyttö |
|--------|--------|--------|
| sarimax | Aikasarjamalli | Kuukausidata, trendi+kausi |
| gradient-boost | Gradient Boosting | Poikkileikkaus, paljon piirteitä |
| ensemble | Yhdistelmä | Paras tarkkuus |

## Parametrit

| Parametri | Arvot | Oletus |
|-----------|-------|--------|
| target | esh_visits, emergency, pth | esh_visits |
| cv | 5, 10 | 5 |
| test_size | 0.15, 0.20 | 0.15 |
| tune | true, false | false |

## Työnkulku

1. **Lue skill**: `view skills/ml-modeling/SKILL.md`
2. **Lataa data**: `data/processed/merged_indicators.csv`
3. **Feature engineering**: Lag, rolling, kategoriset
4. **Train/test split**: Aikaperustainen
5. **Kouluta**: Valittu malli
6. **Validoi**: TimeSeriesCV
7. **Metriikat**: RMSE, MAE, MAPE, R²
8. **Tallenna**: Malli + tulokset

## Esimerkki

```
/train-model gradient-boost --target esh_visits --tune true
```

## Tulos

```
🏋️ Koulutetaan: Gradient Boosting
   Target: ESH käynnit/1000 as
   Piirteitä: 24
   Train: 2015-2020 (n=1140)
   Test: 2021-2022 (n=456)

📊 Validointi (5-fold TimeSeriesCV):
   Fold 1: RMSE=45.2, R²=0.78
   Fold 2: RMSE=48.1, R²=0.75
   ...
   Keskiarvo: RMSE=46.8 ± 2.3

📈 Test Set tulokset:
   ┌──────────┬─────────┬─────────┐
   │ Metriikka│ Arvo    │ Tavoite │
   ├──────────┼─────────┼─────────┤
   │ RMSE     │ 42.3    │         │
   │ RMSE %   │ 8.3%    │ < 10%  ✅│
   │ MAE      │ 31.2    │         │
   │ MAPE     │ 7.1%    │ < 15%  ✅│
   │ R²       │ 0.81    │ > 0.70 ✅│
   └──────────┴─────────┴─────────┘

💾 Tallennettu: models/gradient_boost_esh_20240115.pkl
📄 Raportti: outputs/validation_report_20240115.md
```

## Feature Importance

```
🔍 Tärkeimmät piirteet:
   1. sairastavuusindeksi  0.28 ████████████
   2. elderly_ratio        0.21 █████████
   3. esh_visits_lag_12    0.15 ██████
   4. unemployment         0.12 █████
   5. population           0.08 ███
```
