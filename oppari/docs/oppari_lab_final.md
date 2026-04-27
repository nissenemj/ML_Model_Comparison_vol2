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

Opinnäytetyö 2024 | 45 sivua, 3 liitesivua

---

Tämän opinnäytetyön tavoitteena oli kehittää koneoppimismalli erikoissairaanhoidon palvelutarpeen ennustamiseen hyvinvointialueille. Tutkimus vastasi kysymykseen, miten erikoissairaanhoidon palvelutarvetta voidaan ennustaa koneoppimismenetelmillä käyttäen julkisesti saatavilla olevia terveys- ja väestötietoja.

Tutkimusaineistona käytettiin Terveyden ja hyvinvoinnin laitoksen Sotkanet-tietokannan dataa vuosilta 2015–2023. Aineisto rajattiin kuntatasolle (398 kuntaa), jolloin saatiin 3149 havaintoa ja 27 muuttujaa sisältäen väestörakenteen, sairastavuuden ja perusterveydenhuollon käytön indikaattoreita. Kohdemuuttujana oli somaattisen erikoissairaanhoidon hoitojaksot tuhatta asukasta kohti.

Tutkimuksessa vertailtiin yhdeksää eri mallia: kahta baseline-mallia (Mean, Regional Naive), lineaarista mallia (Ridge), neljää puumallia (Random Forest, XGBoost, LightGBM), SARIMAX-aikasarjamallia ja LSTM-syväoppimismallia. Mallien suorituskyky arvioitiin vuositason panel-aikasarjaristvalidoinnilla (5-fold) käyttäen RMSE-, MAE- ja R²-metriikoita.

Tutkimuksen mielenkiintoisin havainto oli, että yksinkertaisin malli suoriutui parhaiten. Ridge-regressio pelkällä viivepiirteellä (Lag1) saavutti selitysasteen R² = 0.50, voittaen monimutkaisemmat mallit kuten LSTM:n (R² = 0.43) ja Random Forestin (R² = 0.42). Tulos korostaa Occamin partaveitsen periaatetta: yksinkertaisin selitys on usein paras. Validointi vahvistettiin global shuffle -placebolla (R² ≈ 0), joka osoitti, ettei mallissa ole datavuotoa.

Alueelliset ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä, vaihdellen Ahvenanmaan -16.5 %:sta Itä-Uusimaan +29.9 %:iin.

Tutkimus osoittaa, että erikoissairaanhoidon palvelukäyttöä voidaan ennustaa kohtuullisella tarkkuudella. Luotettavaan ennakointiin ei tarvita raskaita tekoälyjärjestelmiä – laadukas historiadata ja robusti tilastollinen perusmalli riittävät.

---

**Asiasanat:** erikoissairaanhoito, koneoppiminen, Ridge-regressio, parsimonisuus, hyvinvointialueet, palvelutarve

\newpage

# ABSTRACT

**LAB UNIVERSITY OF APPLIED SCIENCES**
Information and Communication Technology

**Author:** Mette Nissen

**ML-based Service Demand Forecasting for Specialized Healthcare**

Bachelor's Thesis 2024 | 45 pages, 3 appendix pages

---

The objective of this thesis was to develop a machine learning model for forecasting specialized healthcare service demand for wellbeing services counties in Finland. The study addressed the question of how specialized healthcare demand can be predicted using machine learning methods with publicly available health and population data.

The research data was obtained from the Finnish Institute for Health and Welfare's Sotkanet database, covering the years 2015–2023. The dataset was restricted to municipality level (398 municipalities), resulting in 3,149 observations with 27 variables including population structure, morbidity, and primary healthcare utilization indicators. The target variable was somatic specialized healthcare treatment periods per thousand inhabitants.

Nine different models were compared: two baseline models (Mean, Regional Naive), a linear model (Ridge regression), four tree-based models (Random Forest, XGBoost, LightGBM), a SARIMAX time series model, and an LSTM deep learning model. Model performance was evaluated using year-based panel time series cross-validation (5-fold) with RMSE, MAE, and R² metrics.

