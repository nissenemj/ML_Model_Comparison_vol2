# KOHERENSSIKORJAUKSET - LOPULLINEN YHTEENVETO

**Päivitetty:** 2025-01-06
**Totuuslähde:** `ESH_Palvelutarve_Final.ipynb`
**Status:** KORJATTU

---

## YHTEENVETO

Opinnäytetyön "split-brain" -tila korjattu. Kaikki dokumentit nyt yhdenmukaisia totuuslähteen (notebook) kanssa.

---

## 1. KRIITTISET KORJAUKSET (Toteutettu)

### 1.1 Aineiston dimensiot ✅

| Kohde | VANHA (virheellinen) | UUSI (oikein) |
|-------|---------------------|---------------|
| Kunnat | 398 | **396** |
| Havainnot | 3149 | **3 564** |
| Piirteet | 27 | **19** |

**Selitys:** Tasapainoinen paneeli: 396 kuntaa × 9 vuotta = 3 564 havaintoa

**Korjatut kohdat:**
- ✅ Tiivistelmä (rivi 34)
- ✅ Abstract (rivi 65)
- ✅ Taulukko 3.3 (rivi 497-504)
- ✅ Taulukko 5.1 (rivi 784-791)

---

### 1.2 CV-foldit ✅

| Kohde | VANHA | UUSI |
|-------|-------|------|
| Fold 5 testivuosi | 2022-2023 | **2022** |

**Korjattu teksti:**
```
- Fold 1: Train [2015-2017] → Test [2018]
- Fold 2: Train [2015-2018] → Test [2019]
- Fold 3: Train [2015-2019] → Test [2020]
- Fold 4: Train [2015-2020] → Test [2021]
- Fold 5: Train [2015-2021] → Test [2022]

Huom: Vuotta 2023 käytettiin lopullisen mallin koulutuksessa ennen 2024–2026 ennusteita.
```

**Korjatut kohdat:**
- ✅ Osio 3.5.1 (rivi 566-572)

---

### 1.3 Shuffle-placebo ✅

| Kohde | VANHA | UUSI |
|-------|-------|------|
| Shuffle R² | 0.32 (aluekohtainen) | **-0.0015** (global) |

**Korjattu teksti:**
```
Global shuffle-placebo R² = -0.0015

HUOM: Aiempi aluekohtainen shuffle (R² = 0.32) säilytti alueellisen
keskitason ja oli siksi virheellinen. Korjattu globaali shuffle
rikkoo sekä aika- että aluerakenteen → oikea placebo-testi.
```

**Korjatut kohdat:**
- ✅ Osio 6.3.2 (rivi 1095)
- ✅ Osio 6.2.2 sisältää jo oikean selityksen (rivi 1062-1068)

---

### 1.4 HVA-kattavuusrajoite ✅

**Jo dokumentissa (ei muutoksia tarvittu):**
```
⚠️ HVA-ennusteen rajoitteet:

| Muuttuja | Arvo |
|----------|------|
| Kuntia datassa | 396 |
| Kuntia mapattu HVA:lle | ~237 (60%) |

HVA-ennusteet ovat suuntaa-antavia, eivät täsmällisiä.
```

**Sijainti:** Osio 5.5.1 (rivit 951-962)

---

## 2. SISÄLLÖLLISET KORJAUKSET (Toteutettu)

### 2.1 Kokeiden erottaminen ✅

**Jo dokumentissa (osio 5.2):**
```
KOE A: Mallivertailu täysillä piirteillä
- Piirteet: 19
- Paras: LSTM (R² = 0.426)

KOE B: Sanity check / minimimalli
- Piirteet: 1 (vain lag1)
- Paras: Ridge(lag1) (R² = 0.498)

Kokonaisjohtopäätös: Paras ennustetarkkuus saadaan
yksinkertaisimmalla Ridge(lag1)-mallilla.
```

**Sijainti:** Osio 5.2 (rivit 807-820)

---

### 2.2 Mallien lukumäärä ✅

**Yhtenäistetty:** 10 mallia

```
1. Ridge
2. RandomForest
3. XGBoost
4. LightGBM
5. LSTM
6. SARIMAX
7. Prophet
8. Naive (baseline)
9. Mean (baseline)
10. WeightedEnsemble
```

---

### 2.3 Friedman-testi ✅

| Kohde | VANHA | UUSI |
|-------|-------|------|
| χ² | 9.1 | **17.727** |
| p-arvo | 0.10 | **0.0385** |
| Tulkinta | "Ei merkitsevä" | **"MERKITSEVÄ (p < 0.05)"** |

