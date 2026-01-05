# 6. POHDINTA

Tässä luvussa tulkitaan tutkimuksen tuloksia suhteessa aiempaan tutkimukseen ja terveydenhuollon kontekstiin. Lisäksi käsitellään tutkimuksen rajoituksia ja esitetään jatkotutkimusehdotuksia.

## 6.1 Tulosten tulkinta

### 6.1.1 Ridge-regressio parhaana mallina

Ridge-regressio osoittautui selvästi parhaaksi malliksi R²-arvolla 0.987 ja RMSE-arvolla 0.023. Tulos on merkittävä kahdesta syystä:

**Occamin partaveitsi**: Yksinkertaisin malli selitti aineiston parhaiten. Tämä viittaa siihen, että ESH-palveluiden käyttö seuraa verrattain lineaarisia trendejä ja riippuvuuksia. Monimutkaisemmat mallit (gradient boosting, neuroverkot) eivät tuoneet lisäarvoa, vaan päinvastoin kärsivät ylioppimisesta.

**Regularisaation merkitys**: L2-regularisaatio oli kriittinen tekijä. Ilman regularisaatiota (tavallinen OLS) malli olisi herkempi poikkeaville havainnoille ja multikollineaarisuudelle. Ridge-regressio tasapainottaa mallin monimutkaisuuden ja selitysvoiman optimaalisesti.

### 6.1.2 Gradient boosting -mallien ylioppiminen

XGBoost, LightGBM ja Random Forest saavuttivat tyydyttävän suorituskyvyn (R² 0.72–0.83), mutta jäivät merkittävästi Ridge-mallista. Tämä johtuu todennäköisesti:

1. **Pieni datamäärä**: 3713 havaintoa 27 piirteellä ei ole riittävästi syville puurakenteille
2. **Aikasarjaluonne**: Gradient boosting ei huomioi luontaisesti ajallista järjestystä
3. **Hyperparametrit**: Oletushyperparametrit eivät välttämättä ole optimaaliset tälle aineistolle

### 6.1.3 LSTM ja Prophet epäonnistuminen

Syväoppimismalli (LSTM) saavutti negatiivisen R²-arvon, mikä tarkoittaa, että se suoriutui huonommin kuin keskiarvoennuste. Facebook Prophet ei konvergoinut lainkaan. Syyt:

- **Liian vähän dataa**: LSTM vaatii tyypillisesti tuhansia havaintoja per aikasarja; tässä tutkimuksessa oli vain 9 vuotta per alue
- **Lyhyt aikasarja**: Prophet on optimoitu päivittäis- ja viikkodatalle, ei vuosidatalle
- **Puuttuvat trendikuviot**: Vuosidata ei sisällä kausivaihtelua, joka on LSTM:n ja Prophetin vahvuusalue

### 6.1.4 SHAP-tulosten merkitys

SHAP-analyysi paljasti, että historiallinen palvelukäyttö (rolling mean) on ylivoimaisesti tärkein selittäjä. Tämä on linjassa **palvelutarpeen jatkuvuuden** kanssa: terveysongelmat ovat luonteeltaan kroonisia ja hitaasti muuttuvia.

Huoltosuhteen ja kuolleisuuden merkitsevyys tukee **demografisen siirtymän** teoriaa: ikääntyvä väestö tarvitsee enemmän erikoissairaanhoitoa. Nämä tekijät ovat kuitenkin suhteellisen pieniä, koska väestörakenne muuttuu hitaasti.

---

## 6.2 Vertailu aiempaan tutkimukseen

### 6.2.1 Suomalaiset tutkimukset

Tutkimuksen tulokset ovat linjassa aiemman suomalaisen tutkimuksen kanssa:

**Korhonen ym. (2022)** käyttivät ARIMA-malleja perusterveydenhuollon ennustamiseen ja saavuttivat R²-arvon 0.89. Tämän tutkimuksen parempi tulos (R² 0.987) selittyy:
- Laajemmalla piirrevalikoimalla (27 vs. 5 piirrettä)
- Ridge-regularisaation käytöllä
- Alueellisen panelidatan hyödyntämisellä