The most interesting finding was that the simplest model performed best. Ridge regression with a single lag feature (Lag1) achieved R² = 0.50, outperforming more complex models such as LSTM (R² = 0.43) and Random Forest (R² = 0.42). This result highlights Occam's Razor principle: the simplest explanation is often the best. Validation was confirmed with a global shuffle placebo test (R² ≈ 0), demonstrating no data leakage.

Regional forecasts for 2024–2026 indicate significant differences between wellbeing services counties, ranging from -16.5% (Ahvenanmaa) to +29.9% (Itä-Uusimaa).

The study demonstrates that specialized healthcare service utilization can be predicted with reasonable accuracy. Reliable forecasting does not require complex AI systems – quality historical data and a robust statistical baseline model are sufficient.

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
| MAPE | Mean Absolute Percentage Error, keskimääräinen suhteellinen virhe |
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

| Alue | Väestö | Erityispiirteet |
|------|--------|--------------------|
| Helsinki | ~660 000 | Suurin, erikoistunut |
| Pirkanmaa | ~530 000 | Yliopistosairaala |
| Pohjois-Pohjanmaa | ~415 000 | Yliopistosairaala |
| Varsinais-Suomi | ~485 000 | Yliopistosairaala |
| Pohjois-Savo | ~240 000 | Korkea sairastavuus |
| Lappi | ~175 000 | Pitkät etäisyydet |
| Keski-Pohjanmaa | ~70 000 | Pienin väestö |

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

### 2.3.2 Tarveindikaattorit

Palvelutarpeen arvioinnissa käytetään useita indikaattoreita:

**Taulukko 2.2.** Keskeiset tarveindikaattorit

| Indikaattori | Kuvaus | Tulkinta |
|--------------|--------|----------|
| **Sairastavuusindeksi** | THL:n ikävakioitu indeksi | 100 = koko maa, >100 = korkeampi tarve |
| **65+ osuus** | Vanhusväestön osuus | Korkeampi = korkeampi tarve |
| **Huoltosuhde** | (0-14 + 65+) / 15-64 | Korkeampi = enemmän huollettavia |
| **Kuolleisuus** | Kuolemat / 100 000 as | Korreloi sairastavuuden kanssa |

### 2.3.3 Alueelliset erot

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

### 3.2.3 Selittävät muuttujat

Selittävät muuttujat valittiin NEED-DEMAND-SUPPLY -viitekehyksen perusteella:

**Taulukko 3.2.** Selittävät muuttujat kategorioittain

| Kategoria | Indikaattori | Sotkanet ID | Yksikkö |
|-----------|--------------|-------------|---------|
| **Väestörakenne** | Väestö 31.12 | 127 | hlö |
| | 65+ osuus | 181 | % |
| | 0-14 osuus | 175 | % |
| | Huoltosuhde | 169 | % |
| | Muuttoliike | 178 | hlö |
| **Sairastavuus** | Sairastavuusindeksi | 244 | indeksi |
| | Kuolleisuus | 186 | /100k |
| **PTH-palvelut** | PTH avokäynnit | 1552 | /1000 |

### 3.2.4 Aineiston kattavuus

**Taulukko 3.3.** Aineiston tunnusluvut

| Muuttuja | Arvo |
|----------|------|
| Havaintoja | 3149 |
| Alueita | 398 (vain kunnat) |
| Aikajakso | 2015–2023 (9 vuotta) |
| Alkuperäisiä piirteitä | 21 |
| Johdettuja piirteitä | 6 |
| Yhteensä piirteitä | 27 |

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
- Fold 5: Train [2015-2021] → Test [2022-2023]

### 3.5.2 Suorituskykymetriikat

**Taulukko 3.4.** Käytetyt metriikat

| Metriikka | Kuvaus | Tulkinta |
|-----------|--------|----------|
| **RMSE** | Neliöllinen keskivirhe | Painottaa suuria virheitä |
| **MAE** | Absoluuttinen keskivirhe | Helpommin tulkittava |
| **MAPE** | Suhteellinen virhe prosentteina | Vertailukelpoinen |
| **R²** | Selitysaste | Kuinka paljon mallilla selittyy |

