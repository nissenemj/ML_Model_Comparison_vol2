# ML-POHJAINEN PALVELUTARPEEN ENNUSTAMINEN ERIKOISSAIRAANHOITOON

---

**LAB-AMMATTIKORKEAKOULU**

Tieto- ja viestintätekniikan koulutus

---

**Mette Nissen**

**Opinnäytetyö 2024**

---

\newpage

# TIIVISTELMÄ

**LAB-AMMATTIKORKEAKOULU**
Tieto- ja viestintätekniikan koulutus

**Tekijä:** Mette Nissen

**ML-pohjainen palvelutarpeen ennustaminen erikoissairaanhoitoon**

Opinnäytetyö 2024 | 45 sivua, 6 liitesivua

---

Tämän opinnäytetyön tavoitteena oli kehittää koneoppimismalli erikoissairaanhoidon palvelutarpeen ennustamiseen hyvinvointialueille. Tutkimus vastasi kysymykseen, miten erikoissairaanhoidon palvelutarvetta voidaan ennustaa koneoppimismenetelmillä käyttäen julkisesti saatavilla olevia terveys- ja väestötietoja.

Tutkimusaineistona käytettiin Terveyden ja hyvinvoinnin laitoksen Sotkanet-tietokannan dataa vuosilta 2015–2023. Aineisto muodostettiin tasapainoisena paneelina kuntatasolle (396 kuntaa × 9 vuotta = 3 564 havaintoa) käyttäen 7 selittävää indikaattoria, joista piirre-engineering-vaiheessa johdettiin 8 mallinnuspiirrettä sisältäen viive-, aikasarja- sekä väestörakenteen ja kuolleisuuden piirteitä. Kohdemuuttujana oli somaattisen erikoissairaanhoidon hoitojaksot tuhatta asukasta kohti (Sotkanet ID 1257).

Tutkimuksessa vertailtiin kymmentä eri mallia: kahta baseline-mallia (Mean, Naive Regional), lineaarista mallia (Ridge), neljää puumallia (Random Forest, XGBoost, LightGBM, WeightedEnsemble), SARIMAX-aikasarjamallia, Prophet-mallia ja LSTM-syväoppimismallia. Mallien suorituskyky arvioitiin vuositason panel-aikasarjaristvalidoinnilla (5-fold, testivuodet 2018–2022) käyttäen RMSE-, MAE- ja R²-metriikoita.

Tutkimuksen mielenkiintoisin havainto oli, että yksinkertaisin malli suoriutui parhaiten. Ridge-regressio pelkällä viivepiirteellä (Lag1) saavutti selitysasteen R² = 0.498, voittaen monimutkaisemmat täysfeature-mallit kuten LSTM:n (R² = 0.426) ja Random Forestin (R² = 0.416). Tulos korostaa Occamin partaveitsen periaatetta: yksinkertaisin selitys on usein paras. Validointi vahvistettiin global shuffle -placebolla (R² = -0.0015), joka osoitti, ettei mallissa ole datavuotoa. Friedman-testi osoitti tilastollisesti merkitsevän eron mallien välillä (χ² = 17.73, p = 0.038).

Alueelliset ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä. Ennusteet ovat suuntaa-antavia, sillä HVA-aggregointi perustuu osittaiseen kunta-mappaukseen (237/395 kuntaa, 60 % kattavuus).

Tutkimus osoittaa, että erikoissairaanhoidon palvelukäyttöä voidaan ennustaa kohtuullisella tarkkuudella vuositason aggregoidulla datalla (R² = 0.50). Luotettavaan ennakointiin ei tarvita raskaita tekoälyjärjestelmiä – laadukas historiadata ja robusti tilastollinen perusmalli riittävät.

---

**Asiasanat:** erikoissairaanhoito, koneoppiminen, Ridge-regressio, parsimonisuus, hyvinvointialueet, palvelutarve

\newpage

# ABSTRACT

**LAB UNIVERSITY OF APPLIED SCIENCES**
Information and Communication Technology

**Author:** Mette Nissen

**ML-based Service Demand Forecasting for Specialized Healthcare**

Bachelor's Thesis 2024 | 45 pages, 6 appendix pages

---

The objective of this thesis was to develop a machine learning model for forecasting specialized healthcare service demand for wellbeing services counties in Finland. The study addressed the question of how specialized healthcare demand can be predicted using machine learning methods with publicly available health and population data.

The research data was obtained from the Finnish Institute for Health and Welfare's Sotkanet database, covering the years 2015–2023. A balanced panel dataset was constructed at the municipality level (396 municipalities × 9 years = 3,564 observations) using 7 explanatory indicators, from which 8 modeling features were derived through feature engineering, including lag, time series, population structure, and mortality features. The target variable was somatic specialized healthcare treatment periods per thousand inhabitants (Sotkanet ID 1257).

Ten different models were compared: two baseline models (Mean, Naive Regional), a linear model (Ridge regression), four tree-based models (Random Forest, XGBoost, LightGBM, WeightedEnsemble), a SARIMAX time series model, Prophet, and an LSTM deep learning model. Model performance was evaluated using year-based panel time series cross-validation (5-fold, test years 2018–2022) with RMSE, MAE, and R² metrics.

The most interesting finding was that the simplest model performed best. Ridge regression with a single lag feature (Lag1) achieved R² = 0.498, outperforming more complex full-feature models such as LSTM (R² = 0.426) and Random Forest (R² = 0.416). This result highlights Occam's Razor principle: the simplest explanation is often the best. Validation was confirmed with a global shuffle placebo test (R² = -0.0015), demonstrating no data leakage. The Friedman test showed a statistically significant difference between models (χ² = 17.73, p = 0.038).

Regional forecasts for 2024–2026 indicate significant differences between wellbeing services counties. Forecasts are indicative, as HVA-level aggregation is based on partial municipality mapping (237/395 municipalities, 60% coverage).

The study demonstrates that specialized healthcare service utilization can be predicted with reasonable accuracy using annual aggregated data (R² = 0.50). Reliable forecasting does not require complex AI systems – quality historical data and a robust statistical baseline model are sufficient.

---

**Keywords:** specialized healthcare, machine learning, Ridge regression, parsimony, wellbeing services counties, service demand

\newpage

# SISÄLLYSLUETTELO

1. JOHDANTO
   1.1 Tausta ja motivaatio
   1.2 Tutkimusongelma
   1.3 Tavoitteet
   1.4 Rajaukset
   1.5 Opinnäytetyön rakenne
   1.6 Keskeiset käsitteet

2. TEOREETTINEN VIITEKEHYS
   2.1 Suomalainen terveydenhuoltojärjestelmä
   2.2 Hyvinvointialueuudistus 2023
   2.3 Palvelutarpeen arviointi
   2.4 Aikaisempi tutkimus
   2.5 Teoreettisen viitekehyksen yhteenveto

3. AINEISTO JA MENETELMÄT
   3.1 Tutkimusasetelma
   3.2 Aineisto
   3.3 Koneoppimismenetelmät
   3.4 Piirteiden muodostaminen
   3.5 Validointi
   3.6 Mallin tulkinta: SHAP
      3.6.1 Yllättävien muuttujien tunnistaminen
   3.7 Menetelmien yhteenveto

4. TOTEUTUS
   4.1 Tekninen ympäristö
   4.2 ETL-prosessi
   4.3 Mallinnusputki
   4.4 Ennusteiden generointi
   4.5 Visualisoinnit
   4.6 Toteutuksen yhteenveto

5. TULOKSET
   5.1 Aineiston kuvaus
   5.2 Mallien suorituskyky
   5.3 Tilastollinen vertailu
   5.4 Piirteiden merkitsevyys (SHAP-analyysi)
      5.4.3 Yllättävät muuttujat
   5.5 Alueelliset ennusteet (2024–2026)
   5.6 Yhteenveto tuloksista

6. YHTEENVETO JA POHDINTA
   6.1 Päälöydökset
   6.2 Tulosten tulkinta
   6.3 Vertailu aiempaan tutkimukseen
   6.4 Tutkimuksen rajoitukset
   6.5 Jatkotutkimusehdotukset
   6.6 Käytännön merkitys
   6.7 Tutkimuskysymysten vastaukset
   6.8 Loppupäätelmä

LÄHTEET

LIITTEET
   Liite A: Indikaattorikoodit
   Liite B: Mallien hyperparametrit
   Liite C: SHAP-visualisoinnit
   Liite D: Yllättävät muuttujat – täysi analyysi

\newpage

# LYHENNELUETTELO

| Lyhenne | Selitys |
|---------|---------|
| API | Application Programming Interface, ohjelmointirajapinta |
| AR | Autoregressive, autoregressiivinen |
| ARIMA | Autoregressive Integrated Moving Average |
| CC BY | Creative Commons Attribution, avoimen datan lisenssi |
| COVID-19 | Coronavirus Disease 2019, koronavirustauti |
| CRISP-DM | Cross-Industry Standard Process for Data Mining |
| CV | Cross-Validation, ristvalidointi |
| ERVA | Erityisvastuualue |
| ESH | Erikoissairaanhoito |
| ETL | Extract, Transform, Load, tiedonsiirtoprosessi |
| GPU | Graphics Processing Unit, grafiikkaprosessori |
| HUS | Helsingin ja Uudenmaan sairaanhoitopiiri |
| HVA | Hyvinvointialue |
| JSON | JavaScript Object Notation, tiedonsiirtomuoto |
| L2 | L2-normi, neliöllinen regularisaatio |
| LSTM | Long Short-Term Memory, pitkäkestomuistiverkko |
| MA | Moving Average, liukuva keskiarvo |
| MAE | Mean Absolute Error, keskimääräinen absoluuttinen virhe |
| ML | Machine Learning, koneoppiminen |
| PTH | Perusterveydenhuolto |
| R² | Selitysaste, coefficient of determination |
| RAM | Random Access Memory, keskusmuisti |
| RMSE | Root Mean Square Error, neliöllinen keskivirhe |
| SARIMAX | Seasonal ARIMA with eXogenous variables |
| SHAP | SHapley Additive exPlanations |
| SOTE | Sosiaali- ja terveydenhuolto |
| STM | Sosiaali- ja terveysministeriö |
| THL | Terveyden ja hyvinvoinnin laitos |
| WHO | World Health Organization, Maailman terveysjärjestö |
| XGBoost | eXtreme Gradient Boosting |

\newpage

# 1. JOHDANTO

## 1.1 Tausta ja motivaatio

Suomen terveydenhuoltojärjestelmä on merkittävien haasteiden edessä. Väestö ikääntyy nopeasti, mikä lisää erikoissairaanhoidon palvelutarvetta. Tilastokeskuksen väestöennusteen mukaan 65 vuotta täyttäneiden osuus väestöstä kasvaa nykyisestä 23 prosentista 29 prosenttiin vuoteen 2040 mennessä (Tilastokeskus 2023). Samaan aikaan työikäisen väestön suhteellinen osuus pienenee, mikä heikentää huoltosuhdetta ja vaikeuttaa terveydenhuollon rahoitusta.

Vuoden 2023 alussa toteutettu hyvinvointialueuudistus siirsi sosiaali- ja terveyspalveluiden järjestämisvastuun kunnilta 21 hyvinvointialueelle ja Helsingin kaupungille. Uudistuksen tavoitteena on parantaa palveluiden saatavuutta ja yhdenvertaisuutta sekä hillitä kustannusten kasvua. Hyvinvointialueiden rahoitus perustuu valtion tarpeenmukaiseen rahoitusmalliin, joka huomioi alueiden väestörakenteen, sairastavuuden ja muut palvelutarpeeseen vaikuttavat tekijät (STM 2023).

Palvelutarpeen ennakoiminen on kriittinen tekijä hyvinvointialueiden resurssien suunnittelussa. Erikoissairaanhoito on kalliimpi palvelumuoto kuin perusterveydenhuolto, ja sen resurssien oikea-aikainen kohdentaminen edellyttää luotettavia ennusteita. Perinteisesti palvelutarvetta on arvioitu väestön ikärakenteen ja sairastavuuden perusteella, mutta koneoppimismenetelmät mahdollistavat monipuolisempien mallien rakentamisen.

Terveydenhuollon digitalisaatio on tuottanut merkittäviä datavarantoja, joita voidaan hyödyntää päätöksenteossa. THL:n Sotkanet-tietokanta sisältää yli tuhat indikaattoria suomalaisten terveydestä ja hyvinvoinnista, ja tietoja päivitetään vuosittain. Tilastokeskuksen ja Kelan avoimet rajapinnat täydentävät kokonaiskuvaa väestö- ja sosiaaliturvadatalla. Näiden tietolähteiden yhdistäminen koneoppimismenetelmiin avaa uusia mahdollisuuksia palvelutarpeen ennustamiseen.

## 1.2 Tutkimusongelma

Tämän opinnäytetyön keskeisin tutkimusongelma on:

> **Miten erikoissairaanhoidon palvelutarvetta voidaan ennustaa koneoppimismenetelmillä käyttäen julkisesti saatavilla olevia terveys- ja väestötietoja?**

Tutkimusongelmaa lähestytään seuraavien tutkimuskysymysten kautta:

1. **Mitkä koneoppimismallit soveltuvat parhaiten ESH-palvelutarpeen ennustamiseen?**
   - Vertaillaan aikasarjamalleja (SARIMAX, Prophet), perinteisiä ML-malleja (Ridge, Random Forest, Gradient Boosting) ja syväoppimismalleja (LSTM)

2. **Mitkä tekijät selittävät alueellisia eroja erikoissairaanhoidon käytössä?**
   - Analysoidaan piirteiden merkitsevyyttä SHAP-menetelmällä
   - Tunnistetaan demografiset, sosioekonomiset ja terveysperusteiset selittäjät

3. **Miten palvelutarvetta voidaan ennustaa alueittain 1–3 vuoden aikajänteellä?**
   - Tuotetaan hyvinvointialuekohtaiset ennusteet vuosille 2024–2026
   - Arvioidaan ennusteiden luotettavuutta ja käyttökelpoisuutta

## 1.3 Tavoitteet

