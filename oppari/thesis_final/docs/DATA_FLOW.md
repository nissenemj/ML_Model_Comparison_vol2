# DATA FLOW -DOKUMENTAATIO

**Totuuslähde:** `ESH_Palvelutarve_Final.ipynb`
**Päivitetty:** 2025-01-06

---

## KOKONAISKUVA

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ 1. RAAKADATA (Sotkanet API)                                                 │
│    ─────────────────────────────────────────────────────────────────────    │
│    Rivejä: ~3608                                                            │
│    Alueita: ~432 (kunnat + HVA + maakunnat sekaisin)                        │
│    Vuodet: 2015-2023                                                        │
│    Indikaattorit: 21 kpl                                                    │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 2. KUNTASUODATUS                                                            │
│    ─────────────────────────────────────────────────────────────────────    │
│    Kriteeri: region_id >= 100 (poistaa HVA/maakunta-tasot)                  │
│    Poistettu: ~36 ei-kunta aluetta                                          │
│    Poistettu: Alueet joilla puuttuvia indikaattoreita                       │
│                                                                             │
│    → Rivejä: 3564                                                           │
│    → Alueita: 396 kuntaa                                                    │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 3. FEATURE ENGINEERING                                                      │
│    ─────────────────────────────────────────────────────────────────────    │
│    Viivepiirteet:                                                           │
│      - lag1: y(t-1), edellinen vuosi                                        │
│      - lag2: y(t-2), kaksi vuotta sitten                                    │
│                                                                             │
│    Rolling-piirteet (SHIFT(1) = ei vuotoa):                                 │
│      - rolling_mean_3: 3v liukuva keskiarvo, shiftattuna                    │
│      - rolling_std_3: 3v liukuva hajonta, shiftattuna                       │
│                                                                             │
│    Muut johdetut:                                                           │
│      - esh_diff: Vuosittainen muutos                                        │
│      - covid_period: 1 jos vuosi 2020-2021                                  │
│                                                                             │
│    → Selittäviä piirteitä: 19 (sarakkeita 22 ml. id+vuosi+kohde)                                                          │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 4. TRAIN/TEST SPLIT (TimeSeriesSplit)                                       │
│    ─────────────────────────────────────────────────────────────────────    │
│    Menetelmä: Panel Time Series CV                                          │
│    Foldeja: 5                                                               │
│    Jako: Vuoden mukaan (ei indeksin)                                        │
│                                                                             │
│    Fold 1: Train 2015-2017, Test 2018                                       │
│    Fold 2: Train 2015-2018, Test 2019                                       │
│    Fold 3: Train 2015-2019, Test 2020 (COVID!)                              │
│    Fold 4: Train 2015-2020, Test 2021                                       │
│    Fold 5: Train 2015-2021, Test 2022                                       │
│                                                                             │
│    HUOM: Testivuosi sisältää KAIKKI kunnat → panel-rakenne säilyy           │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 5. MALLINNUS JA EVALUOINTI                                                  │
│    ─────────────────────────────────────────────────────────────────────    │
│    10 mallia: Ridge, RF, XGB, LightGBM, LSTM, SARIMAX, Prophet,             │
│               Naive, Mean, WeightedEnsemble                                 │
│                                                                             │
│    Metriikat per fold: RMSE, MAE, R²                                        │
│    Aggregointi: mean ± std yli foldien                                      │
│    Tilastollinen testi: Friedman (p = 0.038)                                │
│                                                                             │
│    → Tulokset: model_summary_final.csv                                      │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 6. SANITY CHECKS                                                            │
│    ─────────────────────────────────────────────────────────────────────    │
│    Koe A: Ridge Lag1 only     → R² = 0.498 (PARAS!)                         │
│    Koe B: Ridge Full features → R² = 0.405                                  │
│    Koe C: Naive Regional      → R² = 0.449                                  │
│    Koe D: Global Shuffle      → R² = -0.002 (OK: ei vuotoa)                 │
│                                                                             │
│    → Tulokset: sanity_checks_final.csv                                      │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ 7. HVA-AGGREGOINTI                                                          │
│    ─────────────────────────────────────────────────────────────────────    │
│    Menetelmä: Väestöpainotettu keskiarvo                                    │
│                                                                             │
│    Mappaus: Sotkanet memberOf-API → kunta-HVA yhteys                        │
│    Ongelma: Vain 237/395 kuntaa (60%) mapattu!                              │
│                                                                             │
│    Aggregointikaava:                                                        │
│    HVA_ennuste = Σ(kunta_ennuste × kunta_väestö) / HVA_väestö               │
│                                                                             │
│    → Tulokset: hva_forecasts_final.csv                                      │
│    → Varoitus: 40% kunnista puuttuu!                                        │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## SAMPLE SIZE -MUUTOKSET