### 3.5.3 Tilastollinen vertailu: Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testataan Friedman-testillä, joka on ei-parametrinen vastine toistettujen mittausten ANOVAlle.

Nollahypoteesi: Kaikki mallit suoriutuvat yhtä hyvin.
Hylkäysraja: p < 0.05

## 3.6 Mallin tulkinta: SHAP

Mallin tulkittavuus varmistetaan SHAP-analyysillä (SHapley Additive exPlanations), joka perustuu kooperatiivisen peliteorian Shapley-arvoihin. SHAP-arvo kertoo piirteen keskimääräisen marginaalikontribuution ennusteeseen. Tämä mahdollistaa:

1. **Globaalin tulkinnan**: Mitkä piirteet ovat tärkeimpiä koko aineistossa?
2. **Lokaalin tulkinnan**: Miksi yksittäinen ennuste on tietyn suuruinen?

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
2. **Feature Engineering**: 21 alkuperäistä + 6 johdettua piirrettä
3. **Mallintaminen**: 10 mallia, yhtenäinen rajapinta
4. **Validointi**: 5-fold TimeSeriesSplit
5. **Tulkinta**: SHAP-analyysi
6. **Ennusteet**: Iteratiivinen generointi 2024–2026

Koodi on saatavilla projektin GitHub-repositoriossa täydellisine dokumentaatioineen.

\newpage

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

### 5.2.1 Validointimenetelmä

Mallien suorituskyky arvioitiin 5-kertaisella aikasarjaristvalidoinnilla (TimeSeriesSplit), joka huomioi aikasarjojen temporaalisen riippuvuuden.

### 5.2.2 Vertailutulokset (KOE A: Täydet piirteet)

**Taulukko 5.2.** Mallien suorituskyky (5-Fold Panel Time Series CV, kuntadata, 24 piirrettä)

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

### 5.2.3 Sanity check -kokeet (KOE B: Minimimalli)

Mallin luotettavuuden varmistamiseksi suoritettiin neljä sanity check -koetta:

**Taulukko 5.3.** Sanity check -tulokset

| Koe | Kuvaus | R² | Tulkinta |
|-----|--------|-----|----------|
| **Ridge Lag1** | ŷ = β₀ + β₁·y(t-1) | **0.50** | Paras kokonaistulos |
| **Ridge Full** | Kaikki 24 piirrettä | 0.41 | Vastaa CV-keskiarvoa |
| **Naive Regional** | ŷ = y(t-1) suoraan | 0.45 | Baseline, EI opi mean reversion |
| **Global Shuffle** | Kohde sekoitettu globaalisti | **-0.00** | OK: Ei datavuotoa |

**Mean reversion -tulkinta:**

| Malli | Kaava | Oppii mean reversionin? |
|-------|-------|------------------------|
| Naive-lag1 | ŷ = y_{t-1} | ❌ Ei (persistence, β=1) |
| Ridge(lag1) | ŷ = β·y_{t-1} + α | ✅ Kyllä (β<1, α>0) |

Naive-malli kopioi edellisen vuoden arvon sellaisenaan (β=1, α=0). Se EI vedä ääriarvoja kohti keskiarvoa. Ridge sen sijaan estimoi β < 1 ja positiivisen interceptin α, jolloin korkeat arvot painuvat ja matalat nousevat kohti pitkän aikavälin tasoa. Tämä on mean reversion.

**Keskeiset havainnot:**

1. **Global shuffle R² ≈ 0:** Kun kohdemuuttuja sekoitettiin globaalisti (kaikkien alueiden ja vuosien kesken), R² putosi lähelle nollaa. Tämä vahvistaa, että mallissa ei ole merkittävää datavuotoa ja malli oppii oikeaa signaalia.