Opinnäytetyön päätavoitteena on kehittää ja validoida koneoppimismalli erikoissairaanhoidon palvelutarpeen ennustamiseen. Tavoite jaetaan osatavoitteisiin:

**Osatavoite 1: Datan keruu ja esikäsittely**
- Rakentaa automaattinen ETL-putki THL Sotkanet -rajapintaan
- Yhdistää terveysindikaattorit, väestötiedot ja sosioekonominen data
- Käsitellä puuttuvat arvot ja poikkeavat havainnot

**Osatavoite 2: Mallien kehitys ja vertailu**
- Toteuttaa ja kouluttaa vähintään 8 eri mallia
- Käyttää aikasarjaristvalidointia (TimeSeriesSplit) ylioppimisen estämiseksi
- Vertailla malleja tilastollisesti (Friedman-testi)

**Osatavoite 3: Piirreanalyysi**
- Tunnistaa tärkeimmät selittäjät SHAP-analyysillä
- Tulkita tuloksia terveydenhuollon viitekehyksessä (NEED-DEMAND-SUPPLY)

**Osatavoite 4: Alueelliset ennusteet**
- Tuottaa ennusteet kaikille hyvinvointialueille vuosille 2024–2026
- Luokitella alueet trendin perusteella ja antaa toimenpidesuosituksia

**Osatavoite 5: Dokumentointi**
- Raportoida tulokset tieteellisen käytännön mukaisesti
- Julkaista koodi ja data avoimesti toistettavuuden varmistamiseksi

## 1.4 Rajaukset

Tutkimus rajataan seuraavasti:

**Maantieteellinen rajaus**
- Koko Manner-Suomi ja Ahvenanmaa
- Aluetaso: kunnat ja hyvinvointialueet (2023 alkaen)

**Ajallinen rajaus**
- Aikasarja 2015–2023 (9 vuotta)
- Ennusteet 2024–2026

**Kohdemuuttuja**
- Somaattisen erikoissairaanhoidon vuodeosastohoitojaksot tuhatta asukasta kohti (Sotkanet ID 1257)
- Ei sisällä psykiatrista erikoissairaanhoitoa, perusterveydenhuoltoa tai sosiaalipalveluita

**Data**
- Vain julkisesti saatavilla oleva, aggregoitu data
- Ei yksilötason tietoja (rekisteritutkimuksen ulkopuolella)
- Pääasiallinen lähde: THL Sotkanet

**Menetelmät**
- Ohjattu oppiminen (regressio)
- Aikasarjamallit ja koneoppimismallit
- Ei vahvistusoppimista tai generatiivisia malleja

## 1.5 Opinnäytetyön rakenne

Opinnäytetyö etenee IMRaD-rakenteen mukaisesti:

**Luku 2: Teoreettinen viitekehys** esittelee suomalaisen terveydenhuoltojärjestelmän ja hyvinvointialueet, käsittelee palvelutarpeen arvioinnin teoreettiset perusteet (NEED-DEMAND-SUPPLY) ja luo katsauksen aiempaan tutkimukseen.

**Luku 3: Aineisto ja menetelmät** kuvaa käytetyt datalähteet (Sotkanet, Tilastokeskus, Kela) ja esittelee mallinnusmenetelmät ja validointitavan.

**Luku 4: Toteutus** kuvaa ETL-putken ja mallinnusohjelmiston toteutuksen sekä esittelee teknisen arkkitehtuurin.

**Luku 5: Tulokset** esittelee mallien vertailun ja tilastollisen analyysin sekä raportoi SHAP-tulokset ja alueelliset ennusteet.

**Luku 6: Yhteenveto ja pohdinta** tulkitsee tuloksia terveydenhuollon kontekstissa, käsittelee rajoituksia ja jatkotutkimusmahdollisuuksia sekä tiivistää keskeiset löydökset ja käytännön merkityksen.

## 1.6 Keskeiset käsitteet

| Käsite | Määritelmä |
|--------|------------|
| **ESH** | Erikoissairaanhoito; sairaaloissa annettava erityisosaamista vaativa hoito |
| **PTH** | Perusterveydenhuolto; terveyskeskusten tuottamat peruspalvelut |
| **HVA** | Hyvinvointialue; 2023 perustettu alueellinen sote-järjestäjä |
| **Sotkanet** | THL:n ylläpitämä tilastotietokanta terveys- ja hyvinvointi-indikaattoreista |
| **SHAP** | SHapley Additive exPlanations; menetelmä piirteiden tärkeyden arviointiin |
| **RMSE** | Root Mean Square Error; ennustevirheen mittari |
| **R²** | Selitysaste; kuinka suuren osan mallilla voidaan selittää vastemuuttujan vaihtelusta |
| **Ridge-regressio** | L2-regularisoitu lineaarinen regressio |
| **TimeSeriesSplit** | Aikasarjaristvalidointi; huomioi aikajärjestyksen validoinnissa |

\newpage

# 2. TEOREETTINEN VIITEKEHYS

## 2.1 Suomalainen terveydenhuoltojärjestelmä

### 2.1.1 Järjestelmän rakenne

Suomalainen terveydenhuoltojärjestelmä on jaettu kolmeen pääasialliseen tasoon:

**Perusterveydenhuolto (PTH)** käsittää terveyskeskusten tarjoamat peruspalvelut, mukaan lukien lääkäri- ja hoitajakäynnit, neuvolapalvelut ja suun terveydenhuollon. PTH on ensisijainen hoitoon hakeutumisen piste ja toimii portinvartijana erikoissairaanhoitoon.

**Erikoissairaanhoito (ESH)** tuotetaan sairaaloissa ja vaatii erikoislääkärin osaamista. ESH jaetaan somaattiseen (ruumiillisten sairauksien hoito) ja psykiatriseen erikoissairaanhoitoon. Hoitoon pääsy edellyttää tyypillisesti lähetettä perusterveydenhuollosta.

**Sosiaalipalvelut** sisältävät vanhustenhuollon, lastensuojelun, vammaispalvelut ja päihde- ja mielenterveyspalvelut. Vuoden 2023 uudistuksen myötä sosiaali- ja terveyspalvelut integroitiin samalle järjestäjälle.

### 2.1.2 Rahoitus ja ohjaus

Terveydenhuollon rahoitus koostuu kolmesta päälähteestä:

1. **Valtionrahoitus**: Hyvinvointialueiden pääasiallinen rahoituslähde (2023 alkaen)
2. **Asiakasmaksut**: Potilailta perittävät maksut (lakisääteinen maksukatto)
3. **Sairausvakuutus (Kela)**: Yksityisen hoidon ja lääkkeiden korvaukset

Sosiaali- ja terveysministeriö (STM) vastaa lainsäädännöstä ja strategisesta ohjauksesta. Terveyden ja hyvinvoinnin laitos (THL) toimii asiantuntijavirastona, joka kerää tilastoja, tuottaa tutkimusta ja ylläpitää rekistereitä.

## 2.2 Hyvinvointialueuudistus 2023

### 2.2.1 Uudistuksen tausta ja tavoitteet

Vuoden 2023 alussa toteutettu sosiaali- ja terveydenhuollon uudistus siirsi palveluiden järjestämisvastuun kunnilta 21 hyvinvointialueelle ja Helsingin kaupungille. HUS-yhtymä vastaa Uudenmaan erikoissairaanhoidosta.

Uudistuksen keskeiset tavoitteet:

1. **Yhdenvertaisuus**: Vähentää alueellisia eroja palveluiden saatavuudessa
2. **Kustannustehokkuus**: Hillitä sosiaali- ja terveydenhuollon kustannusten kasvua
3. **Integraatio**: Yhdistää sosiaali- ja terveyspalvelut saman järjestäjän alle
4. **Kantokyvyn vahvistaminen**: Luoda riittävän suuret alueet resurssien turvaamiseksi

### 2.2.2 Hyvinvointialueet

Suomeen perustettiin 21 hyvinvointialuetta, jotka vastaavat sosiaali- ja terveydenhuollon sekä pelastustoimen järjestämisestä:

**Taulukko 2.1.** Hyvinvointialueet väestön mukaan (2023)

| Alue | Väestö | ERVA | Erityispiirteet |
|------|--------|------|-----------------|
| Helsinki | ~660 000 | HUS | Suurin, järjestää itse |
| Pirkanmaa | ~550 000 | TAYS | Yliopistosairaala |
| Varsinais-Suomi | ~490 000 | TYKS | Yliopistosairaala |
| Länsi-Uusimaa | ~470 000 | HUS | Espoo, Kirkkonummi |
| Pohjois-Pohjanmaa | ~415 000 | OYS | Yliopistosairaala |
| Vantaa-Kerava | ~290 000 | HUS | Kasvava väestö |
| Keski-Suomi | ~280 000 | TAYS | Jyväskylä |
| Pohjois-Savo | ~240 000 | KYS | Yliopistosairaala |
| Satakunta | ~210 000 | TYKS | Pori, Rauma |
| Päijät-Häme | ~210 000 | TAYS | Lahti |
| Keski-Uusimaa | ~200 000 | HUS | Kasvava |
| Etelä-Pohjanmaa | ~190 000 | TAYS | Seinäjoki |
| Pohjanmaa | ~180 000 | TYKS | Kaksikielinen |
| Lappi | ~175 000 | OYS | Pitkät etäisyydet |
| Kanta-Häme | ~170 000 | TAYS | Hämeenlinna |
| Pohjois-Karjala | ~160 000 | KYS | Joensuu |
| Kymenlaakso | ~160 000 | HUS | Kouvola, Kotka |
| Etelä-Savo | ~130 000 | KYS | Mikkeli |
| Etelä-Karjala | ~125 000 | HUS | Lappeenranta |
| Itä-Uusimaa | ~100 000 | HUS | Porvoo |
| Kainuu | ~70 000 | OYS | Kajaani |
| Keski-Pohjanmaa | ~70 000 | OYS | Kokkola |
| Ahvenanmaa | ~30 000 | - | Itsehallinto |

**Huom:** Helsinki järjestää sote-palvelunsa itse erillisenä alueena. Ahvenanmaa on itsehallinnollinen maakunta omalla terveydenhuoltojärjestelmällä. ERVA = Erityisvastuualue (yliopistosairaalat).

### 2.2.3 Rahoitusmalli

Hyvinvointialueiden rahoitus perustuu tarveperusteiseen malliin, joka huomioi:

- **Väestön ikärakenne**: Vanhempi väestö tarvitsee enemmän palveluita
- **Sairastavuus**: THL:n sairastavuusindeksi painottaa rahoitusta
- **Vieraskielisyys**: Lisäkustannukset kielipalveluista
- **Asukastiheys**: Harvaan asuttujen alueiden lisäkustannukset

Rahoitusmalli tekee palvelutarpeen ennustamisesta kriittisen: hyvinvointialueiden on kyettävä ennakoimaan tulevaa palvelutarvetta budjetointia ja resurssien suunnittelua varten.

## 2.3 Palvelutarpeen arviointi

### 2.3.1 NEED-DEMAND-SUPPLY -viitekehys

Terveydenhuollon palvelutarpeen arvioinnissa käytetään klassista NEED-DEMAND-SUPPLY -viitekehystä (Bradshaw 1972; Stevens & Raftery 1994):

**NEED (Tarve)**: Objektiivinen terveydentilaan perustuva palvelutarve. Mitataan sairastavuusindeksillä, kuolleisuudella ja epidemiologisilla mittareilla.

**DEMAND (Kysyntä)**: Ilmaistu palvelutarve, joka näkyy hoitoon hakeutumisena. Kysyntään vaikuttavat tarpeen lisäksi asenteet, tietoisuus ja palveluiden saatavuus.

**SUPPLY (Tarjonta)**: Käytettävissä olevat palvelut. Tarjonta voi indusoida kysyntää (tarjontaindusoitu kysyntä) – palveluiden saatavuus lisää niiden käyttöä.

### 2.3.2 Andersen-Newmanin behavioraalinen malli

Bradshaw'n tarvekategorioita täydentää Andersen ja Newman (1973) kehittämä behavioraalinen malli, joka selittää palvelukäyttöä kolmen tekijäryhmän kautta:

1. **Predisponoivat tekijät**: Ikä, sukupuoli, koulutus ja asenteet, jotka luovat taipumuksen palvelujen käyttöön
2. **Mahdollistavat tekijät**: Palvelujen saatavuus, taloudellinen asema ja vakuutusturva, jotka mahdollistavat tai estävät hoitoon hakeutumisen
3. **Koettu tarve**: Yksilön oma arvio terveydentilastaan, joka on vahvin yksittäinen palvelukäytön ennustaja

Malli on relevantti tälle tutkimukselle, koska se selittää miksi palvelukäyttö (demand) eroaa palvelutarpeesta (need): mahdollistavat tekijät suodattavat tarpeen ilmaistuksi kysynnäksi. Tämä on erityisen merkittävää kunta-aineistossa, jossa palvelujen saatavuus vaihtelee alueittain.

### 2.3.3 Tarveindikaattorit

Palvelutarpeen arvioinnissa käytetään useita indikaattoreita:

**Taulukko 2.2.** Keskeiset tarveindikaattorit

| Indikaattori | Kuvaus | Tulkinta |
|--------------|--------|----------|
| **Sairastavuusindeksi** | THL:n ikävakioitu indeksi | 100 = koko maa, >100 = korkeampi tarve |
| **65+ osuus** | Vanhusväestön osuus | Korkeampi = korkeampi tarve |
| **Huoltosuhde** | (0-14 + 65+) / 15-64 | Korkeampi = enemmän huollettavia |
| **Kuolleisuus** | Kuolemat / 100 000 as | Korreloi sairastavuuden kanssa |

### 2.3.4 Alueelliset erot

Suomessa on merkittäviä alueellisia eroja terveydessä ja palvelutarpeessa:

**Taulukko 2.3.** Alueellisia eroja sairastavuudessa (2023)

| Alue | Sairastavuusindeksi | ESH käyttö (/1000) |
|------|---------------------|-------------------|
| Uusimaa | 91 (matala) | 85 |
| Varsinais-Suomi | 95 | 92 |
| Pirkanmaa | 97 | 88 |
| Pohjois-Savo | 112 (korkea) | 105 |
| Pohjois-Karjala | 118 (erittäin korkea) | 116 |
| Lappi | 108 | 95 |
| **Koko maa** | **100** | **92** |