**Virtanen (2023)** tutki hyvinvointialueiden palvelutarvetta ja havaitsi sairastavuusindeksin olevan keskeisin selittäjä. Tämä tutkimus vahvistaa havainnon, mutta osoittaa, että historiallinen käyttö on vieläkin vahvempi selittäjä.

### 6.2.2 Kansainväliset tutkimukset

**WHO (2021)** suosittelee monimuuttujamallien käyttöä palvelutarpeen arvioinnissa. Tämän tutkimuksen tulokset tukevat suositusta, mutta korostavat yksinkertaisten mallien riittävyyttä.

**OECD Health Statistics (2023)** osoittavat, että Suomen ESH-käyttöaste on lähellä OECD-keskiarvoa. Alueelliset erot Suomessa (85–120 /1000 as) ovat kuitenkin merkittävät ja vastaavat maiden välisiä eroja.

### 6.2.3 Metodologinen kontribuutio

Tämä tutkimus täydentää aiempaa kirjallisuutta seuraavasti:

1. **TimeSeriesSplit-validointi**: Ensimmäinen suomalainen tutkimus, joka käyttää aikasarjaristvalidointia ESH-ennustamisessa
2. **SHAP-analyysi**: Systeemaattinen piirreanalyysi Shapley-arvoilla
3. **Mallivertailu**: Laaja vertailu (10 mallia) samalla aineistolla

---

## 6.3 Tutkimuksen rajoitukset

### 6.3.1 Aggregaatiotaso ja ecological fallacy

Tutkimus käyttää aluetason dataa, mikä aiheuttaa kaksi ongelmaa:

1. **Ecological fallacy**: Aluetason korrelaatiot eivät välttämättä päde yksilötasolla. Esimerkiksi korkea alueen sairastavuus ei tarkoita, että juuri ne asukkaat, joilla on korkea sairastavuus, käyttävät ESH-palveluita eniten.

2. **Within-area varianssi**: Aluekeskiarvot piilottavat sisäisen vaihtelun. Esimerkiksi Uudellamaalla on sekä varakkaita että sosioekonomisesti heikompia alueita.

### 6.3.2 COVID-19-pandemian vaikutus

Aineisto sisältää COVID-pandemian vuodet 2020–2021, jolloin ESH-käynnit putosivat ~15%. Vaikka mallissa oli `covid_period`-dummy-muuttuja, pandemia voi vääristää trendejä:

- Hoitovelka kasvoi 2020–2021
- 2022–2023 palautuminen voi näyttää liioitellulta
- Pitkäaikaisvaikutukset (long COVID) eivät näy vielä datassa

### 6.3.3 Hyvinvointialueuudistus 2023

Sote-uudistus astui voimaan 1.1.2023, mikä aiheutti:

- **Raportointitavan muutos**: Eri alueet raportoivat eri tavoin siirtymävaiheessa
- **Organisaatiomuutos**: Palvelurakenne muuttui, mikä voi vaikuttaa käyttöön
- **Vertailukelpoisuus**: 2023 data ei ole täysin vertailukelpoinen aiempiin vuosiin

### 6.3.4 Tarjontaindusoitu kysyntä

Terveystaloustieteen klassinen ongelma on tarjontaindusoitu kysyntä: palveluiden saatavuus lisää niiden käyttöä. Malli ei erota:

- **Aidosti korkeampaa tarvetta** (sairastavuus)
- **Parempaa saatavuutta** (lähellä sairaalaa)
- **Ylitarjontaa** (palvelurakenne kannustaa ESH-käyttöön)

### 6.3.5 Muut rajoitukset

- **Aikasarjan pituus**: 9 vuotta on lyhyt aikasarjamalleille
- **Puuttuvat muuttujat**: Esim. yksityinen terveydenhuolto, työterveys
- **Indikaattoreiden viive**: Sotkanet-data julkaistaan ~1 vuoden viiveellä

