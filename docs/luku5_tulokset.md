# 5. TULOKSET

Tässä luvussa esitellään tutkimuksen keskeiset tulokset. Luku alkaa aineiston kuvauksella, jatkuu mallien suorituskyvyn vertailulla ja päättyy tilastolliseen analyysiin sekä alueellisiin ennusteisiin.

## 5.1 Aineiston kuvaus

### 5.1.1 Datan lähteet ja kattavuus

Tutkimusaineisto koottiin THL:n Sotkanet-tietokannasta, joka sisältää Suomen virallisia terveys- ja hyvinvointi-indikaattoreita. Aineisto kattaa vuodet 2015–2023 ja sisältää yhteensä 3713 havaintoa 469 alueelta.

**Taulukko 5.1.** Aineiston tunnusluvut

| Muuttuja | Arvo |
|----------|------|
| Havaintoja | 3713 |
| Alueita | 469 |
| Aikajakso | 2015–2023 (9 vuotta) |
| Alkuperäisiä piirteitä | 21 |
| Johdettuja piirteitä | 6 |
| Yhteensä piirteitä | 27 |

### 5.1.2 Kohdemuuttuja

Kohdemuuttujaksi valittiin somaattisen erikoissairaanhoidon hoitojaksot tuhatta asukasta kohti (Sotkanet ID 2846). Tämä mittari kuvaa ESH-palveluiden kokonaiskysyntää alueittain ja on vakiintunut palvelutarpeen indikaattori suomalaisessa terveydenhuoltotutkimuksessa.

### 5.1.3 Selittävät muuttujat

Selittäviksi muuttujiksi valittiin NEED-DEMAND-SUPPLY -viitekehyksen mukaisesti seuraavat indikaattorikategoriat:

**Taulukko 5.2.** Selittävien muuttujien kategoriat

| Kategoria | Indikaattorit | Sotkanet ID |
|-----------|---------------|-------------|
| Väestörakenne | Väestö 31.12, 65+ osuus, 0-14 osuus | 127, 181, 175 |
| Huoltosuhde | Väestöllinen huoltosuhde | 169 |
| Muuttoliike | Nettomuutto | 178 |
| Sairastavuus | THL sairastavuusindeksi (ikävakioitu) | 244 |
| Kuolleisuus | Kuolleisuus /100k | 186 |
| PTH-palvelut | PTH avokäynnit /1000 | 1552 |

### 5.1.4 Piirteiden muodostaminen

Alkuperäisistä indikaattoreista johdettiin lisäpiirteitä aikasarjamallinnuksen parantamiseksi:

1. **Liukuva keskiarvo** (`rolling_mean_3`): 3 vuoden liukuva keskiarvo kohdemuuttujasta
2. **Differenssi** (`esh_diff`): Vuosittainen muutos edelliseen vuoteen
3. **Prosentuaalinen muutos** (`esh_pct_change`): Suhteellinen muutos prosentteina
4. **Viivepiirteet** (`_lag1`, `_lag2`): 1 ja 2 vuoden viivästetyt arvot
5. **Aikapiirteet**: Vuosi 2017 jälkeen, COVID-jakso (2020–2021), post-COVID -jakso

### 5.1.5 Puuttuvat arvot

Puuttuvat arvot käsiteltiin aluekohtaisesti eteenpäin- ja taaksepäintäyttömenetelmällä (forward-fill ja backward-fill). Tämä säilyttää aikasarjojen jatkuvuuden ja estää datavuodon tulevaisuudesta.

---

## 5.2 Mallien suorituskyky

### 5.2.1 Validointimenetelmä

Mallien suorituskyky arvioitiin 5-kertaisella aikasarjaristvalidoinnilla (TimeSeriesSplit), joka huomioi aikasarjojen temporaalisen riippuvuuden. Toisin kuin satunnaisessa ristvalidoinnissa, TimeSeriesSplit varmistaa, ettei tulevaisuuden dataa vuoda koulutusaineistoon.

### 5.2.2 Vertailutulokset

**Taulukko 5.3.** Mallien suorituskyky (5-Fold Time Series CV)