**Jo korjattu aiemmissa versioissa.**

---

## 3. DOKUMENTTIEN TILA

| Dokumentti | Status | Huomio |
|------------|--------|--------|
| `oppari_lab_final_v2.md` | ✅ KORJATTU | Päädokumentti |
| `tiivistelma_v2.md` | ✅ LUOTU | Korjattu versio |
| `abstract_v2.md` | ✅ LUOTU | Korjattu versio |
| `TRUTH_TABLE.md` | ✅ OK | Totuuslähde |
| `CORRECTIONS.md` | ✅ OK | Alkuperäinen lista |

---

## 4. TOTUUSTAULUKKO (Single Source of Truth)

```
Totuuslähde: ESH_Palvelutarve_Final.ipynb
Ajettu: 2025-01-05

DATASETTI
├── n_rows: 3564 (396 × 9)
├── n_regions: 396
├── years: 2015-2023
└── features: 19

MALLIVERTAILU (KOE A: Täydet piirteet)
├── 1. LSTM:        R² = 0.4257
├── 2. RandomForest: R² = 0.4163
├── 3. Ridge:        R² = 0.4053
└── ...

SANITY CHECK (KOE B: Lag1 only)
├── Ridge(lag1):     R² = 0.4979  ← PARAS KOKONAISUUDESSAAN
└── Naive_Regional:  R² = 0.4493

TILASTOLLISET TESTIT
├── Friedman χ²: 17.727, p = 0.0385 (MERKITSEVÄ)
└── Global shuffle: R² = -0.0015 (OK)

HVA-AGGREGOINTI
├── Kuntia datassa: 396
├── Mapattu HVA:lle: ~237 (60%)
└── HVA-alueet: 22
```

---

## 5. TARKISTUSLISTA

### Kriittiset ✅
- [x] Aineiston dimensiot yhtenäiset (396/3564/19)
- [x] CV-foldit oikein (2018-2022, ei 2023)
- [x] Shuffle-placebo oikein (-0.0015, ei 0.32)
- [x] HVA-kattavuusrajoite näkyvissä (237/396, 60%)

### Sisällölliset ✅
- [x] Kokeet A ja B erotettu selkeästi
- [x] HVA-ennusteet konkreettiset taulukossa
- [x] Mallien lukumäärä yhtenäinen (10)
- [x] Friedman-testi tulkittu oikein

### Dokumentit ✅
- [x] tiivistelma_v2.md luotu
- [x] abstract_v2.md luotu
- [x] oppari_lab_final_v2.md korjattu
- [x] CORRECTIONS_FINAL.md luotu

---

## 6. JÄLJELLE JÄÄVÄT TEHTÄVÄT

1. **Word-dokumentti:** Päivitä `oppari_lab_final_v5.docx` vastaamaan korjattua .md-versiota
2. **Holdout-2023:** Lisää validointi vuodelle 2023 (suositus, ei kriittinen)
3. **Lopullinen tarkistus:** Käy läpi koko dokumentti vielä kerran

---

## 7. KORJAUSTEN YHTEENVETO

| Korjaus | Tyyppi | Vaikutus |
|---------|--------|----------|
| Dimensiot 396/3564/19 | Fakta | Kriittinen |
| CV fold 5 = 2022 | Metodi | Kriittinen |
| Shuffle R² = -0.0015 | Validointi | Kriittinen |
| HVA coverage 60% | Rajoitus | Tärkeä |
| Kokeiden erottaminen | Rakenne | Tärkeä |
| Friedman p = 0.038 | Tulkinta | Tärkeä |

**Korjaukset tehty systemaattisesti totuuslähteen (notebook) perusteella.**

---

## 8. VIIMEISTELYKORJAUKSET (v3.1)

### 8.1 Taulukko 5.2 selitys ✅
- Lisätty huomautus selventämään Ridge (Full) vs Ridge (Lag1) eroa
- "Taulukon Ridge käyttää 19 piirrettä → Ridge Lag1 (osio 5.2.3) voittaa kaikki"

### 8.2 Trendianalyysi (5.5.3) huomautus ✅
- Lisätty: "trendit kuvaavat ensisijaisesti dataan sisältyvien kuntien kehitystä"

### 8.3 Tutkimuskysymys 1 (6.7) ✅
- ENNEN: "Ridge-regressio ja SARIMAX soveltuvat parhaiten"
- JÄLKEEN: "Yksinkertainen Ridge-regressio pelkällä viivepiirteellä (lag1) soveltuu parhaiten"
- SARIMAX poistettu "parhaana" (R² = -0.038 = epäonnistunut)
