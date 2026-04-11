# 5. TULOKSET

## 5.1 Aineiston kuvaus

### 5.1.1 Datan lähteet ja kattavuus

Tutkimusaineisto koottiin THL:n Sotkanet-tietokannasta, joka sisältää Suomen virallisia terveys- ja hyvinvointi-indikaattoreita. Aineisto rajattiin kuntatasolle metodologisen selkeyden vuoksi, jolloin hyvinvointialueet ja maakunnat jätettiin pois päällekkäisyyksien välttämiseksi.

**Taulukko 5.1.** Aineiston tunnusluvut

| Muuttuja | Arvo |
|----------|------|
| Havaintoja | 3149 |
| Kuntia | 398 |
| Aikajakso | 2015–2023 (9 vuotta) |
| Alkuperäisiä piirteitä | 21 |
| Johdettuja piirteitä | 6 |
| Yhteensä piirteitä | 27 |

### 5.1.2 Kohdemuuttuja

Kohdemuuttujaksi valittiin somaattisen erikoissairaanhoidon vuodeosastohoitojaksot tuhatta asukasta kohti (Sotkanet ID 1257). Tämä mittari kuvaa ESH-palveluiden kokonaiskysyntää alueittain ja on vakiintunut palvelutarpeen indikaattori suomalaisessa terveydenhuoltotutkimuksessa.

### 5.1.3 Piirteiden muodostaminen

Alkuperäisistä indikaattoreista johdettiin lisäpiirteitä:

1. **Liukuva keskiarvo** (`rolling_mean_3`): 3 vuoden liukuva keskiarvo
2. **Differenssi** (`esh_diff`): Vuosittainen muutos
3. **Prosentuaalinen muutos** (`esh_pct_change`): Suhteellinen muutos
4. **Viivepiirteet** (`_lag1`, `_lag2`): 1 ja 2 vuoden viivästetyt arvot
5. **Aikapiirteet**: COVID-jakso, post-COVID -jakso

## 5.2 Mallien suorituskyky

### 5.2.1 Validointimenetelmä

Mallien suorituskyky arvioitiin 5-kertaisella aikasarjaristvalidoinnilla (TimeSeriesSplit), joka huomioi aikasarjojen temporaalisen riippuvuuden.

### 5.2.2 Vertailutulokset

**Taulukko 5.2.** Mallien suorituskyky (5-Fold Panel Time Series CV, kuntadata)

| Sijoitus | Malli | R² (keskiarvo) | R² (hajonta) | RMSE | Tulkittavuus |
|----------|-------|----------------|--------------|------|--------------|
| 1 | **RandomForest** | 0.416 | 0.38 | 22.11 | Hyvä |
| 2 | Ridge | 0.405 | 0.30 | 22.57 | Erinomainen |
| 3 | Naive_Regional | 0.404 | 0.58 | 21.27 | Erinomainen |
| 4 | LSTM | 0.393 | 0.33 | 22.79 | Kohtalainen |
| 5 | WeightedEnsemble | 0.389 | 0.42 | 22.53 | Kohtalainen |
| 6 | LightGBM | 0.369 | 0.39 | 23.04 | Hyvä |
| 7 | XGBoost | 0.309 | 0.51 | 23.81 | Hyvä |
| 8 | SARIMAX | -0.038 | 0.05 | 30.76 | Erinomainen |
| 9 | Mean (baseline) | -0.165 | 0.19 | 32.46 | Erinomainen |

**Huomioita:**
- Panel-aikasarja CV jakaa datan vuoden mukaan (ei indeksin), jolloin testivuosi sisältää kaikki kunnat
- Suuri hajonta CV-foldien välillä johtuu COVID-19 pandemian vaikutuksesta
- RandomForest ja Ridge suoriutuivat parhaiten, ero marginaalinen (0.416 vs. 0.405)
- RMSE-arvot ovat alkuperäisyksikössä (hoitojaksot /1000 asukasta)

### 5.2.3 Sanity check -kokeet

Mallin luotettavuuden varmistamiseksi suoritettiin neljä sanity check -koetta:

**Taulukko 5.3.** Sanity check -tulokset

| Koe | Kuvaus | R² | Tulkinta |
|-----|--------|-----|----------|
| **Ridge Lag1** | ŷ = β₀ + β₁·y(t-1) | **0.50** | Paras malli |
| **Ridge Full** | Kaikki piirteet | 0.41 | CV-tulosta vastaava |
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.45 | Oppii mean reversion |
| **Global Shuffle** | Kohde sekoitettu globaalisti | **-0.00** | Ei datavuotoa ✓ |

