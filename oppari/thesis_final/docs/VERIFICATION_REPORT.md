# LOPULLINEN VERIFIKAATIORAPORTTI

**Päivämäärä:** 2025-01-06
**Tarkistetut dokumentit:** oppari_lab_final_v3.md, tiivistelma.md, abstract.md
**Totuuslähde:** ESH_Palvelutarve_Final.ipynb

---

## 1. KRIITTISET ARVOT - VERIFIKAATIO

### 1.1 Aineiston dimensiot ✅ OIKEIN

| Arvo | Odotettu | oppari_v3.md | tiivistelma.md | abstract.md |
|------|----------|--------------|----------------|-------------|
| Kunnat | 396 | ✅ | ✅ | ✅ |
| Havainnot | 3 564 | ✅ | ✅ | ✅ |
| Piirteet | 19 | ✅ | ✅ | ✅ |

**Esiintymät v3.md:** Rivit 34, 65, 499, 504, 786, 791, 830, 851, 862

### 1.2 CV-foldit ✅ OIKEIN

| Fold | Testivuosi | Status |
|------|------------|--------|
| Fold 1 | 2018 | ✅ |
| Fold 2 | 2019 | ✅ |
| Fold 3 | 2020 | ✅ |
| Fold 4 | 2021 | ✅ |
| Fold 5 | 2022 | ✅ |

**Huom:** Vuotta 2023 EI käytetä testivuotena ✅

### 1.3 Shuffle-placebo ✅ OIKEIN

| Sijainti | Arvo | Status |
|----------|------|--------|
| Tiivistelmä | R² = -0.0015 | ✅ |
| Abstract | R² = -0.0015 | ✅ |
| Osio 5.4.4 (rivi 877) | R² = -0.0015 | ✅ |
| Osio 5.6 (rivi 1015) | R² = -0.0015 | ✅ |
| Osio 6.2.1 (rivi 1042) | R² = -0.0015 | ✅ |
| Osio 6.3.2 (rivi 1099) | R² = -0.0015 | ✅ |

**Huom:** R² = 0.32 esiintyy vain historiallisessa kontekstissa (rivi 1072) selittämässä miksi alkuperäinen tulos oli väärä ✅

### 1.4 HVA-kattavuus ✅ OIKEIN

| Sijainti | Arvo | Status |
|----------|------|--------|
| Tiivistelmä (rivi 40) | 237/396, 60% | ✅ |
| Abstract (rivi 71) | 237/396, 60% | ✅ |
| Osio 5.5.1 (rivi 959) | 396 kuntia datassa | ✅ |
| Osio 5.5.3 (rivi 988) | 237/396, 60% | ✅ |

### 1.5 Friedman-testi ✅ OIKEIN

| Arvo | Odotettu | Löydetty |
|------|----------|----------|
| χ² | 17.727 | ✅ (rivi 891) |
| p-arvo | 0.038 | ✅ (rivit 38, 69, 1171) |
| Tulkinta | Merkitsevä | ✅ |

### 1.6 Mallien R²-arvot ✅ OIKEIN

| Malli | Tarkka arvo | Tiivistelmä/Abstract | Runko |
|-------|-------------|---------------------|-------|
| Ridge Lag1 | 0.4979 | 0.498 ✅ | 0.50/0.498 ✅ |
| LSTM | 0.4257 | 0.426 ✅ | 0.426 ✅ |
| RandomForest | 0.4163 | 0.416 ✅ | 0.416 ✅ |
| Ridge Full | 0.4053 | - | 0.405 ✅ |

---

## 2. KORJAUKSET TÄSSÄ SESSIOSSA

### 2.1 oppari_lab_final_v3.md

| Rivi | Korjaus |
|------|---------|
| 36-40 | Tiivistelmä: 10 mallia, testivuodet 2018-2022, R²=0.498, Friedman, HVA-kattavuus |
| 65-71 | Abstract: 396/3564/19, 10 mallia, R²=0.498, Friedman, HVA coverage |
| 877 | "R² ≈ 0" → "R² = -0.0015" |
| 1015 | "R² ≈ 0" → "R² = -0.0015" |
| 1042 | "R² ≈ 0" → "R² = -0.0015" |

### 2.2 Tiedostot korvattu

- `tiivistelma.md` ← `tiivistelma_v2.md`
- `abstract.md` ← `abstract_v2.md`

---

## 3. EI VÄÄRIÄ ARVOJA

Seuraavat virheelliset arvot eivät esiinny lopullisissa dokumenteissa:

| Väärä arvo | Hakutulos |
|------------|-----------|
| 398 (kuntia) | EI LÖYDY ✅ |
| 3149/3,149 (havaintoja) | EI LÖYDY ✅ |
| 27 muuttujaa/variables | EI LÖYDY ✅ |
| Fold 5 = 2023 | EI LÖYDY ✅ |
| Shuffle R² = 0.32 (virheellisenä) | EI LÖYDY ✅ |

---

## 4. DOKUMENTTIEN TILA

| Dokumentti | Versio | Status |
|------------|--------|--------|
| **oppari_lab_final_v3.md** | v3.1 | ✅ LOPULLINEN |
| **tiivistelma.md** | v2 | ✅ LOPULLINEN |
| **abstract.md** | v2 | ✅ LOPULLINEN |
| oppari_lab_final_v2.md | v2 | ⚠️ VANHA (sisältää virheitä) |
| CORRECTIONS_FINAL.md | - | ✅ Dokumentaatio |
| TRUTH_TABLE.md | - | ✅ Totuuslähde |

---

## 5. YHTEENVETO

**✅ KAIKKI KRIITTISET KORJAUKSET VAHVISTETTU:**

1. ✅ Aineiston dimensiot: 396 kuntaa × 9 vuotta = 3 564 havaintoa, 19 piirrettä
2. ✅ CV-testivuodet: 2018, 2019, 2020, 2021, 2022 (ei 2023)
3. ✅ Global shuffle placebo: R² = -0.0015
4. ✅ HVA-kattavuus: 237/396 kuntaa (60%)
5. ✅ Friedman-testi: χ² = 17.727, p = 0.038 (merkitsevä)
6. ✅ SARIMAX poistettu "parhaista malleista" (osio 6.7)
7. ✅ Taulukko 5.2 selitys Ridge Full vs Lag1
8. ✅ Trendianalyysin HVA-huomautus (osio 5.5.3)

**Opinnäytetyön dokumentaatio on nyt koherentti ja totuuslähteen mukainen.**

---

*Raportti generoitu automaattisesti verifikaatioprosessissa.*
