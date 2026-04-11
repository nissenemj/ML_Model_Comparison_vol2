# TOTUUSTAULUKKO (Single Source of Truth)

**Totuuslähde:** `ESH_Palvelutarve_Final.ipynb`
**Viimeisin ajo:** 2025-01-05
**Status:** REPRODUSOITAVISSA

---

## 1. DATASETTI

| Muuttuja | Arvo | Huomautus |
|----------|------|-----------|
| n_rows_raw | ~3608 | Raaka Sotkanet-data |
| n_rows_final | 3564 | Suodatuksen jälkeen |
| n_regions_raw | ~432 | Kaikki alueet (kunnat + HVA + maakunnat) |
| n_regions_final | 396 | Vain kunnat (region_id >= 100) |
| years | 2015-2023 | 9 vuotta |
| features (mallinnuksessa) | 8 | lag1, lag2, rolling_mean_3, diff, huoltosuhde_lag1, kuolleisuus_lag1, year_since_2015, covid_period |

---

## 2. MALLIVERTAILU (KOE A: Täydet piirteet)

**Lähde:** `model_summary_final.csv`

| Sijoitus | Malli | R² (mean) | R² (std) | RMSE (mean) |
|----------|-------|-----------|----------|-------------|
| 1 | **LSTM** | **0.4257** | 0.292 | 22.24 |
| 2 | RandomForest | 0.4163 | 0.383 | 22.11 |
| 3 | Ridge | 0.4053 | 0.302 | 22.57 |
| 4 | Naive_Regional | 0.4035 | 0.581 | 21.27 |
| 5 | WeightedEnsemble | 0.3894 | 0.416 | 22.53 |
| 6 | LightGBM | 0.3690 | 0.391 | 23.04 |
| 7 | XGBoost | 0.3094 | 0.508 | 23.81 |
| 8 | Prophet | -0.0304 | 0.028 | 30.65 |
| 9 | SARIMAX | -0.0384 | 0.046 | 30.76 |
| 10 | Mean (baseline) | -0.1652 | 0.188 | 32.46 |

**Huom:** LSTM on paras täysfeature-malleista, ei RandomForest!

---

## 3. SANITY CHECK (KOE B: Minimimalli / Lag1)

**Lähde:** `sanity_checks_final.csv`

| Koe | R² | Tulkinta |
|-----|-----|----------|
| **Ridge Lag1** | **0.4979** | PARAS MALLI KOKONAISUUDESSAAN |
| Naive_Regional | 0.4493 | Baseline (ŷ = y_{t-1}) |
| Ridge_Full | 0.4053 | Täysfeature-malli (= CV-tulos) |
| Global Shuffle | -0.0015 | OK: Ei datavuotoa |

**Kriittinen havainto:**
Ridge Lag1 (R² = 0.498) > LSTM täysfeature (R² = 0.426) > RandomForest (R² = 0.416)

---

## 4. TILASTOLLISET TESTIT

**Lähde:** `ESH_Palvelutarve_Final.ipynb` osio 9

| Testi | Arvo | P-arvo | Tulkinta |
|-------|------|--------|----------|
| **Friedman** | χ² = 17.727 | **0.0385** | **MERKITSEVÄ ERO (p < 0.05)** |
| Shuffle-placebo | R² → -0.0015 | - | Malli oppii oikeaa signaalia |

**HUOM:** Opinnäytetyössä VÄÄRÄT arvot (χ² = 9.1, p = 0.10)!

---

## 5. HVA-AGGREGOINTI

**Lähde:** `hva_forecasts_final.csv`

| Muuttuja | Arvo | Huomautus |
|----------|------|-----------|
| kunnat_datassa | 396 | |
| kunnat_mapattu_HVA:lle | ~237 | **⚠️ 60% kattavuus** |
| HVA_alueet | 22 | |
| ennustejakso | 2024-2026 | |

### HVA-ennusteet (valikoima)

| HVA | Lähtötaso | 2026 | Muutos |
|-----|-----------|------|--------|
| Ahvenanmaa | 189.3 | 158.0 | -16.5% |
| Itä-Uusimaa | 76.4 | 99.3 | +29.9% |
| Keski-Uusimaa | 77.8 | 100.0 | +28.5% |
| Vantaa-Kerava | 81.7 | 102.0 | +24.8% |

---

## 6. KOKEIDEN EROTTELU

### KOE A: Mallivertailu täysillä piirteillä
- **Tarkoitus:** Vertailla ML-malleja samalla feature-setillä
- **Piirteet:** 8 (lag1, lag2, rolling_mean_3, diff, huoltosuhde_lag1, kuolleisuus_lag1, year_since_2015, covid_period)
- **Paras:** LSTM (R² = 0.426)

### KOE B: Sanity check / minimimalli
- **Tarkoitus:** Testata, tarvitaanko monimutkaisia piirteitä
- **Piirteet:** 1 (vain lag1)
- **Paras:** Ridge(lag1) (R² = 0.498)

### JOHTOPÄÄTÖS
```
Paras ennustetarkkuus: Ridge(lag1) R² = 0.498
Täysfeature-paras: LSTM R² = 0.426

→ Yksinkertaisin malli voittaa!
→ Lag1 sisältää suurimman osan signaalista
→ Lisäpiirteet tuovat lähinnä kohinaa
```

---

## 7. MEAN REVERSION -TULKINTA

| Malli | Mekanismi | Oppii mean reversionin? |
|-------|-----------|------------------------|
| **Naive-lag1** | ŷ = y_{t-1} | ❌ EI (persistence, β=1) |
| **Ridge(lag1)** | ŷ = β·y_{t-1} + α | ✅ KYLLÄ (β<1, α>0) |

**HUOM:** Opinnäytetyössä virheellisesti väitetään "Naive oppii mean reversionin" (rivi 843)!

---

## 8. TARKISTUSLISTA

```
✅ Totuuslähde valittu: ESH_Palvelutarve_Final.ipynb
✅ Totuustaulukko luotu
❌ Kaikki docx-luvut EI vastaa totuuslähdettä (korjattava)
❌ Kokeet A ja B EI erotettu selkeästi
❌ Friedman-testi väärin tulkittu
❌ Mean reversion väärin tulkittu
❌ HVA-coverage EI näkyvissä
```

---

## 9. KRIITTISET RISTIRIIDAT

| Kohde | Docx/MD (väärä) | Totuus (notebook) |
|-------|-----------------|-------------------|
| Friedman χ² | 9.1 | **17.727** |
| Friedman p | 0.10 | **0.0385** |
| Friedman tulkinta | "ei merkitsevää" | **MERKITSEVÄ (p<0.05)** |
| Paras täysfeature | RandomForest | **LSTM** |
| Mean reversion Naive | "oppii" | **EI OPI (β=1)** |
| HVA coverage | ei mainita | **60% (237/396)** |
