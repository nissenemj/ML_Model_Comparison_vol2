# KORJATUT TULKINNAT

**Tämä tiedosto sisältää valmiit, oikeat tekstit korvaamaan virheelliset tulkinnat opinnäytetyössä.**

---

## 1. MEAN REVERSION -TULKINTA

### VIRHEELLINEN (Taulukko 5.3, rivi 843):
> "Naive Regional ... Oppii mean reversion"

### KORJATTU:

**Taulukkorivi:**
```markdown
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.45 | Baseline, EI opi mean reversion |
```

**Selitysteksti (lisää kohtaan 5.2.3):**
```markdown
**Mean reversion -tulkinta:**

| Malli | Kaava | Oppii mean reversionin? |
|-------|-------|------------------------|
| Naive-lag1 | ŷ = y_{t-1} | ❌ Ei (persistence, β=1) |
| Ridge(lag1) | ŷ = β·y_{t-1} + α | ✅ Kyllä (β<1, α>0) |

Naive-malli kopioi edellisen vuoden arvon sellaisenaan (β=1, α=0). Se EI vedä
ääriarvoja kohti keskiarvoa. Ridge sen sijaan estimoi β < 1 ja positiivisen
interceptin α, jolloin korkeat arvot painuvat ja matalat nousevat kohti
pitkän aikavälin tasoa. Tämä on mean reversion.
```

---

## 2. FRIEDMAN-TESTIN TULKINTA

### VIRHEELLINEN (osio 5.3.1, rivit 862-868):
> "**Testisuureen arvo**: χ² = 9.1
> **P-arvo**: 0.10
> **Johtopäätös**: Mallien välillä **ei ole** tilastollisesti merkitsevää eroa (p > 0.05)."

### KORJATTU:

```markdown
### 5.3.1 Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testattiin Friedman-testillä,
joka on ei-parametrinen vastine toistettujen mittausten ANOVAlle.

**Testisuureen arvo**: χ² = 17.727

**P-arvo**: 0.0385

**Johtopäätös**: Mallien välillä **on** tilastollisesti merkitsevä ero (p < 0.05).
Nollahypoteesi (mallit suoriutuvat yhtä hyvin) hylätään.

**Tulkinta:**
Friedman-testi osoitti, että erot mallien CV-suorituskyvyssä eivät todennäköisesti
ole pelkkää satunnaisvaihtelua. Vaikka yksittäisten foldien välillä on suurta hajontaa
(erityisesti COVID-vuosi 2020), kokonaisero on tilastollisesti merkitsevä.

Post-hoc -vertailu (esim. Nemenyi) paljastaisi tarkemmin, mitkä malliparit eroavat
toisistaan merkitsevästi. Tässä työssä post-hoc -analyysia ei suoritettu.
```

---

## 3. "PARAS MALLI" -TULKINTA

### VIRHEELLINEN (useita kohtia):
> "Ridge on paras malli" (ilman kontekstia)
> "RandomForest on paras malli"

### KORJATTU:

**Yhteenveto-osio (5.6 ja 6.1):**
```markdown
## Tulokset kahdesta kokeesta

**Paras ennustetarkkuus tässä työssä:**
Ridge(lag1) yksinkertaisella viivepiirteellä (R² = 0.498)

**Täysfeature-malleista (24 piirrettä) paras:**
LSTM (R² = 0.426), marginaalisella erolla RandomForestiin (R² = 0.416)

**Johtopäätös:**
Tämä viittaa siihen, että ESH-käyntien ennustamisessa edellisen vuoden käynnit
(lag1) sisältävät jo suurimman osan ennustettavasta signaalista, ja lisäpiirteet
tuovat vain marginaalisen parannuksen — tai jopa heikentävät tulosta overfittingin kautta.
```

---

## 4. SHUFFLE-PLACEBO -TULKINTA

### NYKYINEN (ok, mutta laajennetaan):
> "Global shuffle R² ≈ 0: Kun kohdemuuttuja sekoitettiin globaalisti..."

### KORJATTU (täydennys):

```markdown
**Placebo-testin (shuffle) tulkinta:**

Placebo-testissä kohdemuuttujan arvot sekoitettiin satunnaisesti GLOBAALISTI
(kaikkien alueiden ja vuosien kesken), mikä rikkoo todellisen aikasarjariippuvuuden.

Sekoitetulla datalla Ridge-mallin R² putosi lähelle nollaa (-0.0015), mikä osoittaa:

1. **Malli oppii oikeaa signaalia, ei satunnaista kohinaa**
2. **Feature-target -yhteys on aito, ei spurioosi**
3. **Ei merkittävää datavuotoa mallissa**

Jos malli olisi overfitannut tai oppinut vain kohinaa, shuffle-testi tuottaisi
saman R²:n kuin oikea data. Nyt se putosi lähelle nollaa = validointi onnistui.

**HUOM:** Alkuperäisessä aluekohtaisessa shufflessa (R² = 0.32) alueellinen
keskitaso säilyi, ja malli pystyi oppimaan sen. Globaali shuffle on oikea tapa.
```

---

## 5. HVA-AGGREGOINNIN TULKINTA

### PUUTTUU KOKONAAN

### LISÄTTÄVÄ (osion 5.5.1 jälkeen):