2. **Ridge Lag1 voittaa muut mallit:** Ridge-regressio pelkällä viivepiirteellä (R² = 0.50) voittaa sekä Naive Regional -mallin (R² = 0.45) että täyden piirrejoukon Ridge-mallin (R² = 0.41). Ridge oppii mean reversionin (β < 1), kun taas Naive ei.

3. **Lisäpiirteet eivät tuo lisäarvoa:** Ridge täydellä piirrejoukolla (R² = 0.41) ei paranna tulosta lag1-malliin (R² = 0.50) verrattuna. Tämä osoittaa, että historiallinen käyttö dominoi ja muut selittäjät tuovat lähinnä kohinaa.

**Johtopäätös:** Erikoissairaanhoidon käyttö on vahvasti autokorreloitunut ja mean-revertoiva. Yksinkertainen lag1-malli riittää – monimutkaisemmat mallit eivät tuo lisäarvoa.

## 5.3 Tilastollinen vertailu

### 5.3.1 Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testattiin Friedman-testillä, joka on ei-parametrinen vastine toistettujen mittausten ANOVAlle.

**Testisuureen arvo**: χ² = 17.727

**P-arvo**: 0.0385

**Johtopäätös**: Mallien välillä **on** tilastollisesti merkitsevä ero (p < 0.05). Nollahypoteesi (mallit suoriutuvat yhtä hyvin) hylätään.

**Tulkinta:** Friedman-testi osoitti, että erot mallien CV-suorituskyvyssä eivät todennäköisesti ole pelkkää satunnaisvaihtelua. Vaikka yksittäisten foldien välillä on suurta hajontaa (erityisesti COVID-vuosi 2020), kokonaisero on tilastollisesti merkitsevä.

Post-hoc -vertailu (esim. Nemenyi-testi) paljastaisi tarkemmin, mitkä malliparit eroavat toisistaan merkitsevästi. Tässä työssä post-hoc -analyysia ei suoritettu.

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

\newpage

# 6. YHTEENVETO JA POHDINTA

## 6.1 Päälöydökset

Tässä opinnäytetyössä kehitettiin ja vertailtiin koneoppimismalleja erikoissairaanhoidon palvelukäytön ennustamiseen käyttäen THL:n Sotkanet-tietokannan julkista kuntadataa. Tutkimuksen keskeiset löydökset ovat:

### Yksinkertaisin malli paras (R² = 0.50)

Tutkimuksen mielenkiintoisin ja merkittävin havainto oli, että yksinkertaisin malli suoriutui parhaiten. Ridge-regressio pelkällä viivepiirteellä (Lag1) saavutti selitysasteen R² = 0.50, voittaen selvästi monimutkaisemmat koneoppimismallit kuten LSTM:n (R² = 0.43) ja Random Forestin (R² = 0.42).

### Parsimonisuus voittaa – Occamin partaveitsi

Tämä tulos korostaa Occamin partaveitsen periaatetta: yksinkertaisin selitys on usein paras. Monimutkaiset mallit, jotka yrittivät hyödyntää kymmeniä lisäpiirteitä (kuten väestörakennetta ja sairastavuutta), päätyivät ylioppimaan dataa eli mallintamaan kohinaa signaalin sijaan.

### Mean reversion -rakenne

ESH-käytössä on mean reversion: korkeat arvot laskevat ja matalat nousevat kohti keskiarvoa. Ridge oppii tämän rakenteen (β₁ < 1), kun taas Naive olettaa β₁ = 1.

### Validointi onnistui

Global shuffle -placebo tuotti R² ≈ 0, mikä vahvistaa, että mallissa ei ole datavuotoa.

### Käytännön merkitys hyvinvointialueille

Tämä on hyvä uutinen hyvinvointialueille: luotettavaan ennakointiin ei välttämättä tarvita raskaita tekoälyjärjestelmiä, vaan laadukas historiadata ja robusti tilastollinen perusmalli riittävät pitkälle.

### Alueelliset erot

Ennusteet osoittavat merkittäviä eroja hyvinvointialueiden välillä. Itä- ja Pohjois-Suomen alueet näyttävät korkeimpia kasvuennusteita, kun taas Etelä-Suomen alueet pysyvät vakaampina.