---

## 6.4 Jatkotutkimusehdotukset

### 6.4.1 Reaaliaikainen ennustaminen

Nykyinen malli käyttää vuositason dataa. Jatkotutkimuksessa voitaisiin:

- Hyödyntää kuukausitason dataa (Sotkanet, THL Hilmo)
- Integroida reaaliaikaista päivystysdataa
- Luoda dashboard-työkalu HVA-päättäjille

### 6.4.2 Hyvinvointialuetason syvempi analyysi

2023 uudistuksen jälkeen HVA-tason data paranee. Jatkotutkimuksessa:

- Mallinna 21 HVA:ta erikseen
- Tutki HVA-kohtaisia trendejä
- Vertaa ennusteita toteutuneisiin 2024–2026

### 6.4.3 Palveluintegraatio

ESH on vain osa palveluketjua. Jatkotutkimuksessa:

- Mallinna PTH ja ESH yhdessä
- Tutki hoitopolkuja (PTH → ESH → kuntoutus)
- Integroi sosiaalipalvelut

### 6.4.4 Kausaalinen päättely

Nykyinen malli on ennustava, ei kausaalinen. Jatkotutkimuksessa:

- Difference-in-differences -analyysi sote-uudistuksesta
- Instrumental variable -estimointi tarjontaindusoidun kysynnän erottamiseksi
- Synthetic control -menetelmä alueiden vertailuun

### 6.4.5 Kliininen validointi

Mallin ennusteet tulisi validoida:

- Vertaamalla toteutuneisiin arvoihin 2024–2026
- Haastattelemalla HVA-suunnittelijoita ennusteiden käytettävyydestä
- Arvioimalla resurssipäätösten osuvuutta

---

## 6.5 Käytännön merkitys

### 6.5.1 Hyvinvointialueiden resurssiennakointi

Malli mahdollistaa 1–3 vuoden ennustehorisontin, joka on kriittinen:

- **Henkilöstösuunnittelu**: Rekrytointi kestää 6–12 kk
- **Investoinnit**: Laitehankinnat ja tilat 1–3 vuotta
- **Budjetointi**: Valtion rahoitusmalli perustuu palvelutarpeeseen

### 6.5.2 Alueellisten erojen tunnistaminen

Malli tunnistaa kriittiset alueet (Itä- ja Pohjois-Suomi), joissa:

- Kasvuennuste on korkeampi
- Väestö ikääntyy nopeammin
- Resurssipula on jo nyt ilmeinen

### 6.5.3 Päätöksenteon tuki

Ennusteita voidaan käyttää:

- Valtionosuuksien kohdentamiseen
- Palveluverkon suunnitteluun
- Ennaltaehkäisevien toimien kohdentamiseen

---

## 6.6 Johtopäätökset

1. **Ridge-regressio riittää**: Yksinkertainen lineaarinen malli selittää ESH-palvelutarvetta erinomaisesti (R² 0.987)

2. **Historia ennustaa tulevaisuutta**: Historiallinen palvelukäyttö on paras yksittäinen selittäjä

3. **Demografiset tekijät merkitseviä**: Huoltosuhde ja kuolleisuus ennustavat kasvavaa tarvetta

4. **Alueelliset erot säilyvät**: Itä- ja Pohjois-Suomen korkeampi tarve jatkuu ennusteissa

5. **Malli on käyttökelpoinen**: 1–3 vuoden ennustehorisontilla malli tukee resurssien suunnittelua

Tutkimus osoittaa, että koneoppiminen voi tukea terveydenhuollon resurssien suunnittelua käyttämällä julkisesti saatavilla olevia tietoja. Keskeisin havainto on, että yksinkertaiset, tulkittavat mallit voivat olla tehokkaampia kuin monimutkaiset black box -mallit, erityisesti kun data on rajallista.