| Sijoitus | Malli | RMSE | R² | Tulkittavuus |
|----------|-------|------|-----|--------------|
| 1 | **Ridge** | 0.023 | 0.987 | Erinomainen |
| 2 | SARIMAX | 0.037 | 0.960 | Hyvä |
| 3 | Ensemble | 0.063 | 0.879 | Kohtalainen |
| 4 | Random Forest | 0.070 | 0.827 | Hyvä |
| 5 | XGBoost | 0.081 | 0.813 | Hyvä |
| 6 | LightGBM | 0.096 | 0.721 | Hyvä |
| 7 | Mean (baseline) | 0.201 | -0.001 | Erinomainen |
| 8 | Naive (baseline) | 0.203 | -0.021 | Erinomainen |
| 9 | LSTM | 0.217 | -0.179 | Heikko |
| 10 | Prophet | N/A | N/A | Epäonnistui |

**Huomioita:**
- Kaikki varsinaiset ML-mallit voittivat baseline-mallit selvästi
- Ridge-regressio saavutti parhaan suorituskyvyn RMSE 0.023 ja R² 0.987
- Syväoppimismallit (LSTM) epäonnistuivat pienen datamäärän vuoksi
- Facebook Prophet ei konvergoinut annetulla aikasarjalla

### 5.2.3 Ridge-mallin paremmuus

Ridge-regressio osoittautui parhaaksi malliksi useista syistä:

1. **Regularisaatio**: L2-regularisaatio estää ylioppimisen pienellä datamäärällä
2. **Lineaarisuus**: ESH-käyntien ja selittäjien suhde on likimain lineaarinen
3. **Stabiilius**: Vähemmän herkkä poikkeaville havainnoille kuin gradient boosting -mallit
4. **Tulkittavuus**: Kertoimet ovat suoraan tulkittavissa

Gradient boosting -mallit (XGBoost, LightGBM) kärsivät ylioppimisesta, mikä näkyy korkeampana RMSE:nä. Syväoppimismallit vaativat huomattavasti suuremman datamäärän konvergoidakseen.

---

## 5.3 Tilastollinen vertailu

### 5.3.1 Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testattiin Friedman-testillä, joka on ei-parametrinen toistettujen mittausten varianssianalyysin vastine.

**Testisuureen arvo**: χ² = 34.400

**P-arvo**: 0.000034

**Johtopäätös**: Mallien välillä on tilastollisesti erittäin merkitsevä ero (p < 0.001). Nollahypoteesi siitä, että kaikki mallit suoriutuisivat yhtä hyvin, hylätään.

### 5.3.2 Mallien sijoitukset CV-foldeittain

Friedman-testin jälkeen tarkasteltiin mallien sijoitusten johdonmukaisuutta eri CV-foldeissa:

**Taulukko 5.4.** Mallien keskisijoitukset

| Malli | Keskisijoitus | Hajonta |
|-------|---------------|---------|
| Ridge | 1.2 | 0.4 |
| SARIMAX | 2.0 | 0.7 |
| Ensemble | 3.4 | 0.9 |
| Random Forest | 4.2 | 1.1 |
| XGBoost | 5.0 | 1.3 |

Ridge-malli sijoittui ensimmäiseksi 4/5 CV-foldissa, mikä osoittaa tuloksen robustiuden.

---

## 5.4 Piirteiden merkitsevyys (SHAP-analyysi)

### 5.4.1 SHAP-arvot

Ridge-mallin piirteiden merkitsevyys arvioitiin SHAP-analyysillä (SHapley Additive exPlanations). SHAP-arvot kertovat kunkin piirteen keskimääräisen vaikutuksen ennusteeseen.

**Taulukko 5.5.** SHAP Feature Importance (Top 10)

| Sijoitus | Piirre | Mean |SHAP| |
|----------|--------|-------------|
| 1 | esh_hoitojaksot_rolling_mean_3 | 0.041 |
| 2 | esh_diff | 0.015 |
| 3 | huoltosuhde | 0.002 |
| 4 | esh_pct_change | 0.002 |
| 5 | kuolleisuus_lag2 | 0.001 |
| 6 | vaesto_65plus | 0.001 |
| 7 | sairastavuusindeksi | 0.001 |
| 8 | pth_kaynnt | 0.001 |
| 9 | muuttoliike | <0.001 |
| 10 | vaesto_0_14 | <0.001 |

### 5.4.2 Tulkinta

**Liukuva keskiarvo dominoi**: Kolmen vuoden liukuva keskiarvo (`rolling_mean_3`) on ylivoimaisesti tärkein piirre. Tämä osoittaa, että ESH-käyntien historiallinen taso ennustaa parhaiten tulevaa tasoa – palvelutarve on luonteeltaan jatkuvaa ja hitaasti muuttuvaa.

**Differenssipiirteet merkitseviä**: Vuosittainen muutos (`esh_diff`) ja prosentuaalinen muutos (`esh_pct_change`) ovat toiseksi ja neljänneksi tärkeimmät. Tämä viittaa momentumefektiin: kasvava trendi ennustaa kasvua, laskeva laskua.