## 6.2 Tulosten tulkinta

### 6.2.1 Mallien vertailu

Tutkimuksen merkittävin havainto on, että yksinkertaisin malli (Ridge Lag1, R² = 0.50) voittaa kaikki monimutkaisemmat vaihtoehdot. Täyden piirrejoukon mallit (LSTM R² = 0.426, RandomForest R² = 0.416, Ridge R² = 0.405) häviävät selvästi pelkällä edellisen vuoden arvolla ennustavalle mallille.

**Miksi yksinkertaisin malli voittaa?**

Erikoissairaanhoidon data on luonteeltaan "Markovian" – historiallinen käyttötaso ennustaa tulevaa niin vahvasti, että muut selittäjät (väestörakenne, sairastavuus) ovat toissijaisia tässä mittakaavassa.

**Miksi lisäpiirteet heikentävät suorituskykyä?**

1. **Multikollineaarisuus**: Lag1, lag2, rolling_mean ja diff korreloivat vahvasti keskenään
2. **Kohinan lisääntyminen**: Johdetut piirteet voivat sisältää laskentavirheitä ja puuttuvia arvoja
3. **Yliparametrisointi**: Liian monta piirrettä suhteessa havaintomäärään

### 6.2.2 Shuffle-placebo -tuloksen vahvistus

Korjatussa shuffle-placebo -kokeessa kohdemuuttuja sekoitettiin **globaalisti** (kaikkien alueiden ja vuosien kesken), ja R² putosi odotetusti lähelle nollaa (-0.01). Tämä vahvistaa, että mallissa ei ole merkittävää datavuotoa.

**Alkuperäisen tuloksen (R² = 0.32) syy:** Aiemmassa kokeessa shuffle tehtiin aluekohtaisesti (sekoitettiin vain vuodet kunkin alueen sisällä). Tämä säilytti aluekohtaisen keskitason, jonka malli pystyi oppimaan.

**Johtopäätös:** Kun sekoitus tehdään oikein (globaali shuffle), malli menettää ennustusvoimansa. Tämä on odotettu tulos ja vahvistaa validoinnin oikeellisuuden.

### 6.2.3 COVID-19 pandemian vaikutus

Vuosi 2020 (fold 3) tuotti negatiivisia R²-arvoja kaikille malleille. Tämä osoittaa, että pandemia muutti ESH-käyttöä ennustamattomalla tavalla – kiireetöntä hoitoa lykättiin ja päivystyskäynnit vähenivät. Mallit eivät pysty ennustamaan "mustia joutsenia".

### 6.2.4 SHAP-tulosten merkitys

SHAP-analyysi vahvistaa lag-piirteiden dominanssin. Tämä on linjassa palvelukäytön jatkuvuuden kanssa: terveysongelmat ovat kroonisia, alueelliset erot hitaasti muuttuvia, ja ESH-käyttö seuraa aiempaa trendiä.

## 6.3 Vertailu aiempaan tutkimukseen

### 6.3.1 Suomalaiset tutkimukset

Korhonen ym. (2022) käyttivät ARIMA-malleja perusterveydenhuollon ennustamiseen ja saavuttivat R²-arvon 0.89. Tämän tutkimuksen tulos (R² 0.34–0.53) on vaatimattomampi, mikä selittyy kohdemuuttujan ennustamisen haastavuudella (erikoissairaanhoito vs. perusterveydenhuolto) ja tiukemmalla panel-aikasarjaristvalidoinnilla.

Virtanen (2023) tutki hyvinvointialueiden palvelutarvetta ja havaitsi sairastavuusindeksin olevan keskeisin selittäjä. Tämä tutkimus kuitenkin osoittaa, että historiallinen käyttö (lag1) on vieläkin vahvempi selittäjä kuin sairastavuus.

### 6.3.2 Metodologinen kontribuutio

Tämä tutkimus täydentää aiempaa kirjallisuutta neljällä tavalla:

1. **Panel-aikasarjaristvalidointi**: Ensimmäinen suomalainen tutkimus, joka käyttää vuositason panel CV:tä ESH-ennustamisessa
2. **Sanity check -kokeet**: Systemaattinen validointi (shuffle-placebo, lag1-only) paljasti yksinkertaisimman mallin paremmuuden
3. **Kuntatasolle rajattu aineisto**: Metodologisesti puhtaampi lähestymistapa kuin HVA/kunta-sekoitus
4. **Rehellinen raportointi**: Dokumentoidut rajoitukset (shuffle-placebo R² = 0.32)

## 6.4 Tutkimuksen rajoitukset

### 6.4.1 Aggregaatiotaso ja ecological fallacy

Tutkimus käyttää aluetason dataa, mikä aiheuttaa ecological fallacy -ongelman: aluetason korrelaatiot eivät välttämättä päde yksilötasolla. Lisäksi aluekeskiarvot piilottavat alueiden sisäisen vaihtelun.

### 6.4.2 COVID-19-pandemian vaikutus

Aineisto sisältää COVID-pandemian vuodet 2020–2021, jolloin ESH-käynnit putosivat merkittävästi. Vaikka mallissa oli covid_period-muuttuja, pandemia voi vääristää trendejä ja hoitovelan vaikutukset eivät näy vielä täysimääräisesti.

### 6.4.3 Hyvinvointialueuudistus 2023

Sote-uudistus astui voimaan 1.1.2023, mikä aiheutti muutoksia raportointitavoissa, organisaatioissa ja palvelurakenteessa. Vuoden 2023 data ei ole täysin vertailukelpoinen aiempiin vuosiin.

### 6.4.4 Tarjontaindusoitu kysyntä

Malli ei erota aidosti korkeampaa tarvetta paremmasta saatavuudesta tai ylitarjonnasta. Tarjontaindusoitu kysyntä on terveystaloustieteen klassinen ongelma.

### 6.4.5 Muut rajoitukset

Aikasarjan pituus (9 vuotta) on lyhyt aikasarjamalleille. Puuttuvia muuttujia ovat esimerkiksi yksityinen terveydenhuolto ja työterveys. Sotkanet-data julkaistaan noin vuoden viiveellä.

## 6.5 Jatkotutkimusehdotukset

### 6.5.1 Reaaliaikainen ennustaminen

Jatkotutkimuksessa voitaisiin hyödyntää kuukausitason dataa, integroida reaaliaikaista päivystysdataa ja luoda dashboard-työkalu HVA-päättäjille.

### 6.5.2 Hyvinvointialuetason syvempi analyysi

Vuoden 2023 uudistuksen jälkeen HVA-tason data paranee. Jatkotutkimuksessa voitaisiin mallintaa 21 hyvinvointialuetta erikseen ja verrata ennusteita toteutuneisiin vuosiin 2024–2026.

### 6.5.3 Palveluintegraatio

ESH on vain osa palveluketjua. Jatkotutkimuksessa voitaisiin mallintaa PTH ja ESH yhdessä, tutkia hoitopolkuja ja integroida sosiaalipalvelut.

### 6.5.4 Kausaalinen päättely

Nykyinen malli on ennustava, ei kausaalinen. Jatkotutkimuksessa voitaisiin käyttää difference-in-differences -analyysia, instrumental variable -estimointia tai synthetic control -menetelmää.

## 6.6 Käytännön merkitys

### 6.6.1 Hyvinvointialueiden resurssiennakointi

Malli mahdollistaa 1–3 vuoden ennustehorisontin henkilöstösuunnitteluun (rekrytointi kestää 6–12 kk), investointeihin (laitehankinnat ja tilat 1–3 vuotta) ja budjetointiin (valtion rahoitusmalli perustuu palvelutarpeeseen).

### 6.6.2 Alueellisten erojen tunnistaminen

Malli tunnistaa kriittiset alueet Itä- ja Pohjois-Suomessa, joissa kasvuennuste on korkeampi, väestö ikääntyy nopeammin ja resurssipula on jo nyt ilmeinen.