```markdown
### HVA-ennusteiden rajoitteet

⚠️ **HUOMIO: Ennuste perustuu osittaiseen kunta-HVA -mappaukseen**

| Muuttuja | Arvo | Huomautus |
|----------|------|-----------|
| Kuntia datassa | 396 | Suodatettu kuntatason data |
| Kuntia mapattu HVA:lle | ~237 | API:n memberOf-rakenteesta |
| Coverage | 60% | Puuttuvat kunnat vinouttavat tasoa |

**Rajoitteen vaikutus tulkintaan:**

HVA-ennusteet (esim. "Itä-Uusimaa +29.9%") kuvaavat vain niitä kuntia, joille
HVA-jäsenyys löytyi Sotkanet API:n memberOf-rakenteesta. Puuttuvat kunnat
voivat vinouttaa aggregoitua tasoa.

**Suositus käytölle:**

- Ennusteet ovat **suuntaa-antavia**, eivät täsmällisiä
- Käytä päätöksenteossa yhdessä muiden lähteiden kanssa
- Validoi HVA-tason ennuste Sotkanet-historiaa vasten
- Kausaalista tulkintaa ("uudistus aiheuttaa nousun") EI voi tehdä
```

---

## 6. EKOLOGINEN HARHA -TULKINTA

### NYKYINEN (osio 6.4.1, ok):
> "Tutkimus käyttää aluetason dataa, mikä aiheuttaa ecological fallacy -ongelman"

### TÄYDENNYS (lisää tarvittaessa):

```markdown
**Ekologisen harhan huomiointi:**

Kuntatason analyysi osoitti korrelaatioita (esim. sairastavuusindeksi ja ESH-käynnit,
r = 0.81), mutta nämä eivät todista yksilötason kausaliteettia.

**Esimerkki:**
- Kuntatason yhteys: "Kunnat joissa korkea työttömyys → korkea ESH-käyttö"
- EI tarkoita: "Työttömät käyttävät enemmän ESH-palveluita"
- Mahdollinen selitys: Korkea työttömyys heijastaa laajempaa huono-osaisuutta

Yksilötason analyysi vaatisi rekisteriaineistoa (THL/Kela-rekisterit).
```

---

## 7. KAUSALITEETTI VS. KORRELAATIO

### VÄLTETTÄVÄT ILMAUKSET:

| Vältä | Käytä sen sijaan |
|-------|------------------|
| "todistaa" | "viittaa", "tukee hypoteesia" |
| "aiheuttaa" | "yhtyy", "korreloi" |
| "paras malli" | "paras [tässä vertailussa]" |
| "merkittävä" | "tilastollisesti merkitsevä" TAI "käytännössä merkittävä" |
| "ennustaa" | "ennustaa [tässä aineistossa]" |

### ESIMERKKI:

**VÄÄRIN:**
> "Pitkäaikaistyöttömyys aiheuttaa ESH-käyntien kasvua."

**OIKEIN:**
> "Kuntatason analyysi osoitti positiivisen yhteyden pitkäaikaistyöttömyyden ja
> ESH-käyntien välillä (r = 0.58). Hypoteesi: Korkea työttömyys voi heijastaa
> laajempaa sosioekonomista huono-osaisuutta, joka tunnetusti yhtyy korkeampaan
> sairastavuuteen. Kausaliteettia ei voida todistaa aggregaattidatalla."

---

## COPY-PASTE KORJAUKSET

### Taulukko 5.2 (korvaa rivit 815-826):

```markdown
| Sijoitus | Malli | R² (keskiarvo) | R² (hajonta) | RMSE | Tulkittavuus |
|----------|-------|----------------|--------------|------|--------------|
| 1 | **LSTM** | 0.426 | 0.29 | 22.24 | Kohtalainen |
| 2 | RandomForest | 0.416 | 0.38 | 22.11 | Hyvä |
| 3 | Ridge | 0.405 | 0.30 | 22.57 | Erinomainen |
| 4 | Naive_Regional | 0.404 | 0.58 | 21.27 | Erinomainen |
| 5 | WeightedEnsemble | 0.389 | 0.42 | 22.53 | Kohtalainen |
| 6 | LightGBM | 0.369 | 0.39 | 23.04 | Hyvä |
| 7 | XGBoost | 0.309 | 0.51 | 23.81 | Hyvä |
| 8 | Prophet | -0.030 | 0.03 | 30.65 | Kohtalainen |
| 9 | SARIMAX | -0.038 | 0.05 | 30.76 | Erinomainen |
| 10 | Mean (baseline) | -0.165 | 0.19 | 32.46 | Erinomainen |
```

### Taulukko 5.3 (korvaa rivit 839-844):

```markdown
| Koe | Kuvaus | R² | Tulkinta |
|-----|--------|-----|----------|
| **Ridge Lag1** | ŷ = β₀ + β₁·y(t-1) | **0.50** | Paras kokonaistulos |
| **Ridge Full** | Kaikki 24 piirrettä | 0.41 | Vastaa CV-keskiarvoa |
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.45 | Baseline, EI opi mean reversion |
| **Global Shuffle** | Kohde sekoitettu | **-0.00** | OK: Ei datavuotoa |
```

---

## TARKISTUSLISTA

```
□ Mean reversion: Ridge oppii (β<1), Naive EI (β=1)
□ "Paras malli" kontekstualisoitu (Koe A vs Koe B)
□ Friedman-testi tulkittu oikein (p=0.038 < 0.05 = merkitsevä)
□ Shuffle-placebo selitetty mekanistisesti
□ HVA-coverage ja rajoitukset lisätty
□ Ekologinen harha mainittu kuntatason tuloksissa
□ Kausaliteetti vs. korrelaatio erotettu
```
