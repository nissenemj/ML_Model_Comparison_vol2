# 7. YHTEENVETO

## 7.1 Tutkimuksen päälöydökset

Tässä opinnäytetyössä kehitettiin ja vertailtiin koneoppimismalleja erikoissairaanhoidon palvelutarpeen ennustamiseen käyttäen THL:n Sotkanet-tietokannan julkista dataa. Tutkimuksen keskeiset löydökset ovat:

### Paras malli: Ridge-regressio

Ridge-regressio osoittautui parhaaksi malliksi saavuttaen selitysasteen R² = 0.987 ja RMSE-arvon 0.023 aikasarjaristvalidoinnissa. Tulos on merkittävä, sillä yksinkertainen lineaarinen malli ylitti monimutkaisemmat vaihtoehdot kuten gradient boosting -mallit ja neuroverkot. L2-regularisaatio osoittautui kriittiseksi tekijäksi ylioppimisen estämisessä.

### Tilastollinen merkitsevyys

Friedman-testin tulos (χ² = 34.4, p < 0.001) osoitti, että mallien suorituskykyerot ovat tilastollisesti erittäin merkitseviä. Ridge-malli sijoittui ensimmäiseksi neljässä viidestä CV-foldista.

### Tärkeimmät selittäjät

SHAP-analyysi paljasti, että historiallinen palvelukäyttö (3 vuoden liukuva keskiarvo) on ylivoimaisesti tärkein selittäjä. Seuraavaksi merkitseviä olivat vuosimuutos, huoltosuhde ja kuolleisuus. Tämä osoittaa, että palvelutarve on luonteeltaan jatkuvaa ja ennustettavissa aiemman käytön perusteella.

### Alueelliset erot

Ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä. Itä- ja Pohjois-Suomen alueet (Pohjois-Karjala, Kainuu, Etelä-Savo) näyttävät korkeimpia kasvuennusteita (+7–8%), kun taas Etelä-Suomen alueet (Helsinki, Varsinais-Suomi) pysyvät vakaampina (+3–4%).

## 7.2 Tutkimuskysymysten vastaukset

**1. Mitkä koneoppimismallit soveltuvat parhaiten ESH-palvelutarpeen ennustamiseen?**

Ridge-regressio ja SARIMAX soveltuvat parhaiten. Monimutkaisemmat mallit (XGBoost, LSTM) kärsivät ylioppimisesta pienen datamäärän vuoksi.

**2. Mitkä tekijät selittävät alueellisia eroja?**

Historiallinen käyttötaso, vuosimuutos, huoltosuhde ja kuolleisuus. Väestörakenne ja sairastavuus ovat merkitseviä mutta hitaasti muuttuvia.

**3. Miten palvelutarvetta voidaan ennustaa 1–3 vuoden aikajänteellä?**

Ridge-malli tuottaa luotettavia aluekohtaisia ennusteita 1–3 vuoden horisontilla. Ennusteet mahdollistavat resurssien ennakoivan suunnittelun.

## 7.3 Käytännön merkitys

Tutkimustuloksilla on välitöntä käytännön merkitystä hyvinvointialueiden päätöksenteolle:

1. **Resurssiennakointi**: Malli mahdollistaa 1–3 vuoden ennustehorisontin henkilöstö- ja kapasiteettisuunnitteluun

2. **Rahoituksen kohdentaminen**: Alueelliset ennusteet tukevat valtion rahoitusmallin tarkentamista

3. **Palveluverkon suunnittelu**: Kriittisten alueiden tunnistaminen mahdollistaa ennaltaehkäisevien toimien kohdentamisen

4. **Avoin menetelmä**: Julkisesti saatavilla oleva data ja menetelmät mahdollistavat tulosten toistamisen ja jatkokehityksen

## 7.4 Rajoitukset ja jatkotutkimus

Tutkimuksen keskeisiä rajoituksia ovat aggregaatiotason aiheuttama ecological fallacy, COVID-19-pandemian vaikutus aikasarjaan ja hyvinvointialueuudistuksen aiheuttama rakennemuutos datassa.

Jatkotutkimuksessa tulisi:
- Validoida ennusteet toteutuneita vuosia 2024–2026 vasten
- Laajentaa malli muihin palveluihin (PTH, sosiaalipalvelut)
- Kehittää reaaliaikainen ennustejärjestelmä kuukausidatalle

## 7.5 Loppupäätelmä

Tutkimus osoittaa, että erikoissairaanhoidon palvelutarvetta voidaan ennustaa luotettavasti koneoppimismenetelmillä. Keskeisin havainto on, että yksinkertainen, tulkittava malli (Ridge-regressio) riittää erinomaiseen ennustetarkkuuteen. Monimutkaisemmat mallit eivät tuo lisäarvoa, kun data on rajallista.

Hyvinvointialueiden päättäjille tulokset tarjoavat työkalun resurssien suunnitteluun. Julkisesti saatavilla oleva data yhdistettynä avoimiin menetelmiin mahdollistaa läpinäkyvän ja toistettavan päätöksenteon tuen.

---

**Avainsanat**: erikoissairaanhoito, palvelutarve, koneoppiminen, Ridge-regressio, SHAP, hyvinvointialueet, Sotkanet