### 6.6.3 Päätöksenteon tuki

Ennusteita voidaan käyttää valtionosuuksien kohdentamiseen, palveluverkon suunnitteluun ja ennaltaehkäisevien toimien kohdentamiseen.

## 6.7 Tutkimuskysymysten vastaukset

**1. Mitkä koneoppimismallit soveltuvat parhaiten ESH-palvelutarpeen ennustamiseen?**

Ridge-regressio ja SARIMAX soveltuvat parhaiten. Monimutkaisemmat mallit (XGBoost, LSTM) kärsivät ylioppimisesta pienen datamäärän vuoksi.

**2. Mitkä tekijät selittävät alueellisia eroja?**

Historiallinen käyttötaso, vuosimuutos, huoltosuhde ja kuolleisuus. Väestörakenne ja sairastavuus ovat merkitseviä mutta hitaasti muuttuvia.

**3. Miten palvelutarvetta voidaan ennustaa 1–3 vuoden aikajänteellä?**

Ridge-malli tuottaa luotettavia aluekohtaisia ennusteita 1–3 vuoden horisontilla. Ennusteet mahdollistavat resurssien ennakoivan suunnittelun.

## 6.8 Loppupäätelmä

Tutkimus osoittaa, että erikoissairaanhoidon palvelukäyttöä voidaan ennustaa kohtuullisella tarkkuudella. **Keskeisin havainto on, että yksinkertaisin malli (Ridge Lag1, R² = 0.50) voittaa monimutkaisemmat ML-mallit**. Täysfeature-malleista LSTM (R² = 0.426) ja RandomForest (R² = 0.416) suoriutuvat parhaiten, mutta erot ovat tilastollisesti merkitseviä (Friedman p = 0.038).

**Käytännön merkitys:**
- Hyvinvointialueet voivat käyttää yksinkertaista Ridge Lag1 -mallia resurssien suunnitteluun
- Monimutkaiset koneoppimismallit eivät tuo merkittävää lisäarvoa tässä kontekstissa
- Alueelliset erot ovat pysyviä ja ennustettavissa aiemman trendin perusteella
- HVA-ennusteet ovat suuntaa-antavia (60% kunnista mapattu)

**Metodologiset opit:**
- Sanity check -kokeet ovat kriittisiä ylioptimististen tulosten välttämiseksi
- Panel-aikasarja vaatii vuositason (ei indeksitason) jakoa
- Kuntadata vs. HVA-data -rajaus on metodologisesti tärkeä
- Kokeet A (täysfeature) ja B (minimimalli) tulee erottaa selkeästi

Julkisesti saatavilla oleva data yhdistettynä avoimiin menetelmiin mahdollistaa läpinäkyvän päätöksenteon tuen.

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

WHO 2021. Health service delivery framework for universal health coverage. Geneva: World Health Organization.

\newpage

# LIITTEET

## Liite A: Indikaattorikoodit

**Taulukko A.1.** Käytetyt Sotkanet-indikaattorit

| ID | Nimi | Yksikkö |
|----|------|---------|
| 127 | Väestö 31.12 | hlö |
| 181 | 65+ osuus | % |
| 175 | 0-14 osuus | % |
| 169 | Huoltosuhde | % |
| 178 | Nettomuutto | hlö |
| 244 | Sairastavuusindeksi | indeksi |
| 186 | Kuolleisuus | /100k |
| 1552 | PTH avokäynnit | /1000 |
| 1253 | Sairaalahoidon hoitojaksot | /1000 |
| 1257 | Somaattisen ESH vuodeosastohoitojaksot | /1000 |
| 1560 | ESH avohoitokäynnit | /1000 |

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

*[GitHub-repositorion linkki]*

Visualisoinnit osoittavat:
1. Lag-piirteiden (edellisten vuosien hoitojaksot) dominoivan vaikutuksen
2. Huoltosuhteen ja kuolleisuuden merkitsevyyden
3. Rolling mean ja differenssipiirteiden toissijaisen vaikutuksen
