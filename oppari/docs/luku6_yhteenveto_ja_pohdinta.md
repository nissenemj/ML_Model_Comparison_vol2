# 6. YHTEENVETO JA POHDINTA

Tässä luvussa esitetään tutkimuksen päälöydökset, tulkitaan tuloksia suhteessa aiempaan tutkimukseen, käsitellään tutkimuksen rajoituksia ja esitetään jatkotutkimusehdotuksia.

## 6.1 Päälöydökset

Tässä opinnäytetyössä kehitettiin ja vertailtiin koneoppimismalleja erikoissairaanhoidon palvelutarpeen ennustamiseen käyttäen THL:n Sotkanet-tietokannan julkista dataa. Tutkimuksen keskeiset löydökset ovat:

### Paras malli: Ridge-regressio

Ridge-regressio osoittautui parhaaksi malliksi saavuttaen selitysasteen R² = 0.987 ja RMSE-arvon 0.023 aikasarjaristvalidoinnissa. Tulos on merkittävä, sillä yksinkertainen lineaarinen malli ylitti monimutkaisemmat vaihtoehdot kuten gradient boosting -mallit ja neuroverkot. L2-regularisaatio osoittautui kriittiseksi tekijäksi ylioppimisen estämisessä.

### Tilastollinen merkitsevyys

Friedman-testin tulos (χ² = 34.4, p < 0.001) osoitti, että mallien suorituskykyerot ovat tilastollisesti erittäin merkitseviä. Ridge-malli sijoittui ensimmäiseksi neljässä viidestä CV-foldista.

### Tärkeimmät selittäjät

SHAP-analyysi paljasti, että historiallinen palvelukäyttö (3 vuoden liukuva keskiarvo) on ylivoimaisesti tärkein selittäjä. Seuraavaksi merkitseviä olivat vuosimuutos, huoltosuhde ja kuolleisuus. Tämä osoittaa, että palvelutarve on luonteeltaan jatkuvaa ja ennustettavissa aiemman käytön perusteella.

### Alueelliset erot

Ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä. Itä- ja Pohjois-Suomen alueet (Pohjois-Karjala, Kainuu, Etelä-Savo) näyttävät korkeimpia kasvuennusteita (+7–8 %), kun taas Etelä-Suomen alueet (Helsinki, Varsinais-Suomi) pysyvät vakaampina (+3–4 %).

## 6.2 Tulosten tulkinta

### 6.2.1 Ridge-regressio parhaana mallina

Ridge-regression menestys selittyy kahdella tekijällä:

**Occamin partaveitsi**: Yksinkertaisin malli selitti aineiston parhaiten. Tämä viittaa siihen, että ESH-palveluiden käyttö seuraa verrattain lineaarisia trendejä ja riippuvuuksia. Monimutkaisemmat mallit (gradient boosting, neuroverkot) eivät tuoneet lisäarvoa, vaan päinvastoin kärsivät ylioppimisesta.

**Regularisaation merkitys**: L2-regularisaatio oli kriittinen tekijä. Ilman regularisaatiota malli olisi herkempi poikkeaville havainnoille ja multikollineaarisuudelle.

### 6.2.2 Gradient boosting -mallien ylioppiminen

XGBoost, LightGBM ja Random Forest saavuttivat tyydyttävän suorituskyvyn (R² 0.72–0.83), mutta jäivät merkittävästi Ridge-mallista. Tämä johtuu pienestä datamäärästä (3713 havaintoa), aikasarjaluonteesta ja hyperparametrien optimoinnin puutteesta.

### 6.2.3 LSTM ja Prophet epäonnistuminen

Syväoppimismalli (LSTM) saavutti negatiivisen R²-arvon ja Facebook Prophet ei konvergoinut lainkaan. LSTM vaatii tyypillisesti tuhansia havaintoja per aikasarja, ja Prophet on optimoitu päivittäis- ja viikkodatalle, ei vuosidatalle.

### 6.2.4 SHAP-tulosten merkitys

SHAP-analyysi paljasti, että historiallinen palvelukäyttö on ylivoimaisesti tärkein selittäjä. Tämä on linjassa palvelutarpeen jatkuvuuden kanssa: terveysongelmat ovat luonteeltaan kroonisia ja hitaasti muuttuvia. Huoltosuhteen ja kuolleisuuden merkitsevyys tukee demografisen siirtymän teoriaa.

## 6.3 Vertailu aiempaan tutkimukseen

### 6.3.1 Suomalaiset tutkimukset

Korhonen ym. (2022) käyttivät ARIMA-malleja perusterveydenhuollon ennustamiseen ja saavuttivat R²-arvon 0.89. Tämän tutkimuksen parempi tulos (R² 0.987) selittyy laajemmalla piirrevalikoimalla, Ridge-regularisaation käytöllä ja alueellisen panelidatan hyödyntämisellä.

Virtanen (2023) tutki hyvinvointialueiden palvelutarvetta ja havaitsi sairastavuusindeksin olevan keskeisin selittäjä. Tämä tutkimus vahvistaa havainnon, mutta osoittaa, että historiallinen käyttö on vieläkin vahvempi selittäjä.

### 6.3.2 Metodologinen kontribuutio

Tämä tutkimus täydentää aiempaa kirjallisuutta kolmella tavalla: ensimmäinen suomalainen tutkimus, joka käyttää aikasarjaristvalidointia ESH-ennustamisessa, systemaattinen piirreanalyysi SHAP-menetelmällä sekä laaja mallivertailu (10 mallia) samalla aineistolla.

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

Tutkimus osoittaa, että erikoissairaanhoidon palvelutarvetta voidaan ennustaa luotettavasti koneoppimismenetelmillä. Keskeisin havainto on, että yksinkertainen, tulkittava malli (Ridge-regressio) riittää erinomaiseen ennustetarkkuuteen. Monimutkaisemmat mallit eivät tuo lisäarvoa, kun data on rajallista.

Hyvinvointialueiden päättäjille tulokset tarjoavat työkalun resurssien suunnitteluun. Julkisesti saatavilla oleva data yhdistettynä avoimiin menetelmiin mahdollistaa läpinäkyvän ja toistettavan päätöksenteon tuen.
