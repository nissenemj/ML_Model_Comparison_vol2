# KORJAUSLISTAUS (oppari_lab_final.md)

**Tarkistettu:** 2025-01-06
**Totuuslähde:** `ESH_Palvelutarve_Final.ipynb`

---

## KRIITTISET KORJAUKSET (Välittömästi korjattava)

### 1. TAULUKKO 5.2 - Mallijärjestys väärin (rivi 817)

**VÄÄRIN:**
```markdown
| 1 | **RandomForest** | 0.416 | 0.38 | 22.11 | Hyvä |
```

**OIKEIN:**
```markdown
| 1 | **LSTM** | 0.426 | 0.29 | 22.24 | Kohtalainen |
| 2 | RandomForest | 0.416 | 0.38 | 22.11 | Hyvä |
```

**Perustelu:** `model_summary_final.csv` näyttää LSTM R² = 0.4257 > RF R² = 0.4163

---

### 2. TAULUKKO 5.3 - Mean reversion -tulkinta väärin (rivi 843)

**VÄÄRIN:**
```markdown
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.45 | Oppii mean reversion |
```

**OIKEIN:**
```markdown
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.45 | EI opi mean reversion (β=1) |
```

**Perustelu:** Naive käyttää ŷ = y_{t-1}, eli β=1 ja α=0. Tämä on puhdas "persistence" - edellinen arvo siirretään sellaisenaan. Mean reversion vaatisi β<1 (kuten Ridge oppii).

---

### 3. FRIEDMAN-TESTI - Kaikki arvot väärin (rivit 862-868)

**VÄÄRIN:**
```markdown
**Testisuureen arvo**: χ² = 9.1

**P-arvo**: 0.10

**Johtopäätös**: Mallien välillä **ei ole** tilastollisesti merkitsevää eroa (p > 0.05).
```

**OIKEIN:**
```markdown
**Testisuureen arvo**: χ² = 17.727

**P-arvo**: 0.0385

**Johtopäätös**: Mallien välillä **on** tilastollisesti merkitsevä ero (p < 0.05).
Nollahypoteesi (mallit samanarvoisia) HYLÄTÄÄN.
```

**Perustelu:** `ESH_Palvelutarve_Final.ipynb` osio 9 näyttää: "Friedman chi-square: 17.727, P-arvo: 0.038473"

---

### 4. TULKINTA väärin (rivi 868)

**VÄÄRIN:**
```markdown
**Tulkinta:** Suuri varianssi CV-foldien välillä ... aiheuttaa sen, että mallien
väliset erot eivät ole tilastollisesti merkitseviä.
```

**OIKEIN:**
```markdown
**Tulkinta:** Friedman-testi osoitti tilastollisesti merkitsevän eron mallien
suorituskyvyssä (χ² = 17.73, p = 0.038). Post-hoc -vertailu (Nemenyi) paljastaisi,
mitkä mallit eroavat merkitsevästi toisistaan. COVID-vuoden 2020 suuri varianssi
vaikuttaa foldikohtaiseen hajontaan, mutta ero on silti merkitsevä.
```

---

## TÄRKEIDEN KORJAUKSET (Korjattava ennen palautusta)

### 5. HVA-AGGREGOINNIN RAJOITTEET puuttuvat

**LISÄTTÄVÄ osion 5.5.1 jälkeen:**
```markdown
**⚠️ HVA-ennusteen rajoitteet:**

HVA-ennusteet perustuvat osittaiseen kunta-HVA -mappaukseen:
- Kuntia datassa: 396
- Kuntia mapattu HVA:lle: ~237 (60% kattavuus)

Puuttuvat kunnat voivat vinouttaa aggregoitua tasoa. Ennusteet ovat suuntaa-antavia.
```

---

### 6. KOKEIDEN EROTTELU puuttuu

**LISÄTTÄVÄ osion 5.2 alkuun:**
```markdown
### Kaksi erillistä koetta

Tässä luvussa raportoidaan tulokset kahdesta erillisestä koeasetelmasta:

**KOE A: Mallivertailu täysillä piirteillä (osio 5.2.2)**
- Tarkoitus: Vertailla ML-malleja samalla 24 piirteen setillä
- Paras: LSTM (R² = 0.426)

**KOE B: Sanity check / minimimalli (osio 5.2.3)**
- Tarkoitus: Testata, tarvitaanko monimutkaisia piirteitä
- Piirteet: 1 (vain lag1)
- Paras: Ridge(lag1) (R² = 0.498)

**Kokonaisjohtopäätös:** Paras ennustetarkkuus saadaan yksinkertaisimmalla Ridge(lag1)-mallilla.
```

---

### 7. TAULUKKO 5.4 - Arvot epätarkkoja (rivit 874-879)

Tarkista arvot `cv_results_final.csv` tiedostosta. Esimerkiksi:
- Fold 1 (2018): Ridge R² = 0.569 (ei 0.65)
- Fold 2 (2019): Ridge R² = 0.621 (ei 0.48)

---

## PIENIÄ KORJAUKSIA

### 8. Osio 6.1 - Lukuarvot hieman pyöristettyjä (rivi 983)

**NYKYINEN:** "LSTM:n (R² = 0.43) ja Random Forestin (R² = 0.42)"
**TARKKA:** "LSTM:n (R² = 0.426) ja Random Forestin (R² = 0.416)"

(Tämä on OK, pyöristys hyväksyttävä leipätekstissä)

---

### 9. Osio 6.2.1 - Lukuarvot

**NYKYINEN (rivi 1009):** "RandomForest R² = 0.42, Ridge R² = 0.41"
**TARKEMPI:** "LSTM R² = 0.426, RandomForest R² = 0.416, Ridge R² = 0.405"

---

## MUUT DOKUMENTIT

### luku5_tulokset.md
Sama sisältö kuin oppari_lab_final.md osio 5 - päivitettävä samalla tavalla.

### luku6_yhteenveto_ja_pohdinta.md (rivi 15)
```markdown
VÄÄRIN: "Friedman-testin tulos (χ² = 34.4, p < 0.001)"
OIKEIN: "Friedman-testin tulos (χ² = 17.73, p = 0.038)"
```

### luku7_yhteenveto.md (rivi 13)
Sama korjaus kuin yllä.

---

## TARKISTUSLISTA

```
□ Taulukko 5.2: LSTM paras (ei RandomForest)
□ Taulukko 5.3: Naive EI opi mean reversion
□ Osio 5.3.1: Friedman χ² = 17.73, p = 0.038, ON merkitsevä
□ Osio 5.5: HVA-coverage lisätty
□ Osio 5.2: Kokeiden A ja B erottelu lisätty
□ Taulukko 5.4: Arvot tarkistettu CSV:stä
□ luku6: Friedman-arvo korjattu
□ luku7: Friedman-arvo korjattu
```

---

## KORJAUSJÄRJESTYS

1. **Ensin:** Friedman-testi (kriittisin virhe - väärä tieteellinen tulkinta)
2. **Sitten:** Mean reversion Naive (virheellinen mekanistinen tulkinta)
3. **Sitten:** Mallijärjestys (LSTM > RF)
4. **Sitten:** HVA-coverage
5. **Lopuksi:** Kokeiden erottelu ja pienemmät korjaukset