| Vaihe | Rivejä | Alueita | Huomautus |
|-------|--------|---------|-----------|
| Raaka API-data | ~3608 | ~432 | Kunnat + HVA + maakunnat |
| Kuntasuodatus | 3564 | 396 | Vain kunnat (region_id >= 100) |
| Feature engineering | 3564 | 396 | Sama, piirteet lisätty |
| Train/Test (per fold) | vaihtelee | 396 | Kaikki kunnat per testivuosi |
| HVA-aggregointi | - | 22 | 60% kunnista mapattu |

---

## INDIKAATTORIT (21 kpl)

| Ryhmä | ID | Nimi | Yksikkö |
|-------|-----|------|---------|
| **Kohdemuuttuja** | 1257 | Somaattisen ESH vuodeosastohoitojaksot | /1000 as |
| **Demografiset** | 127 | Väestömäärä | lkm |
| | 181 | 65+ vuotiaat | % |
| | 175 | 0-14 vuotiaat | % |
| | 169 | Huoltosuhde | suhdeluku |
| | 178 | Muuttovoitto | /1000 as |
| **Sairastavuus** | 244 | Sairastavuusindeksi | indeksi |
| | 186 | Kuolleisuusindeksi | indeksi |
| **PTH-käyttö** | 1552 | PTH-käynnit | /1000 as |
| **Sosioekonomia** | 179 | Yksinasuvat | % |
| | 189 | Ulkomaalaistaustaiset | % |
| | ... | ... | ... |

---

## KRIITTISET KOHDAT

### 1. Rolling-piirteiden aikavuoto (KORJATTU)

**Alkuperäinen ongelma:**
```python
# VÄÄRIN - sisältää vuoden t arvon!
df['rolling_mean_3'] = df.groupby('region_id')['esh'].rolling(3).mean()
```

**Korjaus:**
```python
# OIKEIN - shift(1) estää vuodon
df['rolling_mean_3'] = df.groupby('region_id')['esh'].rolling(3).mean().shift(1)
```

### 2. Panel-validointi (OIKEIN)

```python
# Jako vuoden mukaan, ei indeksin
for year in test_years:
    test_mask = df['year'] == year
    train_mask = df['year'] < year
    # Testivuosi sisältää KAIKKI kunnat
```

### 3. HVA-mappauksen puutteet

```python
# Vain 60% kunnista löytyy memberOf-rakenteesta
mapped_municipalities = 237
total_municipalities = 395  # Ennusteita saatiin 395 kunnalle
coverage = 237 / 395  # = 60.0%
```

---

## TIEDOSTOJEN SIJAINTI

| Tiedosto | Kuvaus | Polku |
|----------|--------|-------|
| Raakadata (välimuisti) | Sotkanet Parquet | `oppari/data/raw/*.parquet` |
| Käsitelty data | Merged indicators | `oppari/data/processed/merged_indicators.csv` |
| CV-tulokset | Per fold | `oppari/outputs/tables/cv_results_final.csv` |
| Malliyhteenveto | Mean ± std | `oppari/outputs/tables/model_summary_final.csv` |
| Sanity checks | Validointikokeet | `oppari/outputs/tables/sanity_checks_final.csv` |
| HVA-ennusteet | Aggregoidut | `oppari/outputs/tables/hva_forecasts_final.csv` |

---

## TARKISTUSLISTA

```
✅ Raakadata → lopullinen paneeli dokumentoitu
✅ Sample size -erot selitetty (3608 → 3564)
✅ Suodatuskriteerit listattu (region_id >= 100)
✅ Rolling-piirteiden shift(1) dokumentoitu
✅ Panel CV -menetelmä kuvattu
✅ HVA-mappauksen coverage (60%) dokumentoitu
```

---

## LISÄTTÄVÄ OPINNÄYTETYÖHÖN

**Osion 3.2 (Aineisto) loppuun:**

```markdown
### 3.2.4 Data Flow

Aineiston käsittelyprosessi on dokumentoitu kuvassa X.

1. **Raakadata**: Sotkanet API, 3608 riviä, 432 aluetta
2. **Kuntasuodatus**: Poistettu HVA/maakuntatason alueet (region_id < 100)
   → 3564 riviä, 396 kuntaa
3. **Feature engineering**: 19 selittävää piirrettä (lag, rolling, diff, covid_period)
4. **Validointi**: 5-fold Panel Time Series CV vuoden mukaan

**HUOM:** Rolling-piirteissä käytetään shift(1) aikavuodon estämiseksi.
```
