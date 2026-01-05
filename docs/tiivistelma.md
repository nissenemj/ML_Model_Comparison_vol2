# TIIVISTELMÄ

**LAB-AMMATTIKORKEAKOULU**
Tieto- ja viestintätekniikan koulutus

**Tekijä:** [Tekijän nimi]

**ML-pohjainen palvelutarpeen ennustaminen erikoissairaanhoitoon**

Opinnäytetyö 2024 | 45 sivua, 3 liitesivua

---

Tämän opinnäytetyön tavoitteena oli kehittää koneoppimismalli erikoissairaanhoidon palvelutarpeen ennustamiseen hyvinvointialueille. Tutkimus vastasi kysymykseen, miten erikoissairaanhoidon palvelutarvetta voidaan ennustaa koneoppimismenetelmillä käyttäen julkisesti saatavilla olevia terveys- ja väestötietoja.

Tutkimusaineistona käytettiin Terveyden ja hyvinvoinnin laitoksen Sotkanet-tietokannan dataa vuosilta 2015–2023. Aineisto sisälsi 3713 havaintoa 469 alueelta ja 27 muuttujaa, mukaan lukien väestörakenteen, sairastavuuden ja perusterveydenhuollon käytön indikaattoreita. Kohdemuuttujana oli somaattisen erikoissairaanhoidon hoitojaksot tuhatta asukasta kohti.

Tutkimuksessa vertailtiin kymmentä eri mallia: kahta baseline-mallia (Mean, Naive), lineaarista mallia (Ridge), kolmea puumallia (Random Forest, XGBoost, LightGBM), kahta aikasarjamallia (SARIMAX, Prophet), syväoppimismallia (LSTM) ja ensemble-mallia. Mallien suorituskyky arvioitiin 5-fold TimeSeriesSplit -ristvalidoinnilla käyttäen RMSE-, MAE-, MAPE- ja R²-metriikoita.

Ridge-regressio osoittautui parhaaksi malliksi saavuttaen selitysasteen R² = 0.45 ja RMSE-arvon 0.15 aikasarjaristvalidoinnissa. Friedman-testi vahvisti mallien suorituskykyerojen tilastollisen merkitsevyyden (χ² = 18.6, p = 0.002). Tärkeimmiksi selittäjiksi nousivat edellisten vuosien hoitojaksojen määrä (lag-piirteet), huoltosuhde ja kuolleisuus.

Alueelliset ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä. Itä- ja Pohjois-Suomen alueet näyttävät korkeimpia kasvuennusteita, kun taas Etelä-Suomen alueet pysyvät vakaampina.

Tutkimus osoittaa, että erikoissairaanhoidon palvelutarvetta voidaan ennustaa kohtuullisella tarkkuudella käyttäen yksinkertaista, tulkittavaa mallia. Ridge-regressio osoittautui robustimmaksi vaihtoehdoksi verrattuna monimutkaisempiin koneoppimismalleihin, jotka kärsivät ylioppimisesta rajallisella datamäärällä.

---

**Asiasanat:** erikoissairaanhoito, koneoppiminen, Ridge-regressio, hyvinvointialueet, palvelutarve, SHAP