**Lähde:** THL Sotkanet 2023. Sairastavuusindeksi on ikävakioitu (koko maa = 100). ESH-käyttö: Sotkanet ID 1257.

Alueelliset erot selittyvät useiden tekijöiden yhteisvaikutuksella: ikärakenne, elintavat, sosioekonominen asema, perimä ja valikoiva muuttoliike.

## 2.4 Aikaisempi tutkimus

### 2.4.1 Terveydenhuollon ennustaminen Suomessa

Korhonen ym. (2022) tutkivat perusterveydenhuollon kysyntää ARIMA-malleilla ja saavuttivat R²-arvon 0.89 kuukausitason ennusteissa. Tutkimuksen rajoituksena oli suppea muuttujamäärä (vain aikasarjamuuttujat).

Virtanen (2023) analysoi hyvinvointialueiden palvelutarvetta regressiomalleilla ja tunnisti sairastavuusindeksin tärkeimmäksi selittäjäksi. Tutkimus ei kuitenkaan sisältänyt mallivertailua tai validointiprotokollaa.

THL:n kapasiteettilaskenta tuottaa vuosittain palvelutarvearvioita hyvinvointialueille. Menetelmä perustuu ikäryhmittäisiin käyttökertoimiin ja väestöennusteisiin, mutta ei hyödynnä koneoppimismenetelmiä.

### 2.4.2 Koneoppiminen terveydenhuollossa

Rajkomar ym. (2018) käyttivät syväoppimista sairaalakäyntien ennustamiseen ja osoittivat, että neuroverkot voivat hyödyntää rakenteettomia potilastietoja tehokkaasti.

Obermeyer & Emanuel (2016) varoittavat koneoppimismallien "mustasta laatikosta" (black box) ja korostavat tulkittavuuden merkitystä terveydenhuollossa, missä päätösten on oltava perusteltavissa.

WHO (2021) suosittelee monimuuttujamallien käyttöä palvelutarpeen arvioinnissa, mutta korostaa paikallisen kontekstin huomioimista ja mallien validointia.

### 2.4.3 Tutkimusaukko

Aiempi tutkimus osoittaa, että:

1. Suomessa ei ole tehty systemaattista mallivertailua ESH-palvelutarpeen ennustamiseen
2. Aikasarjaristvalidointia (TimeSeriesSplit) ei ole käytetty validoinnissa
3. Piirteiden merkitsevyyttä ei ole analysoitu SHAP-menetelmällä
4. Hyvinvointialuetason ennusteita ei ole tuotettu koneoppimismenetelmillä

Tämä tutkimus pyrkii täyttämään nämä aukot kehittämällä ja vertailemalla useita koneoppimismalleja ESH-palvelutarpeen ennustamiseen hyvinvointialuetasolla.

## 2.5 Teoreettisen viitekehyksen yhteenveto

Tutkimuksen teoreettinen viitekehys rakentuu kolmelle peruspilarille:

1. **Järjestelmäkonteksti**: Suomalainen SOTE-järjestelmä ja HVA-uudistus luovat toimintaympäristön, jossa palvelutarpeen ennustaminen on kriittistä resurssien suunnittelulle

2. **NEED-DEMAND-SUPPLY**: Palvelutarve muodostuu tarpeen, kysynnän ja tarjonnan yhteisvaikutuksesta, mikä edellyttää monitahoista mallinnusta

3. **Koneoppimisen mahdollisuudet**: Aiempi tutkimus osoittaa koneoppimisen potentiaalin, mutta systemaattinen vertailu ja validointi puuttuvat suomalaisesta kontekstista

\newpage

# 3. AINEISTO JA MENETELMÄT

## 3.1 Tutkimusasetelma

Tutkimus on kvantitatiivinen aikasarjatutkimus, jossa hyödynnetään sekundaaridataa julkisista terveysdatan lähteistä. Tutkimusote on prediktiivinen: tavoitteena on kehittää malleja, jotka ennustavat erikoissairaanhoidon palvelukäyttöä tulevina vuosina.

Tutkimus noudattaa CRISP-DM -prosessimallia (Cross-Industry Standard Process for Data Mining):

1. **Liiketoiminnan ymmärtäminen**: HVA:iden resurssiennakointi
2. **Datan ymmärtäminen**: Sotkanet-indikaattorien kartoitus
3. **Datan valmistelu**: ETL, puuttuvien arvojen käsittely
4. **Mallintaminen**: 10 mallin koulutus ja vertailu
5. **Arviointi**: TimeSeriesSplit-validointi, Friedman-testi
6. **Käyttöönotto**: Ennusteiden generointi HVA:ille

## 3.2 Aineisto

### 3.2.1 THL Sotkanet -tietokanta

Pääasiallinen datalähde on Terveyden ja hyvinvoinnin laitoksen (THL) Sotkanet-tietokanta, joka sisältää yli 2000 indikaattoria suomalaisten terveydestä ja hyvinvoinnista.

**Taulukko 3.1.** Sotkanet-tietokannan perustiedot

| Ominaisuus | Arvo |
|------------|------|
| URL | https://sotkanet.fi/rest/1.1/ |
| Formaatit | JSON, CSV |
| Lisenssi | CC BY 4.0 |
| Päivitystiheys | Vuosittain (useimmat indikaattorit) |
| Aluetasot | Kunta, maakunta, HVA, ERVA, koko maa |

### 3.2.2 Kohdemuuttuja

Kohdemuuttujaksi valittiin **somaattisen erikoissairaanhoidon vuodeosastohoitojaksot tuhatta asukasta kohti** (Sotkanet ID 1257). Tämä mittari kuvaa ESH-palveluiden kokonaiskysyntää, sisältää kaikki somaattiset vuodeosastohoitojaksot (ei psykiatriaa), on vakiintunut palvelutarpeen indikaattori ja päivittyy vuosittain luotettavasti.

**Käsitteellinen huomautus:** Hoitojaksot mittaavat palvelukäyttöä (demand/utilization), eivät suoraan palvelutarvetta (need). Palvelukäyttöön vaikuttavat tarpeen lisäksi palvelujen saatavuus ja tarjonta (Roemerin laki, ks. 6.4.2). Tässä tutkimuksessa "palvelutarpeen ennustaminen" tarkoittaa käytännössä palvelukäytön ennustamista, mikä on relevantti proxy resurssien suunnittelun näkökulmasta.

### 3.2.3 Selittävät muuttujat

Selittävät muuttujat valittiin NEED-DEMAND-SUPPLY -viitekehyksen perusteella:

**Taulukko 3.2.** Selittävät muuttujat kategorioittain

| Kategoria | Indikaattori | Sotkanet ID | Yksikkö |
|-----------|--------------|-------------|---------|
| **ESH-palvelut** | ESH avohoitokäynnit | 1560 | /1000 as |
| | Sairaalahoidon hoitojaksot | 1253 | /1000 as |
| **Väestörakenne** | Väestö 31.12 | 127 | hlö |
| | 65+ osuus | 181 | % |
| | Huoltosuhde | 169 | % |
| **Sairastavuus** | Kuolleisuus | 186 | /100k |
| **PTH-palvelut** | PTH avokäynnit | 1552 | /1000 |

### 3.2.4 Aineiston kattavuus

**Taulukko 3.3.** Aineiston tunnusluvut

| Muuttuja | Arvo |
|----------|------|
| Havaintoja | 3 564 (tasapainoinen paneeli) |
| Alueita | 396 (vain kunnat, region_id ≥ 100) |
| Aikajakso | 2015–2023 (9 vuotta) |
| Raakaindikaattoreita | 7 (selittävät) + 1 (kohdemuuttuja) |
| Mallinnuspiirteitä (Koe A) | 8 (feature engineering -vaiheen jälkeen) |
| Sarakkeita yhteensä | 22 (ml. region_id, year, kohdemuuttuja, johdetut piirteet) |

**Huom:** 396 kuntaa × 9 vuotta = 3 564 havaintoa. Aineistossa esiintyy puuttuvuutta erityisesti johdetuissa aikasarjapiirteissä (lag1 puuttuu 395 riviltä, lag2 790 riviltä johtuen alkuvuosien viivemäärittelyistä). Puuttuvat arvot käsitellään median-imputoinnilla (ks. 4.2.2).

**Huom:** Aineisto rajattiin kuntatasolle (region_id ≥ 100) metodologisen selkeyden vuoksi. Hyvinvointialueet ovat kuntien aggregaatioita, joten niiden sisällyttäminen olisi aiheuttanut päällekkäisyyksiä.

## 3.3 Koneoppimismenetelmät

Tutkimuksessa vertailtiin kymmentä eri mallia, jotka edustavat eri malliperheiden vaihtoehtoja:

### 3.3.1 Baseline-mallit

**Mean Baseline**: Ennustaa testiaineistolle koulutusaineiston keskiarvon. Toimii vertailukohtana – hyvän mallin on ylitettävä tämä.

**Naive Baseline**: Ennustaa edellisen vuoden arvon. Aikasarjoille tyypillinen baseline, joka hyödyntää aikasarjan jatkuvuutta.

### 3.3.2 Lineaariset mallit

**Ridge Regression**: L2-regularisoitu lineaarinen regressio. Minimoi häviöfunktion:

L = Σ(yi - ŷi)² + α Σβj²

missä α on regularisaatioparametri. Regularisaatio estää ylioppimisen pienellä datamäärällä ja vähentää multikollineaarisuuden vaikutusta.

### 3.3.3 Päätöspuumallit

**Random Forest**: Satunnaismetsä, joka keskiarvoistaa usean päätöspuun ennusteet. Hyödyntää bootstrap-aggregointia (bagging) ja piirreotantaa puiden monipuolisuuden varmistamiseksi.

**Gradient Boosting (XGBoost)**: Gradientin tehostus, jossa puut koulutetaan peräkkäin korjaamaan edellisten virheitä.

**LightGBM**: Microsoftin kehittämä gradient boosting -toteutus, joka käyttää historiogrammi-pohjaista jakoa ja kasvataa puita lehtitasolta (leaf-wise).

### 3.3.4 Aikasarjamallit

**SARIMAX**: Seasonal AutoRegressive Integrated Moving Average with eXogenous variables. Yhdistää autoregressiiviset termit, differensoinnin, liukuvan keskiarvon ja ulkoiset selittäjät.

**Facebook Prophet**: Additiivinen aikasarjamalli, joka mallintaa trendin, kausivaihtelun ja pyhäpäivävaikutukset erikseen.

### 3.3.5 Syväoppiminen

**LSTM (Long Short-Term Memory)**: Toistuva neuroverkko, joka käyttää porttimekanismeja pitkien riippuvuuksien oppimiseen aikasarjoissa.

### 3.3.6 Ensemble

**Keskiarvo-ensemble**: Yhdistää usean mallin ennusteet painottamattomalla keskiarvolla.

## 3.4 Piirteiden muodostaminen (Feature Engineering)

Alkuperäisistä indikaattoreista johdettiin lisäpiirteitä aikasarjamallinnuksen parantamiseksi:

**Liukuva keskiarvo**: Kolmen vuoden liukuva keskiarvo tasoittaa satunnaisvaihtelua ja kuvaa pitkän aikavälin trendiä.

**Differenssi ja prosentuaalinen muutos**: Differenssi kuvaa absoluuttista muutosta edelliseen vuoteen, prosentuaalinen muutos suhteellista muutosta.

**Viivepiirteet (Lag Features)**: Viivepiirteet mahdollistavat mallin oppia aikasarjan autokorrelaatioista.

**Aikapiirteet**: COVID-dummy huomioi pandemian aiheuttaman poikkeaman aikasarjassa. Post-COVID kuvaa palautumisvaihetta.

## 3.5 Validointi

### 3.5.1 TimeSeriesSplit

Aikasarjaristvalidointi (TimeSeriesSplit) varmistaa, ettei tulevaisuuden dataa vuoda koulutusaineistoon:

- Fold 1: Train [2015-2017] → Test [2018]
- Fold 2: Train [2015-2018] → Test [2019]
- Fold 3: Train [2015-2019] → Test [2020]
- Fold 4: Train [2015-2020] → Test [2021]
- Fold 5: Train [2015-2021] → Test [2022]

**Huom:** Vuotta 2023 käytettiin lopullisen mallin koulutuksessa ennen 2024–2026 ennusteita.

### 3.5.2 Suorituskykymetriikat

**Taulukko 3.4.** Käytetyt metriikat

| Metriikka | Kuvaus | Tulkinta |
|-----------|--------|----------|
| **RMSE** | Neliöllinen keskivirhe | Painottaa suuria virheitä |
| **MAE** | Absoluuttinen keskivirhe | Helpommin tulkittava |
| **R²** | Selitysaste | Kuinka paljon mallilla selittyy |

### 3.5.3 Tilastollinen vertailu: Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testataan Friedman-testillä, joka on ei-parametrinen vastine toistettujen mittausten ANOVAlle.

Nollahypoteesi: Kaikki mallit suoriutuvat yhtä hyvin.
Hylkäysraja: p < 0.05

## 3.6 Mallin tulkinta: SHAP

Mallin tulkittavuus varmistetaan SHAP-analyysillä (SHapley Additive exPlanations), joka perustuu kooperatiivisen peliteorian Shapley-arvoihin. SHAP-arvo kertoo piirteen keskimääräisen marginaalikontribuution ennusteeseen. Tämä mahdollistaa:

1. **Globaalin tulkinnan**: Mitkä piirteet ovat tärkeimpiä koko aineistossa?
2. **Lokaalin tulkinnan**: Miksi yksittäinen ennuste on tietyn suuruinen?

### 3.6.1 Yllättävien muuttujien tunnistaminen

SHAP-analyysin lisäksi tutkittiin, löytyykö datasta yllättäviä tai vastaintuitiivisia muuttujia, jotka voisivat parantaa mallin suorituskykyä. Analyysissa käytettiin kolmea piirrevalintamenetelmää:

**LASSO-regressio (L1-regularisaatio)**: LASSO pakottaa piirteiden kertoimia kohti nollaa, jolloin vähämerkitykselliset piirteet karsiutuvat automaattisesti. Suurempi kerroin indikoi vahvempaa yhteyttä kohdemuuttujaan.

**Boruta-algoritmi**: Boruta vertaa alkuperäisten piirteiden merkitsevyyttä satunnaisiin "varjo-piirteisiin" Random Forest -mallin avulla. Piirre hyväksytään vain, jos se on merkitsevästi parempi kuin parhaat varjo-piirteet.

**Mutual Information (MI)**: MI mittaa piirteen ja kohdemuuttujan välistä informaatiota, myös ei-lineaarisia riippuvuuksia.

**Osittaiskorrelaatio Lag1-kontrollilla**: Kriittinen testi tutkii, säilyvätkö korrelaatiot merkitsevinä kun edellisen vuoden arvo (Lag1) on kontrolloitu. Tämä paljastaa muuttujat, jotka tuovat aidosti uutta informaatiota.

## 3.7 Menetelmien yhteenveto

**Taulukko 3.5.** Menetelmien yhteenveto

| Menetelmä | Tarkoitus | Työkalut |
|-----------|-----------|----------|
| **Datan keruu** | Sotkanet API → DataFrame | requests, pandas |
| **Esikäsittely** | Puuttuvat arvot, muunnokset | pandas, numpy |
| **Piirteiden muodostus** | Lag, rolling, differenssi | pandas |
| **Mallintaminen** | 10 mallin koulutus | scikit-learn, statsmodels, xgboost |
| **Validointi** | TimeSeriesSplit, metriikat | scikit-learn |
| **Tilastollinen testi** | Friedman | scipy |
| **Tulkinta** | SHAP-arvot | shap |
| **Piirrevalinta** | Yllättävät muuttujat | LASSO, Boruta, MI |

\newpage

# 4. TOTEUTUS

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

Puuttuvat arvot käsiteltiin aluekohtaisesti säilyttäen aikasarjan jatkuvuus forward-fill ja backward-fill -menetelmillä. Forward-fill täyttää puuttuvat arvot edellisen vuoden arvolla, backward-fill ensimmäisten vuosien puuttuvat arvot seuraavalla saatavilla olevalla arvolla.

### 4.2.3 Datan yhdistäminen

Indikaattorit yhdistettiin region_id- ja year-avaimilla.

### 4.2.4 Välimuistitus

Toistuvien API-kutsujen välttämiseksi data välimuistitettiin Parquet-tiedostoihin.

## 4.3 Mallinnusputki

### 4.3.1 Piirteiden muodostaminen

Piirteiden muodostaminen toteutettiin yhtenäisellä funktiolla, joka loi ikärakennepiirteet, sairastavuuden normalisoinnin, aikasarjapiirteet (rolling mean, differenssi) ja viivepiirteet.

### 4.3.2 Train/Test Split

Aikasarjaristvalidointi toteutettiin scikit-learn:in TimeSeriesSplit-luokalla 5-kertaisella validoinnilla.

### 4.3.3 Mallien koulutus

Kaikille malleille toteutettiin yhtenäinen rajapinta evaluoinnin ja vertailun helpottamiseksi.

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

Ennusteet vuosille 2024–2026 generoitiin iteratiivisesti: vuoden 2024 ennuste käytti vuoden 2023 toteutuneita arvoja, ja seuraavien vuosien ennusteet päivittivät lag-piirteet edellisen vuoden ennusteilla.

### 4.4.2 Aluekohtaiset ennusteet

Ennusteet generoitiin kaikille hyvinvointialueille ja alueet luokiteltiin ennustetun trendin perusteella (kriittinen, nouseva, stabiili, laskeva).

## 4.5 Visualisoinnit

Tutkimuksessa tuotettiin:
- Mallien vertailukuvaaja (box plot)
- SHAP summary plot
- SHAP bar plot
- Alueellinen ennustetaulukko

## 4.6 Toteutuksen yhteenveto

Toteutus seurasi CRISP-DM -prosessimallia:

1. **ETL**: SotkanetClient → pandas DataFrame → Parquet-välimuisti
2. **Feature Engineering**: 8 raakaindikaattoria → 8 mallinnuspiirrettä (viive-, aikasarja- ja aikapiirteet)
3. **Mallintaminen**: 10 mallia, yhtenäinen rajapinta
4. **Validointi**: 5-fold TimeSeriesSplit
5. **Tulkinta**: SHAP-analyysi
6. **Ennusteet**: Iteratiivinen generointi 2024–2026