**Keskeiset havainnot:**

1. **Global shuffle R² ≈ 0:** Kun kohdemuuttuja sekoitettiin globaalisti (ei aluekohtaisesti), R² putosi lähelle nollaa. Tämä vahvistaa, että mallissa ei ole merkittävää datavuotoa.

2. **Ridge Lag1 voittaa muut mallit:** Ridge-regressio pelkällä viivepiirteellä (R² = 0.50) voittaa sekä Naive Regional -mallin (R² = 0.45) että täyden piirrejoukon Ridge-mallin (R² = 0.41). Datassa on **mean reversion** (β₁ < 1) – korkeat arvot laskevat ja matalat nousevat kohti keskiarvoa.

3. **Lisäpiirteet eivät tuo lisäarvoa:** Ridge täydellä piirrejoukolla (R² = 0.41) ei paranna tulosta lag1-malliin (R² = 0.50) verrattuna. Tämä osoittaa, että historiallinen käyttö dominoi ja muut selittäjät tuovat lähinnä kohinaa.

**Johtopäätös:** Erikoissairaanhoidon käyttö on vahvasti autokorreloitunut ja mean-revertoiva. Yksinkertainen lag1-malli riittää – monimutkaisemmat mallit eivät tuo lisäarvoa.

## 5.3 Tilastollinen vertailu

### 5.3.1 Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testattiin Friedman-testillä.

**Testisuureen arvo**: χ² = 9.1

**P-arvo**: 0.10

**Johtopäätös**: Mallien välillä **ei ole** tilastollisesti merkitsevää eroa (p > 0.05). Nollahypoteesia siitä, että kaikki mallit suoriutuisivat yhtä hyvin, ei voida hylätä.

**Tulkinta:** Suuri varianssi CV-foldien välillä (erityisesti COVID-19 vuosi 2020) aiheuttaa sen, että mallien väliset erot eivät ole tilastollisesti merkitseviä. Käytännössä Ridge ja LightGBM toimivat yhtä hyvin.

### 5.3.2 Mallien sijoitukset CV-foldeittain

**Taulukko 5.4.** Mallien R² arvo foldeittain

| Malli | Fold 1 (2018) | Fold 2 (2019) | Fold 3 (2020) | Fold 4 (2021) | Fold 5 (2022) |
|-------|---------------|---------------|---------------|---------------|---------------|
| Ridge | 0.65 | 0.48 | -0.25 | 0.56 | 0.28 |
| LightGBM | 0.39 | 0.36 | -0.30 | 0.57 | 0.63 |
| Random Forest | 0.29 | 0.29 | -0.07 | 0.38 | -0.35 |

**Huomio:** Fold 3 (testivuosi 2020) tuotti negatiivisia R²-arvoja kaikille malleille – COVID-19 pandemia muutti ESH-käyttöä ennustamattomalla tavalla.

## 5.4 Piirteiden merkitsevyys (SHAP-analyysi)

### 5.4.1 SHAP-arvot

Ridge-mallin piirteiden merkitsevyys arvioitiin SHAP-analyysillä.

**Taulukko 5.5.** SHAP Feature Importance (Top 8)

| Sijoitus | Piirre | Mean SHAP |
|----------|--------|-----------|
| 1 | esh_hoitojaksot_lag1 | 0.028 |
| 2 | esh_hoitojaksot_lag2 | 0.019 |
| 3 | huoltosuhde | 0.015 |
| 4 | kuolleisuus | 0.012 |
| 5 | vaesto_65plus | 0.007 |
| 6 | pth_kaynnit | 0.004 |
| 7 | sairastavuusindeksi | 0.003 |
| 8 | muuttoliike | 0.002 |

### 5.4.2 Tulkinta

**Viivepiirteet dominoivat**: Edellisen ja sitä edellisen vuoden hoitojaksojen määrä (lag1 ja lag2) ovat ylivoimaisesti tärkeimmät selittäjät. Tämä on yhdenmukaista sanity check -tulosten kanssa: yksinkertainen lag1-malli toimii parhaiten.

**Demografiset tekijät toissijaisia**: Huoltosuhde, kuolleisuus ja 65+ osuus ovat merkitseviä, mutta niiden vaikutus on huomattavasti pienempi kuin viivepiirteiden.

**Johtopäätös SHAP-analyysistä**: ESH-käyttö on vahvasti autokorreloitunut ilmiö. Terveysongelmat ovat kroonisia ja alueelliset erot pysyviä – siksi edellinen vuosi ennustaa seuraavaa parhaiten.