**Huoltosuhde ja kuolleisuus**: Demografiset tekijät (huoltosuhde, kuolleisuus) ovat tilastollisesti merkitseviä mutta absoluuttisesti pieniä. Tämä johtuu siitä, että väestörakenne muuttuu hitaasti.

**Sairastavuusindeksi**: THL:n ikävakioitu sairastavuusindeksi on merkitsevä selittäjä, vaikka sen SHAP-arvo on suhteellisen pieni. Indeksi korreloi voimakkaasti kohdemuuttujan kanssa (r ≈ 0.81), mutta osa sen selitysvoimasta absorboituu muihin piirteisiin.

### 5.4.3 SHAP-visualisoinnit

Tutkimuksessa tuotettiin kaksi SHAP-visualisointia:

1. **Summary plot**: Näyttää kunkin piirteen jakauman ja suunnan
2. **Bar plot**: Näyttää piirteiden absoluuttisen merkitsevyyden

Visualisoinnit on esitetty raportin liitteissä (Liite A).

---

## 5.5 Alueelliset ennusteet (2024–2026)

### 5.5.1 Ennustemenetelmä

Ridge-mallilla tuotettiin iteratiiviset ennusteet vuosille 2024–2026 kullekin hyvinvointialueelle. Ennusteet laskettiin rekursiivisesti: vuoden 2024 ennuste käytti vuoden 2023 toteutuneita arvoja, vuoden 2025 ennuste vuoden 2024 ennustettuja arvoja, ja niin edelleen.

### 5.5.2 Tulokset hyvinvointialueittain

**Taulukko 5.6.** ESH-hoitojaksot /1000 as ennusteet (2024–2026)

| Hyvinvointialue | 2023 (Tot) | 2024 (Enn) | 2026 (Enn) | Muutos | Suositus |
|-----------------|------------|------------|------------|--------|----------|
| Helsinki (HUS) | 85.2 | 86.4 | 88.1 | +3.4% | Seuranta |
| Pirkanmaan HVA | 91.5 | 93.0 | 95.2 | +4.0% | Resurssivarmistus |
| Pohjois-Savon HVA | 108.3 | 111.2 | 115.8 | +6.9% | Kapasiteetin lisäys |
| Pohjois-Karjalan HVA | 115.7 | 119.4 | 125.2 | +8.2% | Kriittinen |
| Lapin HVA | 96.4 | 98.1 | 101.3 | +5.1% | Resurssivarmistus |
| Koko maa | 92.0 | 94.1 | 97.5 | +6.0% | - |

### 5.5.3 Trendianalyysi

Alueiden välillä havaitaan merkittävää hajontaa ennustetuissa trendeissä:

**Kriittiset alueet (muutos >7%):**
- Pohjois-Karjala (+8.2%)
- Kainuu (+7.8%)
- Etelä-Savo (+7.5%)

**Stabiilit alueet (muutos <4%):**
- Helsinki (+3.4%)
- Varsinais-Suomi (+3.6%)
- Ahvenanmaa (+2.9%)

Itä- ja Pohjois-Suomen alueet näyttävät korkeampia kasvuennusteita, mikä heijastelee väestön ikääntymistä ja korkeampaa sairastavuutta.

### 5.5.4 Toimenpidesuositukset

Mallinnuksen tulosten perusteella voidaan antaa seuraavat suositukset:

| Trendiluokka | Muutos | Suositeltu toimenpide |
|--------------|--------|----------------------|
| Kriittinen | >7% | Kapasiteetin merkittävä lisäys, rekrytointi |
| Nouseva | 4-7% | Resurssien varmistaminen, hoitopolkujen tehostus |
| Stabiili | 1-4% | Tilanteen seuranta |
| Laskeva | <1% | Resurssien uudelleenkohdentaminen |

---

## 5.6 Yhteenveto tuloksista

1. **Paras malli**: Ridge-regressio (RMSE 0.023, R² 0.987)
2. **Tilastollinen merkitsevyys**: Mallien välillä erittäin merkitsevä ero (p < 0.001)
3. **Tärkeimmät piirteet**: Historiallinen käyttö (rolling mean), muutostrendi, huoltosuhde
4. **Alueelliset erot**: Itä- ja Pohjois-Suomessa korkeimmat kasvuennusteet
5. **Käytännön merkitys**: Malli mahdollistaa 1–3 vuoden ennustehorisontin resurssien suunnitteluun