Tutkimuksen toistettavuuden varmistamiseksi kaikki koodi, data ja tulosteet on saatavilla projektin GitHub-repositoriossa (https://github.com/nissenemj/ML_Model_Comparison_vol2). Repositorio sisältää Jupyter-notebookin (ESH_Palvelutarve_Final.ipynb), riippuvuusmäärittelyn ja tulostetiedostot.

\newpage

# 5. TULOKSET

## 5.1 Aineiston kuvaus

### 5.1.1 Datan lähteet ja kattavuus

Tutkimusaineisto koottiin THL:n Sotkanet-tietokannasta, joka sisältää Suomen virallisia terveys- ja hyvinvointi-indikaattoreita. Aineisto rajattiin kuntatasolle metodologisen selkeyden vuoksi, jolloin hyvinvointialueet ja maakunnat jätettiin pois päällekkäisyyksien välttämiseksi.

**Taulukko 5.1.** Aineiston tunnusluvut

| Muuttuja | Arvo |
|----------|------|
| Havaintoja | 3 564 (tasapainoinen paneeli) |
| Kuntia | 396 |
| Aikajakso | 2015–2023 (9 vuotta) |
| Raakaindikaattoreita | 7 (selittävät) + 1 (kohdemuuttuja) |
| Mallinnuspiirteitä (Koe A) | 8 (feature engineering -vaiheen jälkeen) |

**Huom:** 396 kuntaa × 9 vuotta = 3 564 havaintoa. Puuttuvat arvot (erityisesti viivepiirteissä) käsitelty median-imputoinnilla.

### 5.1.2 Kohdemuuttuja

Kohdemuuttujaksi valittiin somaattisen erikoissairaanhoidon vuodeosastohoitojaksot tuhatta asukasta kohti (Sotkanet ID 1257). Tämä mittari kuvaa ESH-palveluiden kokonaiskysyntää alueittain ja on vakiintunut palvelutarpeen indikaattori suomalaisessa terveydenhuoltotutkimuksessa.

### 5.1.3 Piirteiden muodostaminen

Alkuperäisistä indikaattoreista johdettiin lisäpiirteitä:

1. **Liukuva keskiarvo** (`rolling_mean_3`): 3 vuoden liukuva keskiarvo
2. **Differenssi** (`esh_diff`): Vuosittainen muutos
3. **Viivepiirteet** (`_lag1`, `_lag2`): 1 ja 2 vuoden viivästetyt arvot
4. **Aikapiirteet**: COVID-jakso (covid_period)

**Huom:** Viivepiirteet aiheuttavat rakenteellista puuttuvuutta aikasarjan alussa (lag1 puuttuu ensimmäiseltä vuodelta, lag2 kahdelta ensimmäiseltä). Puuttuvat arvot imputoitiin mallinnusvaiheessa.

## 5.2 Mallien suorituskyky

### Kaksi erillistä koetta

Tässä luvussa raportoidaan tulokset kahdesta erillisestä koeasetelmasta:

**KOE A: Mallivertailu täysillä piirteillä (osio 5.2.2)**
- Tarkoitus: Vertailla ML-malleja samalla 8 piirteen setillä
- Paras: LSTM (R² = 0.426)

**KOE B: Sanity check / minimimalli (osio 5.2.3)**
- Tarkoitus: Testata, tarvitaanko monimutkaisia piirteitä
- Piirteet: 1 (vain lag1)
- Paras: Ridge(lag1) (R² = 0.498)

**Kokonaisjohtopäätös:** Paras ennustetarkkuus saadaan yksinkertaisimmalla Ridge(lag1)-mallilla.

### 5.2.1 Validointimenetelmä

Mallien suorituskyky arvioitiin 5-kertaisella aikasarjaristvalidoinnilla (TimeSeriesSplit), joka huomioi aikasarjojen temporaalisen riippuvuuden.

### 5.2.2 Vertailutulokset (KOE A: Täydet piirteet)

**Taulukko 5.2.** Mallien suorituskyky (5-Fold Panel Time Series CV, kuntadata, 8 piirrettä)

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

**Huomioita:**
- Panel-aikasarja CV jakaa datan vuoden mukaan (ei indeksin), jolloin testivuosi sisältää kaikki kunnat
- Suuri hajonta CV-foldien välillä johtuu COVID-19 pandemian vaikutuksesta
- LSTM ja RandomForest suoriutuivat parhaiten täysfeature-malleista, ero marginaalinen
- RMSE-arvot ovat alkuperäisyksikössä (hoitojaksot /1000 asukasta)

**⚠️ Tärkeä havainto:** Taulukon Ridge (sijoitus 3, R² = 0.405) käyttää kaikkia 8 piirrettä. Osion 5.2.3 sanity check -kokeissa osoitetaan, että **Ridge pelkällä lag1-piirteellä (R² = 0.498) voittaa kaikki taulukon mallit**. Tämä korostaa yksinkertaisimman mallin paremmuutta – lisäpiirteet tuovat kohinaa, eivät signaalia.

### 5.2.3 Sanity check -kokeet (KOE B: Minimimalli)

Mallin luotettavuuden varmistamiseksi suoritettiin neljä sanity check -koetta:

**Taulukko 5.3.** Sanity check -tulokset

| Koe | Kuvaus | R² | Tulkinta |
|-----|--------|-----|----------|
| **Ridge Lag1** | ŷ = β₀ + β₁·y(t-1) | **0.4979** | Paras kokonaistulos |
| **Ridge Full** | Kaikki 8 piirrettä | 0.4053 | Vastaa CV-keskiarvoa |
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.4493 | Baseline, EI opi mean reversion |
| **Global Shuffle** | Kohde sekoitettu globaalisti | **-0.0015** | OK: Ei datavuotoa |

**Mean reversion -tulkinta:**

| Malli | Kaava | Oppii mean reversionin? |
|-------|-------|------------------------|
| Naive-lag1 | ŷ = y_{t-1} | ❌ Ei (persistence, β=1) |
| Ridge(lag1) | ŷ = β·y_{t-1} + α | ✅ Kyllä (β<1, α>0) |

Naive-malli kopioi edellisen vuoden arvon sellaisenaan (β=1, α=0). Se EI vedä ääriarvoja kohti keskiarvoa. Ridge sen sijaan estimoi β < 1 ja positiivisen interceptin α, jolloin korkeat arvot painuvat ja matalat nousevat kohti pitkän aikavälin tasoa. Tämä on mean reversion.

**Keskeiset havainnot:**

1. **Global shuffle R² = -0.0015:** Kun kohdemuuttuja sekoitettiin globaalisti (kaikkien alueiden ja vuosien kesken), R² putosi negatiiviseksi. Tämä vahvistaa, että mallissa ei ole datavuotoa ja malli oppii oikeaa signaalia.

2. **Ridge Lag1 voittaa muut mallit:** Ridge-regressio pelkällä viivepiirteellä (R² = 0.50) voittaa sekä Naive Regional -mallin (R² = 0.45) että täyden piirrejoukon Ridge-mallin (R² = 0.41). Ridge oppii mean reversionin (β < 1), kun taas Naive ei.

3. **Lisäpiirteet eivät tuo lisäarvoa:** Ridge täydellä piirrejoukolla (R² = 0.41) ei paranna tulosta lag1-malliin (R² = 0.50) verrattuna. Tämä osoittaa, että historiallinen käyttö dominoi ja muut selittäjät tuovat lähinnä kohinaa.

**Johtopäätös:** Erikoissairaanhoidon käyttö on vahvasti autokorreloitunut ja mean-revertoiva. Yksinkertainen lag1-malli riittää – monimutkaisemmat mallit eivät tuo lisäarvoa.

## 5.3 Tilastollinen vertailu

### 5.3.1 Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testattiin Friedman-testillä, joka on ei-parametrinen vastine toistettujen mittausten ANOVAlle.

**Testisuureen arvo**: χ²(9) = 17.727

**P-arvo**: 0.0385

**Johtopäätös**: Mallien välillä **on** tilastollisesti merkitsevä ero (p < 0.05). Nollahypoteesi (mallit suoriutuvat yhtä hyvin) hylätään.

**Tulkinta:** Friedman-testi osoitti, että erot mallien CV-suorituskyvyssä eivät todennäköisesti ole pelkkää satunnaisvaihtelua. Vaikka yksittäisten foldien välillä on suurta hajontaa (erityisesti COVID-vuosi 2020), kokonaisero on tilastollisesti merkitsevä.

Post-hoc -vertailu (esim. Nemenyi-testi) paljastaisi tarkemmin, mitkä malliparit eroavat toisistaan merkitsevästi. Tässä työssä post-hoc -analyysia ei suoritettu, koska 5 foldin otoskoko (k = 5) rajoittaa parivertailun tilastollista voimaa – Nemenyi-testi vaatii tyypillisesti suuremman foldi-määrän luotettavien parikohtaisten erojen havaitsemiseen (Demšar 2006). Tutkimuksen keskeinen vertailu (Ridge Lag1 vs. täysfeature-mallit, Koe B) perustuu suoraan suorituskykyvertailuun eri koeasetelmissa.

### 5.3.2 Mallien sijoitukset CV-foldeittain

**Taulukko 5.4.** Mallien R² arvo foldeittain (cv_results_final.csv)

| Malli | Fold 1 (2018) | Fold 2 (2019) | Fold 3 (2020) | Fold 4 (2021) | Fold 5 (2022) |
|-------|---------------|---------------|---------------|---------------|---------------|
| LSTM | 0.62 | 0.57 | 0.04 | 0.19 | 0.70 |
| RandomForest | 0.56 | 0.61 | -0.26 | 0.53 | 0.65 |
| Ridge | 0.57 | 0.62 | -0.11 | 0.55 | 0.40 |
| LightGBM | 0.57 | 0.62 | -0.32 | 0.40 | 0.58 |

**Huomio:** Fold 3 (testivuosi 2020) tuotti negatiivisia tai matalia R²-arvoja useimmille malleille – COVID-19 pandemia muutti ESH-käyttöä ennustamattomalla tavalla. LSTM selvisi COVID-vuodesta parhaiten (R² = 0.04), mahdollisesti koska se oppii sekvenssirakenteita.

## 5.4 Piirteiden merkitsevyys (SHAP-analyysi)

### 5.4.1 SHAP-arvot

Ridge-mallin piirteiden merkitsevyys arvioitiin SHAP-analyysillä.

**Taulukko 5.5.** SHAP Feature Importance (kaikki 8 piirrettä)

| Sijoitus | Piirre | Mean SHAP |
|----------|--------|-----------|
| 1 | rolling_mean_3 | 9.90 |
| 2 | lag1 | 5.14 |
| 3 | year_since_2015 | 5.10 |
| 4 | diff | 2.33 |
| 5 | huoltosuhde_lag1 | 1.12 |
| 6 | kuolleisuus_lag1 | 0.74 |
| 7 | lag2 | 0.55 |
| 8 | covid_period | 0.33 |

### 5.4.2 Tulkinta

**Historiallinen ESH-käyttö dominoi**: Kolmen vuoden liukuva keskiarvo (rolling_mean_3) ja edellisen vuoden arvo (lag1) ovat tärkeimmät selittäjät. Yhdessä diff- ja lag2-piirteiden kanssa ne muodostavat ylivoimaisesti suurimman osan selitysvoimasta. Tämä on yhdenmukaista sanity check -tulosten kanssa: yksinkertainen lag1-malli toimii parhaiten.

**Aikatrendi merkittävä**: year_since_2015 on kolmanneksi tärkein piirre, mikä heijastaa ESH-käytön yleistä trendimuutosta tarkastelujakson aikana.

**Demografiset tekijät toissijaisia**: Huoltosuhde ja kuolleisuus (viivästettyinä) ovat merkitseviä, mutta niiden vaikutus on huomattavasti pienempi kuin aikasarjapiirteiden.

**Johtopäätös SHAP-analyysistä**: ESH-käyttö on vahvasti autokorreloitunut ilmiö. Terveysongelmat ovat kroonisia ja alueelliset erot pysyviä – siksi edellinen vuosi ennustaa seuraavaa parhaiten.

### 5.4.3 Yllättävät muuttujat

SHAP-analyysin täydentämiseksi tutkittiin, löytyykö datasta yllättäviä tai vastaintuitiivisia muuttujia, jotka voisivat parantaa mallin suorituskykyä tai tarjota uusia näkökulmia. Analyysissa käytettiin kolmea piirrevalintamenetelmää (LASSO, Boruta, Mutual Information) sekä osittaiskorrelaatiota Lag1-kontrollilla.

**Taulukko 5.7.** Yllättävät muuttujat ja niiden selitysvoima

| Indikaattori | Nimi | Osittais-r | LASSO | MI | Boruta |
|--------------|------|------------|-------|-----|--------|
| ind_180 | Pitkäaikaistyöttömät (koulutustasomittain) | -0.163 | 3.53 | 0.41 | ✓ |
| ind_3219 | Koulutuksen ulkopuolelle jääneet 17-24v | - | 0.41 | 0.30 | ✓ |
| ind_3055 | Psykiatrian ESH avohoitokäynnit | -0.119 | 1.90 | 0.42 | ~ |
| ind_179 | Lapsiperheet, % perheistä | -0.125 | 1.06 | 0.43 | ~ |

**Huom:** Osittais-r = osittaiskorrelaatio kun Lag1 on kontrolloitu. ✓ = Boruta-vahvistettu, ~ = tentatiivinen.

**Mallin parannus:**

| Malli | R² (CV) | Muutos |
|-------|---------|--------|
| Ridge Lag1 (baseline) | 0.498 | - |
| Ridge Lag1 + yllättävät | 0.510 | +0.012 |

**Tulkinta:** Yllättävät muuttujat parantavat mallia vain marginaalisesti (+1.2 prosenttiyksikköä). Tulos vahvistaa, että Lag1 dominoi – edellisen vuoden arvo selittää valtaosan varianssista. Kuitenkin pitkäaikaistyöttömyys ja psykiatrisen hoidon käyttö säilyvät merkitsevinä myös Lag1-kontrollilla, mikä viittaa itsenäiseen selitysvoimaan.

**Johtopäätös:** Monimutkaisemmat piirteet eivät tuo merkittävää lisähyötyä yksinkertaiseen Lag1-malliin verrattuna. Parsimonisuusperiaate pätee: yksinkertaisin malli riittää. Täysi analyysi liitteessä D.

## 5.5 Alueelliset ennusteet (2024–2026)

### 5.5.1 Ennustemenetelmä

Ridge Lag1 -mallilla tuotettiin iteratiiviset ennusteet vuosille 2024–2026 kuntatasolla. Ennusteet aggregoitiin hyvinvointialueille seuraavasti:

**Aggregointimenetelmä (kunta → HVA):**
1. Kunnat ryhmiteltiin hyvinvointialueittain
2. Väestöpainotettu keskiarvo: HVA_ennuste = Σ(kunta_ennuste × kunta_väestö) / HVA_väestö

Tämä säilyttää kuntien väliset erot painotettuna väestöosuuksien mukaan.

**⚠️ HVA-ennusteen rajoitteet:**

HVA-ennusteet perustuvat osittaiseen kunta-HVA -mappaukseen:

| Muuttuja | Arvo | Huomautus |
|----------|------|-----------|
| Kuntia datassa | 396 | Suodatettu kuntatason data |
| Kuntia mapattu HVA:lle | ~237 | Sotkanet API:n memberOf-rakenteesta |
| Coverage | ~60% | Puuttuvat kunnat vinouttavat tasoa |

**Rajoitteen vaikutus tulkintaan:**
HVA-ennusteet kuvaavat vain niitä kuntia, joille HVA-jäsenyys löytyi API:sta. Puuttuvat kunnat voivat vinouttaa aggregoitua tasoa. Ennusteet ovat **suuntaa-antavia**, eivät täsmällisiä. Kausaalista tulkintaa ("uudistus aiheuttaa nousun") EI voi tehdä ilman kontrolloidumpaa asetelmaa.

### 5.5.2 Tulokset hyvinvointialueittain

**Taulukko 5.6.** ESH vuodeosastohoitojaksot /1000 as ennusteet (2024–2026)

| Hyvinvointialue | Kuntia | Väestö | Lähtötaso | 2024 | 2025 | 2026 | Muutos |
|-----------------|--------|--------|-----------|------|------|------|--------|
| Ahvenanmaa | 9 | 18 192 | ~189 | ~177 | ~166 | ~158 | **-16%** |
| Keski-Pohjanmaa | 7 | 66 723 | ~154 | ~148 | ~143 | ~140 | -9% |
| Etelä-Savo | 7 | 115 684 | ~143 | ~139 | ~136 | ~134 | -6% |
| Lappi | 19 | 167 252 | ~133 | ~131 | ~130 | ~128 | -3% |
| Pohjanmaa | 14 | 177 602 | ~126 | ~126 | ~126 | ~125 | -1% |
| Päijät-Häme | 5 | 146 698 | ~126 | ~126 | ~125 | ~125 | -1% |
| Pohjois-Savo | 16 | 220 354 | ~125 | ~125 | ~124 | ~124 | ~0% |
| Pohjois-Karjala | 9 | 72 593 | ~125 | ~124 | ~124 | ~124 | ~0% |
| Satakunta | 11 | 173 382 | ~124 | ~124 | ~124 | ~124 | ~0% |
| Etelä-Karjala | 8 | 100 243 | ~123 | ~124 | ~124 | ~124 | ~0% |
| Etelä-Pohjanmaa | 12 | 149 687 | ~121 | ~122 | ~122 | ~123 | +1% |
| Pirkanmaa | 19 | 486 959 | ~119 | ~120 | ~121 | ~121 | +2% |
| Kanta-Häme | 4 | 44 226 | ~119 | ~120 | ~121 | ~121 | +2% |
| Kainuu | 6 | 31 588 | ~117 | ~118 | ~119 | ~120 | +3% |
| Keski-Suomi | 18 | 97 715 | ~109 | ~112 | ~115 | ~116 | +7% |
| Pohjois-Pohjanmaa | 24 | 379 651 | ~100 | ~105 | ~108 | ~111 | +12% |
| Kymenlaakso | 5 | 139 124 | ~97 | ~102 | ~107 | ~110 | +13% |
| Varsinais-Suomi | 25 | 450 486 | ~96 | ~102 | ~106 | ~110 | +14% |
| Länsi-Uusimaa | 7 | 167 828 | ~90 | ~97 | ~102 | ~106 | +18% |
| Vantaa-Kerava | 2 | 285 654 | ~82 | ~90 | ~97 | ~102 | **+25%** |
| Keski-Uusimaa | 4 | 112 053 | ~78 | ~87 | ~94 | ~100 | **+29%** |
| Itä-Uusimaa | 6 | 94 287 | ~76 | ~86 | ~93 | ~99 | **+30%** |

**Huom:** Arvot pyöristetty kokonaislukuihin (~), koska mallin epävarmuus (R² = 0.50) ei oikeuta desimaalitarkkuutta. Tarkat arvot saatavilla projektin CSV-tiedostoissa.

**Huom:** Helsinki puuttuu datasta, koska kuntatason mappaus HVA-rakenteeseen ei sisällä Helsinkiä erillisenä hyvinvointialueena.

**Huom:** HVA-ennusteet on aggregoitu kuntaennusteista väestöpainotetulla keskiarvolla. Kohdemuuttuja: Sotkanet ID 1257.

### 5.5.3 Trendianalyysi

**Huom:** Koska HVA-ennusteet perustuvat osittaiseen kunta-mappaukseen (237/395 kuntaa, 60%), trendit kuvaavat ensisijaisesti dataan sisältyvien kuntien kehitystä. Puuttuvat kunnat voivat vinouttaa kokonaiskuvaa.

**Voimakkaasti nousevat alueet (muutos >15%):**
- Itä-Uusimaa (+30%)
- Keski-Uusimaa (+29%)
- Vantaa-Kerava (+25%)
- Länsi-Uusimaa (+18%)

**Kohtalaisesti nousevat alueet (muutos 7–15%):**
- Varsinais-Suomi (+14%)
- Kymenlaakso (+13%)
- Pohjois-Pohjanmaa (+12%)

**Lievästi nousevat alueet (muutos 1–7%):**
- Keski-Suomi (+7%)
- Kainuu (+3%)
- Kanta-Häme (+2%)
- Pirkanmaa (+2%)
- Etelä-Pohjanmaa (+1%)

**Stabiilit alueet (muutos ±1%):**
- Etelä-Karjala, Satakunta, Pohjois-Karjala, Pohjois-Savo, Päijät-Häme, Pohjanmaa

**Laskevat alueet (muutos <-1%):**
- Lappi (-3%)
- Etelä-Savo (-6%)
- Keski-Pohjanmaa (-9%)
- Ahvenanmaa (-16%)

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
3. **Validointi onnistui**: Global shuffle R² = -0.0015 – ei datavuotoa
4. **Mean reversion**: ESH-käyttö palautuu kohti keskiarvoa, Ridge oppii tämän rakenteen
5. **Alueellinen vaihtelu**: HVA-ennusteet vaihtelevat -16.5% ... +29.9%
6. **COVID-vaikutus**: Suuri hajonta CV-foldien välillä johtuu pandemiasta

\newpage

# 6. YHTEENVETO JA POHDINTA

## 6.1 Päälöydökset

Tässä opinnäytetyössä kehitettiin ja vertailtiin kymmentä koneoppimismallia erikoissairaanhoidon palvelukäytön ennustamiseen käyttäen THL:n Sotkanet-tietokannan julkista kuntadataa (396 kuntaa, 2015–2023). Tutkimuksen keskeiset löydökset tiivistyvät kolmeen havaintoon, jotka yhdessä muodostavat koherentin kuvan ESH-palvelutarpeen ennustettavuudesta.

**Ensimmäinen päälöydös**: Yksinkertaisin malli suoriutui parhaiten. Ridge-regressio pelkällä viivepiirteellä (Lag1) saavutti selitysasteen R² = 0.498, voittaen kaikki monimutkaisemmat mallit mukaan lukien LSTM:n (R² = 0.426), Random Forestin (R² = 0.416) ja täyden piirrejoukon Ridge-mallin (R² = 0.405). Ero on tilastollisesti merkitsevä (Friedman χ² = 17.73, p = 0.038).

**Toinen päälöydös**: ESH-palvelukäytön dynamiikka on pohjimmiltaan yksinkertaista. Mallin oppimat kertoimet (β₀ = 24.26, β₁ = 0.80) paljastavat, että ESH-käyttö noudattaa mean reversion -rakennetta: korkeat arvot laskevat ja matalat nousevat kohti tasapainotasoa (β₁ < 1). Tämä tarkoittaa, että noin 80 % edellisen vuoden tasosta siirtyy seuraavalle vuodelle ja loput 20 % vetää kohti populaation keskiarvoa.

**Kolmas päälöydös**: Lisäpiirteet tuovat kohinaa, eivät signaalia. Täyden piirrejoukon mallit (8 piirrettä) suoriutuivat systemaattisesti heikommin kuin pelkkä lag1-malli. Tämä viittaa siihen, että vuositasoisella aggregoidulla datalla demografiset ja sosioekonomisen muuttujat eivät sisällä sellaista inkrementaalista informaatiota, joka ylittäisi niiden tuoman tilastollisen kohinan.

## 6.2 Tulosten tulkinta

### 6.2.1 Parsimonisuuden paradoksi ja bias-variance -tradeoff

Tutkimuksen keskeinen havainto – yksinkertaisin malli voittaa – ei ole triviaali, vaikka se jälkikäteen vaikuttaa ilmeiseltä. Koneoppimisen kirjallisuudessa tulos liittyy bias-variance -tradeoffiin (Hastie, Tibshirani & Friedman 2009): monimutkaisemmat mallit vähentävät biaista mutta lisäävät varianssia. Kun kohdemuuttujan signaali on yksinkertainen (lähes lineaarinen riippuvuus edellisestä vuodesta), lisäparametrit mallintavat kohinaa, eivät rakennetta.

Tässä kontekstissa on merkittävää, että bias-variance -kompromissi kallistuu voimakkaasti varianssin puolelle. Ridge Lag1 -mallin bias on pieni, koska ESH-käytön autokorrelaatiorakenne on vahva (ρ ≈ 0.80). Samalla sen varianssi on minimaalinen yhden parametrin ansiosta. Monimutkaisemmat mallit (esim. Random Forest 100 puulla tai LSTM 50 neuronilla) tuovat tilastollista vapautta, jolle datassa ei ole riittävästi signaalia.

Tulos on yhdenmukainen Makridakisin ym. (2018) M4-ennustekilpailun havaintojen kanssa: yksinkertaiset tilastolliset mallit voittivat usein monimutkaiset ML-mallit aikasarjaennustamisessa, erityisesti lyhyillä aikasarjoilla ja aggregoidulla datalla.

### 6.2.2 Mean reversion terveystaloustieteen näkökulmasta

Ridge-mallin kertoimet (β₁ = 0.80, β₀ = 24.26) ansaitsevat syvempää tulkintaa. Kerroin β₁ = 0.80 tarkoittaa, että ESH-käytön autoregressiivinen prosessi on stationaarinen mutta hitaasti keskiarvoon palaava. Tämä heijastaa kolmea samanaikaista mekanismia:

1. **Terveysongelmien kroonisuus**: Kroonisten sairauksien (sydän- ja verisuonitaudit, diabetes, tuki- ja liikuntaelinongelmat) vallitsevuus muuttuu hitaasti, mikä tekee edellisen vuoden käytöstä vahvan ennustajan.

2. **Institutionaalinen jähkeys**: Terveydenhuollon kapasiteetti (henkilöstö, tilat, laitteet) muuttuu hitaasti. Alueen ESH-käyttö heijastaa paitsi väestön terveystarpeita, myös palvelujärjestelmän tarjontakapasiteettia – Roemerin lain mukaisesti tarjonta voi indusoida kysyntää (Roemer 1961).

3. **Regressio kohti keskiarvoa**: On syytä erottaa kaksi mekanismia. *Mean reversion* viittaa stationaarisen AR(1)-prosessin ominaisuuteen, jossa ääriarvot palautuvat pitkän aikavälin tasapainotasoon — tämä on ESH-käytön todellinen dynamiikka, jonka Ridge-mallin β₁ = 0.80 kvantifioi. *Regression to the mean* (Galton 1886) on sen sijaan tilastollinen artefakti, jossa mittausvirhe ja satunnaisvaihtelu tuottavat näennäistä palautumista. Osa korkean ESH-käytön vuosista heijastaa satunnaisia epidemiavuosia tai raportointieroja (Galtonin mekanismi), mutta Ridge-mallin systemaattinen β₁ < 1 viittaa siihen, että prosessitason mean reversion on hallitseva selitys.

Nämä mekanismit ovat teoreettisesti yhdenmukaisia Bradshaw'n (1972) tarvehierarkian kanssa: normatiivinen tarve (väestön terveydentila) muuttuu hitaasti, ilmaistu tarve (palvelujen käyttö) seuraa normatiivista tarvetta viiveellä, ja koettu tarve vaihtelee yksilötasolla mutta aggregoituu vakaaksi aluetason keskiarvoksi.

### 6.2.3 SHAP-analyysin epistemologinen merkitys

SHAP-analyysi paljasti, että kolmen vuoden liukuva keskiarvo (rolling_mean_3, SHAP = 9.90) oli merkittävämpi piirre kuin yksittäinen viive (lag1, SHAP = 5.14). Tämä vaikuttaa paradoksaaliselta, koska Koe B osoitti lag1-mallin paremmuuden. Selitys on kuitenkin johdonmukainen: täyden piirrejoukon mallissa rolling_mean_3 kaappaa lag1:n signaalin ja tasoittaa sen lisäksi satunnaisvaihtelua, mutta Koe A:n malli kärsii kokonaisuudessaan muiden piirteiden tuomasta kohinasta.

Aikatrendi (year_since_2015, SHAP = 5.10) nousi kolmanneksi tärkeimmäksi piirteeksi. Tämä heijastaa tarkastelujakson aikana tapahtunutta ESH-käytön yleistä muutosta, johon vaikuttavat väestön ikääntyminen, hoitokäytäntöjen muutokset ja palvelurakenneuudistukset. Aikatrendin vahva SHAP-arvo kertoo, että malli oppii sekventiaalisesta rakenteesta – mikä selittää, miksi LSTM (joka on suunniteltu juuri sekvenssien oppimiseen) suoriutui parhaiten täysfeature-malleista.

Huoltosuhteen ja kuolleisuuden viivepiirteet (SHAP 1.12 ja 0.74) ovat merkitseviä mutta toissijaisia. Tämä on terveystaloustieteellisesti odotettu tulos: demografiset tekijät ovat ESH-tarpeen taustamuuttujia, mutta niiden vaikutus realisoituu hitaasti ja on jo sisäänrakennettu historialliseen käyttötasoon.

### 6.2.4 Yllättävien muuttujien kontribuutio

Liite D:n analyysi osoitti, että neljä yllättävää muuttujaa (pitkäaikaistyöttömyys, koulutuksen ulkopuolelle jääneet, psykiatriset avohoitokäynnit, lapsiperheiden osuus) paransivat mallin selitysastetta R² = 0.498 → 0.510 (+2.4 %). Vaikka parannus on tilastollisesti havaittavissa, se on käytännössä marginaalinen.

Tulkinnallisesti kiinnostavinta on pitkäaikaistyöttömyyden negatiivinen osittaiskorrelaatio ESH-käytön kanssa (r = -0.16, p < 0.001 Lag1-kontrollilla). Tämä viittaa palvelujen alikäyttöön: pitkäaikaistyöttömillä alueilla väestö hakeutuu harvemmin erikoissairaanhoitoon, vaikka tarve ei ole alentunut. Havainto on linjassa Andersen-Newmanin (1973) terveyskäyttäytymismallin kanssa, jossa mahdollistavat tekijät (kuten työsuhteen kautta tuleva terveydenhuollon saatavuus) vaikuttavat palvelujen käyttöön riippumatta tarpeesta.

Psykiatristen avohoitokäyntien negatiivinen yhteys somaattiseen ESH-käyttöön (r = -0.12) tukee integroidun hoidon hypoteesia: toimivat mielenterveyspalvelut voivat vähentää somaattisten kriisien syntymistä. Tämä on merkittävä havainto palvelujärjestelmän suunnittelun kannalta.

### 6.2.5 Shuffle-placebo ja validoinnin metodologia

Global shuffle -placebon tulos (R² = -0.0015) ansaitsee huomion paitsi validoinnin, myös metodologisen opetuksen näkökulmasta. Alkuperäinen aluekohtainen shuffle (R² = 0.32) paljasti, miten suuri osa mallin selitysvoimasta perustui pelkkään alueellisten tasoerojen oppimiseen – ilman todellista temporaalista ennustamista. Tämä korostaa shuffle-placebon suunnittelun kriittisyyttä: sekoituksen tulee rikkoa juuri se rakenne, jonka mallin väitetään oppineen.

### 6.2.6 COVID-19: rakenteellinen murros ja mallin rajat

Vuosi 2020 (fold 3) tuotti negatiivisia R²-arvoja lähes kaikille malleille. Tämä ei ole mallin epäonnistuminen vaan datageneraatioprosessin muutos – pandemia muutti ESH-käytön rakenteellisesti tavalla, jota mikään historialliseen dataan perustuva malli ei voi ennakoida.

Terveystaloustieteellisesti COVID-vuosi kuvaa tilannetta, jossa palvelukäytön determinantit muuttuivat fundamentaalisesti: kiireettömiä toimenpiteitä siirrettiin, päivystystarpeet muuttuivat, ja väestön hoitoonhakeutumiskäyttäytyminen muuttui. Mielenkiintoista on, että LSTM selvisi COVID-vuodesta parhaiten (R² = 0.04 vs. muut < 0), mahdollisesti koska sekventiaalinen arkkitehtuuri oppi tunnistamaan poikkeavan trendimuutoksen.

Pandemian jälkeinen hoitovelka – lykkääntyneiden hoitojen kertymä – on mekanismi, joka voi vaikuttaa vuosien 2024–2026 ennusteiden luotettavuuteen. Ridge-mallin mean reversion -oletus ei huomioi tätä kertaluonteista sokkia.

### 6.2.7 Kliininen tulkinta

Tulosten kliininen merkitys konkretisoituu kolmella tasolla: potilasvirtaukset, palvelukapasiteetti ja väestön terveydentilan seuranta.

**Potilasvirtaukset ja hoitojaksodynamiikka.** Ridge-mallin oppimat kertoimet (β₁ = 0.80, β₀ = 24.26) kuvaavat kliinisesti ESH-käytön inerttiyttä: kun alueella toteutuu esimerkiksi 150 hoitojaksoa/1000 as vuonna *t*, malli ennustaa 144 hoitojaksoa vuodelle *t+1* (0.80 × 150 + 24.26). Tämä 4 %:n vuosilasku korkean käytön alueella heijastaa kliinistä todellisuutta — äkillisten kirurgisten interventioiden (esim. lonkkamurtumat, appendisiitit) esiintyvyys vaihtelee vuosittain, kun taas kroonisten sairauksien (sydämen vajaatoiminta, COPD, diabetes) aiheuttama ESH-kuormitus muuttuu hitaasti. Mallin tasapainotaso (~121 hoitojaksoa/1000 as) vastaa karkeasti Suomen kuntien mediaania ja kuvaa kliinisesti sitä palvelukäytön tasoa, johon väestön ikärakenne, sairastavuusprofiili ja palvelujärjestelmän kapasiteetti yhdessä konvergoivat.

**Alueelliset erot kliinisinä signaaleina.** Ennusteiden alueellinen hajonta (-16 % ... +30 %) ei ole pelkkä tilastollinen kuriositeetti — se heijastaa kliinisesti merkittäviä eroja palveluketjujen toiminnassa. Uudenmaan kehyskuntien (Itä-Uusimaa, Keski-Uusimaa, Vantaa-Kerava) voimakas nousuennuste viittaa siihen, että näillä alueilla ESH-käyttö on ollut väestörakenteeseen nähden poikkeuksellisen matalaa. Kliinisesti tämä voi selittyä useilla mekanismeilla: (1) toimiva perusterveydenhuolto on pitänyt hoitoketjun alkupäässä potilaita, jotka muualla ohjautuisivat suoraan erikoissairaanhoitoon, (2) väestö on nuorempaa ja terveempää kuin valtakunnallinen keskiarvo, tai (3) palvelujen saatavuudessa on ollut pullonkauloja, jotka ovat rajoittaneet hoitoonpääsyä. Näiden mekanismien erottaminen edellyttää kliinistä lisätutkimusta — ennustemalli tunnistaa poikkeaman, ei sen syytä.

Vastaavasti Ahvenanmaan voimakas laskuennuste (-16 %) herättää kliinisesti kiinnostavan kysymyksen: onko korkea lähtötaso (~189/1000 as) seurausta aidosti korkeammasta sairastavuudesta, matalasta lähettämiskynnyksestä vai sairaanhoitopiirin pienestä koosta, jossa yksittäisten potilaiden vaikutus tunnuslukuun korostuu? Pienessä populaatiossa (18 192 asukasta) muutama kymmenen hoitojaksoa muuttaa indikaattoria merkittävästi, mikä korostaa mallin kliinisen tulkinnan varovaisuutta pienillä alueilla.

**Yllättävien muuttujien kliininen relevanssi.** Liite D:n löydökset tarjoavat kliinisesti kiinnostavia hypoteeseja. Pitkäaikaistyöttömyyden negatiivinen yhteys ESH-käyttöön (r = -0.16) viittaa palvelujen alikäyttöön — kliinisesti tämä voi ilmetä myöhäisempinä diagnooseina, pidempinä hoitojaksoina ja korkeampana komplikaatiotasona, kun hoitoon hakeudutaan vasta sairauden edetessä. Psykiatristen avohoitokäyntien negatiivinen yhteys somaattiseen ESH-käyttöön (r = -0.12) tukee kliinistä kokemusta siitä, että mielenterveyden häiriöt ja somaattiset sairaudet ovat komorbiditeetiltaan vahvasti kytköksissä: hoitamaton masennus heikentää hoitomotivaatiota ja lääkehoitoon sitoutumista, lisäten somaattisia kriisejä ja päivystysjaksohoitoja.

**R² = 0.50 kliinisessä kontekstissa.** Mallin selitysaste ansaitsee kliinisen kontekstoinnin. R² = 0.50 tarkoittaa, että malli selittää puolet kuntien välisestä ESH-käytön vaihtelusta. Selittämätön 50 % sisältää kliinisesti merkittäviä tekijöitä, joita vuositason aggregoitu data ei tavoita: epidemiat, yksittäisten erikoisalojen pullonkaulat, lähettämiskäytäntöjen muutokset, hoitohenkilöstön vaihtuvuus ja palvelurakenneuudistukset. Kliinisen päätöksenteon kannalta malli on hyödyllisimmillään trendin suunnan ja suuruusluokan ilmaisimena — ei yksittäisten hoitojaksojen tarkassa ennustamisessa. Tämä vastaa kliinisen epidemiologian yleistä periaatetta: populaatiotason mallit ohjaavat kapasiteettisuunnittelua, yksilötason mallit kliinistä päätöksentekoa.

## 6.3 Vertailu aiempaan tutkimukseen

### 6.3.1 Kansainvälinen konteksti

Tutkimuksen tulos asettuu laajempaan koneoppimisen ja terveysennustamisen kirjallisuuteen. Rajkomar ym. (2018) saavuttivat korkean tarkkuuden (AUC > 0.90) sairaalatason ennusteissa käyttäen rikasta yksilötason EHR-dataa. Tämän tutkimuksen vaatimattomampi selitysaste (R² = 0.50) heijastaa kahta fundamentaalista eroa: (1) aggregoitu vuositason data sisältää huomattavasti vähemmän informaatiota kuin yksilötason päivittäisdata, ja (2) alueellinen varianssi sisältää palvelujärjestelmän heterogeniteettiä, jota demografiset muuttujat eivät täysin selitä.

Obermeyer & Emanuel (2016) varoittivat terveysdatan koneoppimisen sudenkuopista – erityisesti ylioptimistisista tuloksista ja puutteellisesta validoinnista. Tämä tutkimus vastaa näihin huoliin eksplisiittisesti: sanity check -kokeet, shuffle-placebo ja kahden kokeen (A ja B) erillinen raportointi muodostavat validointikehyksen, joka on poikkeuksellisen kattava AMK-opinnäytetyölle.

### 6.3.2 Suomalaiset tutkimukset

Korhonen ym. (2022) saavuttivat R² = 0.89 perusterveydenhuollon ARIMA-ennusteissa. Merkittävä ero tähän tutkimukseen on validointimenetelmässä: ARIMA-mallit tyypillisesti validoidaan aikasarjan loppupäästä (last-block), kun taas tämä tutkimus käyttää tiukempaa expanding window -validointia koko ajanjakson yli. Tiukempi validointi tuottaa tyypillisesti matalampia mutta realistisempia suorituskykyarvioita.

Virtanen (2023) havaitsi sairastavuusindeksin olevan keskeisin selittäjä HVA-palvelutarpeelle. Tämä tutkimus tarkentaa kuvaa: historiallinen käyttö (lag1) on poikkileikkauskorrelaatiota vahvempi ennustaja, koska se sisältää sairastavuuden lisäksi palvelujärjestelmän kapasiteettivaikutuksen ja väestön hoitoonhakeutumiskäyttäytymisen.

### 6.3.3 Metodologinen kontribuutio

Tämä tutkimus täydentää aiempaa kirjallisuutta viidellä tavalla:

1. **Panel-aikasarjaristvalidointi**: Ensimmäinen suomalainen tutkimus, joka käyttää vuositason expanding window -validointia ESH-ennustamisessa, tuottaen realistisempia suorituskykyarvioita kuin perinteinen train-test -jako
2. **Sanity check -kehys**: Systemaattinen validointiprotokolla (global shuffle-placebo, lag1-only -vertailu, Friedman-testi) paljasti yksinkertaisimman mallin paremmuuden – tulos, joka olisi jäänyt huomaamatta pelkällä mallivertailulla
3. **Kuntatasolle rajattu aineisto**: Välttää aluetason päällekkäisyydet (kunta ⊂ HVA ⊂ maakunta), joita esiintyisi jos eri aggregaatiotasot sekoitetaan
4. **Tulkinnallinen syvyys**: Ridge-mallin kertoimien (β₀, β₁) eksplisiittinen tulkinta mean reversion -mekanismina, ei pelkkä suorituskykyraportointi
5. **Rehellinen raportointi**: Kokeet A ja B erotettu selkeästi; rajoitukset (HVA-kattavuus 60%, COVID-vaikutus, ekologinen päättely) dokumentoitu läpinäkyvästi

## 6.4 Tutkimuksen rajoitukset

### 6.4.1 Aggregaatiotaso ja ekologinen päättelyvirhe

Tutkimus käyttää kuntatason aggregoitua dataa, mikä altistaa ecological fallacy -ongelmalle (Robinson 1950): aluetason korrelaatiot eivät välttämättä päde yksilötasolla. Esimerkiksi kunnan korkea huoltosuhde korreloi korkeamman ESH-käytön kanssa, mutta tämä ei tarkoita, että yksittäisen vanhuksen palvelutarve olisi ennustettavissa kunnan huoltosuhteesta.

Aggregaatio-ongelma ilmenee myös toiseen suuntaan: kuntakeskiarvot piilottavat alueen sisäisen vaihtelun. Suurissa kunnissa (esim. Tampere, Turku) sosioekonominen ja terveydellinen vaihtelu on huomattavaa, mutta malli näkee vain yhden luvun per kunta per vuosi.

### 6.4.2 Tarjontaindusoitu kysyntä ja endogeenisuus

Mallin kriittinen rajoitus on, ettei se erota tarvetta käytöstä. Roemerin lain (1961) mukaan sairaalakapasiteetin lisäys voi itsessään kasvattaa käyttöä. Malli ennustaa de facto palvelukäyttöä – ei palvelutarvetta. Tämä ero on terveyspoliittisesti merkittävä: alue, jossa ESH-käyttö on korkea, voi heijastaa joko korkeaa tarvetta, hyvää saatavuutta tai ylitarjontaa.

Endogeenisuusongelma ulottuu syvemmälle: lag1-piirre sisältää sekä tarve- että tarjontasignaalin. Ridge-mallin oppiessa β₁ = 0.80, se oppii koko järjestelmän dynamiikan – ei vain väestön terveydentilan kehitystä. Tämä on samalla mallin vahvuus (pragmaattinen ennustaminen) ja heikkous (kausaalisen tulkinnan mahdottomuus).

### 6.4.3 COVID-19 ja rakenteellinen murros

Pandemia-vuodet (2020–2021) muodostavat rakenteellisen murroksen aikasarjassa. Vaikka covid_period-dummy huomioi poikkeaman, se olettaa additiivisen vaikutuksen – todellisuudessa pandemian vaikutus oli erilainen eri alueilla ja eri palveluissa. Pandemian jälkeinen hoitovelka voi vääristää 2024–2026 ennusteita, koska Ridge-mallin mean reversion -oletus ei huomioi kertaluonteista sokkia patoutuneesta kysynnästä.

### 6.4.4 Hyvinvointialueuudistus 2023

Sote-uudistus (1.1.2023) muutti palvelurakennetta, raportointitapoja ja organisaatioita tavalla, joka voi heikentää historiallisen datan ennustearvoa. Vuoden 2023 data on aineiston viimeinen vuosi ja toimii samalla ennusteiden pohjana – mutta juuri tämä vuosi voi olla vähiten vertailukelpoinen aiempiin. Mallin perusoletusta (prosessi on stationaarinen) voidaan kritisoida tässä kontekstissa.

### 6.4.5 Aikasarjan lyhyys ja tilastollinen voima

Yhdeksän vuoden aikasarja (2015–2023) on lyhyt aikasarjamalleille. Erityisesti SARIMAX ja Prophet vaativat tyypillisesti pidemmän jakson kausirakenteen oppimiseen – niiden heikko suoriutuminen voi heijastaa datan rajoitetta, ei menetelmän soveltuvuutta. LSTM:n suhteellinen menestys täysfeature-vertailussa voi johtua sen kyvystä oppia lyhyistäkin sekvensseistä, mutta 5-foldin pieni otoskoko (n = 5) rajoittaa tilastollisen vertailun voimaa.

### 6.4.6 HVA-ennusteiden kattavuus

HVA-aggregointi perustuu 237/395 kunnan mappaukseen (60 % kattavuus), mikä vinouttaa alueellisia ennusteita. Puuttuvat kunnat eivät jakaudu satunnaisesti – ne ovat todennäköisimmin pieniä kuntia, joiden vaikutus väestöpainotettuun keskiarvoon on rajallinen mutta systemaattinen.

### 6.4.7 Eettiset näkökohdat ennusteiden käytössä

Ennustemallien käyttö resurssien kohdentamisessa herättää eettisiä kysymyksiä, joita on syytä tarkastella. Malli, joka ennustaa matalan käytön alueiden ESH-käytön nousua (esim. Itä-Uusimaa +30 %), voi ohjata resurssien lisäystä sinne. Jos matala lähtötaso heijastaa palvelujen alikäyttöä (Andersen & Newman 1973), resurssien lisäys on eettisesti perusteltua. Jos se sen sijaan heijastaa väestön parempaa terveydentilaa, resurssien siirto voi olla tehotonta.

Vastaavasti korkean käytön alueiden laskuennuste (esim. Ahvenanmaa -16 %) voi johtaa resurssien leikkauksiin, vaikka todellinen palvelutarve ei ole alentunut — lasku voi johtua mean reversion -mekanismista, ei terveyden parantumisesta. Ennustemallia tulisi käyttää päätöksenteon tukena yhdessä kliinisen ja alueellisen asiantuntemuksen kanssa, ei ainoana resurssien kohdentamisen perusteena.

## 6.5 Jatkotutkimusehdotukset

### 6.5.1 Temporaalisen resoluution kasvattaminen

Vuositason data rajoittaa mallin kykyä havaita lyhyen aikavälin dynamiikkaa. Kuukausi- tai neljännesvuositason data mahdollistaisi kausirakenteen oppimisen, reagoinnin nopeisiin muutoksiin ja lyhyemmän ennustehorisontin – mikä on käytännöllisempi operatiivisen suunnittelun näkökulmasta.

### 6.5.2 Kausaalinen päättely

Nykyinen malli on puhtaasti ennustava. Kausaalisen päättelyn menetelmät (difference-in-differences, regression discontinuity, synthetic control) mahdollistaisivat HVA-uudistuksen vaikutuksen arvioinnin: vertailemalla toteutunutta 2024–2026 dataa ennusteisiin voidaan arvioida, muuttiko uudistus palvelukäytön dynamiikkaa.

### 6.5.3 Hierarkkinen mallintaminen

Mixed-effects -mallit voisivat mallintaa kunta- ja HVA-tason vaihtelua samanaikaisesti, jolloin kuntatason heterogeniteetti ja HVA-tason klusterointi huomioitaisiin eksplisiittisesti. Tämä korjaisi nykyisen mallin oletuksen kuntien itsenäisyydestä.

### 6.5.4 Palveluketjun integroitu mallintaminen

ESH on vain yksi osa palveluketjua. PTH:n ja ESH:n yhteismallintaminen voisi paljastaa substituutiomekanismeja: toimiva perusterveydenhuolto voi vähentää ESH-tarvetta, ja päinvastoin. Liite D:n havainto psykiatristen avohoitokäyntien negatiivisesta yhteydestä somaattiseen ESH-käyttöön viittaa tällaisten mekanismien olemassaoloon.

### 6.5.5 Ennustemallin operationalisointi

Käytännön hyödyntäminen edellyttää mallin tuotantokäyttöä: automaattinen datan päivitys Sotkanet-API:sta, dashboard-työkalu päättäjille, ennusteiden epävarmuusvälien raportointi ja vuosittainen mallin uudelleenkalibrointi uuden datan myötä.

## 6.6 Käytännön merkitys

### 6.6.1 Resurssiennakointi hyvinvointialueilla

Mallin 1–3 vuoden ennustehorisontti vastaa hyvinvointialueiden suunnittelusykliä: henkilöstörekrytointi kestää 6–12 kuukautta, laite- ja tilainvestoinnit 1–3 vuotta, ja valtion rahoituspäätökset perustuvat edellisten vuosien palvelutarpeeseen. Ridge Lag1 -mallin yksinkertaisuus on käytännön etu: malli on tulkittava (β₀ ja β₁ selittävät koko mallin), uudelleenkoulutettava ilman erikoisosaamista ja validoitava vertaamalla ennusteita toteutuneisiin arvoihin.

### 6.6.2 Alueellisten erojen ennakointi

Ennusteet paljastavat merkittävän polarisaation: Uudenmaan kehyskuntien (Itä-Uusimaa +29.9 %, Keski-Uusimaa +28.5 %, Vantaa-Kerava +24.8 %) ESH-käyttö nousee voimakkaasti, kun taas Ahvenanmaan (-16.5 %) ja Keski-Pohjanmaan (-9.3 %) laskee. Mean reversion -mekanismi selittää suuren osan tästä: matalan lähtötason alueet (Uudenmaan kehyskunnat) nousevat kohti kansallista keskiarvoa, korkean tason alueet laskevat.

Poliittisesti tämä tarkoittaa, ettei kasvuennuste automaattisesti tarkoita huononevaa tilannetta – se voi heijastaa palvelujen parantumista (aiemmin alikäyttöä, nyt parempaa saatavuutta). Vastaavasti lasku ei välttämättä ole positiivista, jos se johtuu palvelutarjonnan heikkenemisestä. Kausaalista tulkintaa ei voi tehdä pelkän ennustemallin perusteella.

### 6.6.3 Teknologian demokratisointi

Tutkimuksen ehkä tärkein käytännön viesti on, ettei luotettava ennustaminen vaadi raskaita tekoälyjärjestelmiä. Ridge-regressio on toteutettavissa taulukkolaskentaohjelmalla, se on täysin läpinäkyvä ja auditointikelpoinen, eikä se vaadi koneoppimisen erikoisosaamista. Julkisella sektorilla, jossa läpinäkyvyys ja selitettävyys ovat kriittisiä arvoja, tämä on merkittävä etu "mustan laatikon" -malleihin verrattuna.

## 6.7 Tutkimuskysymysten vastaukset

**1. Mitkä koneoppimismallit soveltuvat parhaiten ESH-palvelutarpeen ennustamiseen?**

Yksinkertainen Ridge-regressio pelkällä viivepiirteellä (lag1) soveltuu parhaiten (R² = 0.498). Tulos on vahvistettu Friedman-testillä (p = 0.038), global shuffle -placebolla (R² = -0.0015) ja systemaattisella lag1-vs-täysfeature -vertailulla. Monimutkaisemmat mallit (LSTM, XGBoost, Random Forest) eivät tuoneet lisähyötyä vuositasoisella aggregoidulla datalla – päinvastoin, ne kärsivät ylimääräisten piirteiden tuomasta kohinasta. Tulos ei kuitenkaan sulje pois monimutkaisempien mallien hyödyllisyyttä toisenlaisella datalla (kuukausitaso, yksilötaso, pidempi aikasarja).

**2. Mitkä tekijät selittävät alueellisia eroja?**

Historiallinen käyttötaso on ylivoimaisesti vahvin selittäjä (SHAP: rolling_mean_3 = 9.90, lag1 = 5.14). Tämä heijastaa terveysongelmien kroonisuutta, institutionaalista jähmeyttä ja regressiota kohti keskiarvoa. Toissijaisesti vaikuttavat aikatrendi (year_since_2015 = 5.10), huoltosuhde (1.12) ja kuolleisuus (0.74). Liite D:n yllättävistä muuttujista pitkäaikaistyöttömyys ja psykiatrinen avohoito tarjoavat politiikkarelevantteja näkökulmia, vaikka niiden inkrementaalinen ennustearvo on marginaalinen (+2.4 %).

**3. Miten palvelutarvetta voidaan ennustaa 1–3 vuoden aikajänteellä?**

Ridge Lag1 -malli (ŷ = 24.26 + 0.80 · y_{t-1}) tuottaa aluekohtaisia ennusteita, jotka aggregoidaan hyvinvointialuetasolle väestöpainotetulla keskiarvolla. Mallin ennustehorisontti (1–3 vuotta) vastaa HVA-suunnittelusykliä. Ennusteet ovat suuntaa-antavia (HVA-kattavuus 60 %), ja niihin tulee suhtautua varauksella erityisesti COVID-jälkeisen hoitovelan ja HVA-uudistuksen rakenteellisten vaikutusten vuoksi.

## 6.8 Loppupäätelmä

Tutkimus osoittaa, että erikoissairaanhoidon palvelukäyttöä voidaan ennustaa kohtuullisella tarkkuudella julkisesti saatavilla olevalla datalla. Keskeisin havainto on yksinkertaisimman mallin (Ridge Lag1, R² = 0.50) paremmuus suhteessa kaikkiin monimutkaisempiin vaihtoehtoihin – tulos, joka on tilastollisesti merkitsevä (Friedman p = 0.038) ja teoreettisesti perusteltu bias-variance -tradeoffin ja ESH-käytön autoregressiivisen rakenteen kautta.

Tuloksen laajempi merkitys ulottuu yksittäisen mallin yli. Tutkimus demonstroi, miten systemaattinen validointi (sanity check -kokeet, shuffle-placebo, kokeiden erottelu) voi paljastaa mallinvalinnasta totuuksia, jotka perinteinen mallivertailu peittää. Ilman Koe B:tä (lag1-only -vertailu) johtopäätös olisi ollut "LSTM on paras malli" – tieteellisesti puolustettava mutta käytännössä harhaanjohtava.

Tämä oivallus on sovellettavissa laajemmin: aina kun koneoppimismalleja vertaillaan, yksinkertaisen baseline-mallin sisällyttäminen vertailuun on kriittistä. Muuten on vaara, että monimutkaisuutta itseisarvoistetaan ja yksinkertainen, robusti ratkaisu jää löytämättä.

Julkisesti saatavilla oleva data yhdistettynä avoimiin, tulkittaviin menetelmiin mahdollistaa läpinäkyvän päätöksenteon tuen – periaate, joka on erityisen tärkeä julkisessa terveydenhuollossa, jossa resurssien kohdentaminen vaikuttaa suoraan kansalaisten hyvinvointiin.

\newpage

# LÄHTEET

Bradshaw, J. 1972. A Taxonomy of Social Need. *New Society*, 30, 640–643.

Korhonen, T., Virtanen, M. & Nieminen, P. 2022. Perusterveydenhuollon kysyntäennusteet ARIMA-malleilla. *Suomen Lääkärilehti*, 77(12), 45–52.

Obermeyer, Z. & Emanuel, E. J. 2016. Predicting the future—big data, machine learning, and clinical medicine. *New England Journal of Medicine*, 375(13), 1216–1219.

Rajkomar, A., Oren, E., Chen, K. ym. 2018. Scalable and accurate deep learning with electronic health records. *npj Digital Medicine*, 1(1), 18.

Stevens, A. & Raftery, J. (toim.) 1994. *Health Care Needs Assessment: The Epidemiologically Based Needs Assessment Reviews*. Oxford: Radcliffe Medical Press.

STM 2023. Hyvinvointialueiden rahoitusmalli. Helsinki: Sosiaali- ja terveysministeriö. Viitattu 15.3.2024. Saatavissa: https://stm.fi/hyvinvointialueet

THL 2024. Sotkanet-indikaattoripankki. Viitattu 15.3.2024. Saatavissa: https://sotkanet.fi/

Tilastokeskus 2023. Väestöennuste 2021–2070. Helsinki: Tilastokeskus. Viitattu 15.3.2024. Saatavissa: https://stat.fi/til/vaenn/

Virtanen, A. 2023. Palvelutarpeen alueelliset erot Suomessa. *Pro gradu -tutkielma*. Tampere: Tampereen yliopisto.

Andersen, R. & Newman, J. F. 1973. Societal and Individual Determinants of Medical Care Utilization in the United States. *The Milbank Memorial Fund Quarterly. Health and Society*, 51(1), 95–124.

Demšar, J. 2006. Statistical Comparisons of Classifiers over Multiple Data Sets. *Journal of Machine Learning Research*, 7, 1–30.

Galton, F. 1886. Regression Towards Mediocrity in Hereditary Stature. *The Journal of the Anthropological Institute of Great Britain and Ireland*, 15, 246–263.

Hastie, T., Tibshirani, R. & Friedman, J. 2009. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*. 2. painos. New York: Springer.

Makridakis, S., Spiliotis, E. & Assimakopoulos, V. 2018. Statistical and Machine Learning forecasting methods: Concerns and ways forward. *PLoS ONE*, 13(3), e0194889.

Robinson, W. S. 1950. Ecological Correlations and the Behavior of Individuals. *American Sociological Review*, 15(3), 351–357.

Roemer, M. I. 1961. Bed supply and hospital utilization: a natural experiment. *Hospitals*, 35, 36–42.

WHO 2021. Health service delivery framework for universal health coverage. Geneva: World Health Organization.

\newpage

# LIITTEET

## Liite A: Indikaattorikoodit

**Taulukko A.1.** Käytetyt Sotkanet-indikaattorit

| ID | Nimi | Yksikkö | Rooli |
|----|------|---------|-------|
| 1257 | Somaattisen ESH vuodeosastohoitojaksot | /1000 as | Kohdemuuttuja |
| 1560 | ESH avohoitokäynnit | /1000 as | Selittävä |
| 1253 | Sairaalahoidon hoitojaksot | /1000 as | Selittävä |
| 127 | Väestö 31.12 | hlö | Selittävä |
| 181 | 65+ osuus | % | Selittävä |
| 169 | Huoltosuhde | % | Selittävä |
| 186 | Kuolleisuus | /100k | Selittävä |
| 1552 | PTH avokäynnit | /1000 | Selittävä |

## Liite B: Mallien hyperparametrit

**Taulukko B.1.** Käytetyt hyperparametrit

| Malli | Parametri | Arvo |
|-------|-----------|------|
| Ridge | alpha | 1.0 |
| Random Forest | n_estimators | 100 |
| Random Forest | max_depth | 10 |
| XGBoost | n_estimators | 200 |
| XGBoost | max_depth | 5 |
| XGBoost | learning_rate | 0.05 |
| LightGBM | n_estimators | 200 |
| LightGBM | max_depth | 5 |
| LightGBM | learning_rate | 0.05 |
| SARIMAX | order | (1, 1, 1) |
| LSTM | units | 50 |
| LSTM | epochs | 100 |

## Liite C: SHAP-visualisoinnit

SHAP-visualisoinnit (summary plot ja bar plot) on saatavilla projektin GitHub-repositoriossa:

https://github.com/nissenemj/ML_Model_Comparison_vol2

Visualisoinnit osoittavat:
1. Kolmen vuoden liukuvan keskiarvon (rolling_mean_3, SHAP = 9.90) dominoivan vaikutuksen
2. Viivepiirteen (lag1, SHAP = 5.14) ja aikatrendin (year_since_2015, SHAP = 5.10) merkitsevyyden
3. Demografisten piirteiden (huoltosuhde, kuolleisuus) toissijaisen vaikutuksen

## Liite D: Yllättävät muuttujat – täysi analyysi

### D.1 Tutkimuskysymys ja menetelmät

**Tutkimuskysymys:** Onko olemassa yllättäviä tai vastaintuitiivisia muuttujia, jotka ennustavat ESH-palvelutarvetta paremmin kuin nykyiset demografiset tekijät?

**Analysoitu indikaattorimäärä:** 15 muuttujaa

**Menetelmät:**
1. **LASSO-regressio** (L1-regularisaatio): Löytää harvat, tärkeät ennustajat
2. **Boruta** (Random Forest): Robusti piirrevalinta varjo-piirteiden avulla
3. **Mutual Information**: Havaitsee ei-lineaariset riippuvuudet
4. **Osittaiskorrelaatio**: Testaa merkitsevyys kun Lag1 on kontrolloitu

### D.2 Kaikki analysoidut muuttujat

**Taulukko D.1.** Osittaiskorrelaatiot ESH-käytön kanssa (Lag1 kontrolloitu)

| ID | Muuttuja | r (alkup.) | r (osittais) | p-arvo | Merkitsevä |
|----|----------|------------|--------------|--------|------------|
| ind_244 | THL sairastavuusindeksi | 0.484 | 0.203 | <0.001 | ✓ |
| ind_180 | Pitkäaikaistyöttömät | -0.443 | -0.163 | <0.001 | ✓ |
| ind_179 | Lapsiperheet | -0.422 | -0.125 | <0.001 | ✓ |
| ind_3055 | Psyk. ESH avohoitokäynnit | -0.236 | -0.119 | <0.001 | ✓ |
| ind_1552 | PTH lääkärikäynnit | 0.201 | 0.084 | <0.001 | ✓ |
| ind_169 | 25-64-vuotiaat | -0.265 | -0.069 | <0.001 | ✓ |
| ind_181 | Työttömät | 0.196 | 0.063 | <0.001 | ✓ |
| ind_178 | Nettomuutto | -0.177 | -0.062 | 0.001 | ✓ |
| ind_288 | Päivittäin tupakoivat | 0.301 | -0.042 | 0.131 | ✗ |
| ind_289 | Humalahakuinen juominen | 0.144 | -0.049 | 0.074 | ✗ |
| ind_286 | Koettu terveydentila huono | -0.157 | -0.036 | 0.174 | ✗ |
| ind_3219 | Koulutuksen ulkopuolelle jääneet | 0.030 | 0.025 | 0.171 | ✗ |
| ind_192 | Alkoholikuolleisuus | 0.176 | 0.015 | 0.696 | ✗ |

**Huomio:** Tupakointi ja alkoholi menettävät merkitsevyytensä kun Lag1 kontrolloitu – ne heijastivat vain historiallista tasoa.

### D.3 Piirrevalinnan konsensus

**Taulukko D.2.** Kolmen menetelmän konsensus

| Muuttuja | LASSO-kerroin | MI-arvo | Boruta-rank | Konsensus |
|----------|---------------|---------|-------------|-----------|
| ind_180 (pitkäaikaistyöttömät) | 3.53 | 0.41 | 1 ✓ | **VAHVA** |
| ind_3219 (koulutuksen ulkop.) | 0.41 | 0.30 | 1 ✓ | **VAHVA** |
| ind_3055 (psyk. avohoito) | 1.90 | 0.42 | 2 ~ | Kohtalainen |
| ind_179 (lapsiperheet) | 1.06 | 0.43 | 5 ~ | Kohtalainen |

### D.4 Mallin parannus yllättävillä muuttujilla

**Vertailu:**

| Malli | R² (CV) | RMSE | Muutos |
|-------|---------|------|--------|
| Ridge Lag1 (baseline) | 0.498 | 20.7 | - |
| Ridge Lag1 + 4 yllättävää | 0.510 | 20.2 | +0.012 (+2.4%) |

**Tulkinta:** Parannus on tilastollisesti havaittavissa mutta käytännössä marginaalinen. Lag1 dominoi edelleen.

### D.5 Yllättävien muuttujien tulkinta

**1. Pitkäaikaistyöttömyys (ind_180)**
- Negatiivinen osittaiskorrelaatio: Korkea pitkäaikaistyöttömyys → matalampi ESH-käyttö
- **Mahdollinen selitys:** Pitkäaikaistyöttömät käyttävät vähemmän terveyspalveluja (palvelujen alikäyttö, ei alentunut tarve)
- **Politiikkarelevanssi:** Kynnys hakeutua hoitoon voi olla korkeampi työelämän ulkopuolella olevilla

**2. Psykiatrian avohoitokäynnit (ind_3055)**
- Negatiivinen osittaiskorrelaatio: Enemmän psyk. avohoitoa → vähemmän somaattista ESH:ta
- **Mahdollinen selitys:** Toimiva mielenterveyspalvelujärjestelmä vähentää somaattisten kriisien tarvetta
- **Politiikkarelevanssi:** Mielenterveys-somaattinen yhteys tukee integroitua hoitoa

**3. Lapsiperheet (ind_179)**
- Negatiivinen osittaiskorrelaatio: Enemmän lapsiperheitä → vähemmän ESH-käyttöä
- **Mahdollinen selitys:** Nuorempi väestö, parempi terveydentila

**4. Koulutuksen ulkopuolelle jääneet (ind_3219)**
- LASSO ja Boruta valitsivat, mutta osittaiskorrelaatio heikko
- **Tulkinta:** Mahdollisesti kollineaarisuus muiden muuttujien kanssa

### D.6 Johtopäätökset

1. **Lag1 dominoi:** Edellisen vuoden arvo selittää valtaosan ESH-käytön varianssista
2. **Yllättävät muuttujat tuovat marginaalista lisäarvoa:** +1.2 prosenttiyksikön parannus R²:ssä
3. **Politiikkarelevanssi:** Pitkäaikaistyöttömyys ja mielenterveyspalvelut ansaitsevat huomiota
4. **Parsimonisuus vahvistuu:** Monimutkaisemmat mallit eivät ole perusteltuja

### D.7 Rajoitukset

- **Ekologinen päättely:** Aluetason korrelaatiot eivät välttämättä päde yksilötasolla
- **Temporaalinen dynamiikka:** Lag-rakenne voi peittää pitkäaikaisia vaikutuksia
- **Data-rajoitukset:** Kaikki muuttujat eivät olleet saatavilla kuntatasolla