## 5.5 Alueelliset ennusteet (2024–2026)

### 5.5.1 Ennustemenetelmä

Ridge Lag1 -mallilla tuotettiin iteratiiviset ennusteet vuosille 2024–2026 kuntatasolla. Ennusteet aggregoitiin hyvinvointialueille seuraavasti:

**Aggregointimenetelmä (kunta → HVA):**
1. Kunnat ryhmiteltiin hyvinvointialueittain
2. Väestöpainotettu keskiarvo: HVA_ennuste = Σ(kunta_ennuste × kunta_väestö) / HVA_väestö

Tämä säilyttää kuntien väliset erot painotettuna väestöosuuksien mukaan.

### 5.5.2 Tulokset hyvinvointialueittain

**Taulukko 5.6.** ESH vuodeosastohoitojaksot /1000 as ennusteet (2024–2026)

| Hyvinvointialue | Lähtötaso | 2024 | 2025 | 2026 | Muutos | Suositus |
|-----------------|-----------|------|------|------|--------|----------|
| Ahvenanmaa | 189.3 | 176.5 | 166.3 | 158.0 | **-16.5%** | Resurssien kohdentaminen |
| Keski-Pohjanmaa | 154.0 | 148.1 | 143.4 | 139.6 | -9.3% | Seuranta |
| Etelä-Savo | 142.6 | 139.0 | 136.0 | 133.7 | -6.2% | Seuranta |
| Lappi | 132.5 | 130.8 | 129.5 | 128.4 | -3.1% | Seuranta |
| Pirkanmaa | 119.0 | 120.0 | 120.8 | 121.4 | +2.0% | Seuranta |
| Pohjois-Pohjanmaa | 99.7 | 104.5 | 108.3 | 111.4 | +11.7% | Kapasiteetin lisäys |
| Varsinais-Suomi | 96.3 | 101.7 | 106.1 | 109.6 | +13.8% | Kriittinen |
| Länsi-Uusimaa | 89.9 | 96.6 | 102.0 | 106.3 | +18.2% | Kriittinen |
| Vantaa-Kerava | 81.7 | 90.0 | 96.6 | 102.0 | **+24.8%** | Kriittinen |
| Keski-Uusimaa | 77.8 | 86.8 | 94.1 | 100.0 | **+28.5%** | Kriittinen |
| Itä-Uusimaa | 76.4 | 85.7 | 93.2 | 99.3 | **+29.9%** | Kriittinen |

**Huom:** HVA-ennusteet on aggregoitu kuntaennusteista väestöpainotetulla keskiarvolla. Kohdemuuttuja: Sotkanet ID 1257.

### 5.5.3 Trendianalyysi

**Voimakkaasti nousevat alueet (muutos >15%):**
- Itä-Uusimaa (+29.9%)
- Keski-Uusimaa (+28.5%)
- Vantaa-Kerava (+24.8%)
- Länsi-Uusimaa (+18.2%)

**Laskevat alueet (muutos <0%):**
- Ahvenanmaa (-16.5%)
- Keski-Pohjanmaa (-9.3%)
- Etelä-Savo (-6.2%)
- Lappi (-3.1%)

### 5.5.4 Toimenpidesuositukset

| Trendiluokka | Muutos | Suositeltu toimenpide |
|--------------|--------|----------------------|
| Kriittinen | >7% | Kapasiteetin merkittävä lisäys, rekrytointi |
| Nouseva | 4-7% | Resurssien varmistaminen, hoitopolkujen tehostus |
| Stabiili | 1-4% | Tilanteen seuranta |
| Laskeva | <1% | Resurssien uudelleenkohdentaminen |

## 5.6 Yhteenveto tuloksista

1. **Paras malli**: Ridge Lag1 (R² = 0.50) – yksinkertaisin malli voittaa monimutkaiset
2. **Parsimonisuus voittaa**: Lisäpiirteet heikentävät suorituskykyä (Ridge Full R² = 0.41)
3. **Validointi onnistui**: Global shuffle R² ≈ 0 – ei datavuotoa
4. **Mean reversion**: ESH-käyttö palautuu kohti keskiarvoa, Ridge oppii tämän rakenteen
5. **Alueellinen vaihtelu**: HVA-ennusteet vaihtelevat -16.5% ... +29.9%
6. **COVID-vaikutus**: Suuri hajonta CV-foldien välillä johtuu pandemiasta
