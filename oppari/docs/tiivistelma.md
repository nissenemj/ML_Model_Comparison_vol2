# TIIVISTELMÄ

**LAB-AMMATTIKORKEAKOULU**
Tieto- ja viestintätekniikan koulutus

**Tekijä:** Mette Nissen

**ML-pohjainen palvelutarpeen ennustaminen erikoissairaanhoitoon**

Opinnäytetyö 2024 | 45 sivua, 3 liitesivua

---

Tämän opinnäytetyön tavoitteena oli kehittää koneoppimismalli erikoissairaanhoidon palvelutarpeen ennustamiseen hyvinvointialueille. Tutkimus vastasi kysymykseen, miten erikoissairaanhoidon palvelutarvetta voidaan ennustaa koneoppimismenetelmillä käyttäen julkisesti saatavilla olevia terveys- ja väestötietoja.

Tutkimusaineistona käytettiin Terveyden ja hyvinvoinnin laitoksen Sotkanet-tietokannan dataa vuosilta 2015–2023. Aineisto rajattiin kuntatasolle (398 kuntaa), jolloin saatiin 3149 havaintoa ja 27 muuttujaa sisältäen väestörakenteen, sairastavuuden ja perusterveydenhuollon käytön indikaattoreita. Kohdemuuttujana oli somaattisen erikoissairaanhoidon vuodeosastohoitojaksot tuhatta asukasta kohti (Sotkanet ID 1257).

Tutkimuksessa vertailtiin yhdeksää eri mallia: kahta baseline-mallia (Mean, Regional Naive), lineaarista mallia (Ridge), neljää puumallia (Random Forest, XGBoost, LightGBM), SARIMAX-aikasarjamallia ja LSTM-syväoppimismallia. Mallien suorituskyky arvioitiin vuositason panel-aikasarjaristvalidoinnilla (5-fold) käyttäen RMSE-, MAE- ja R²-metriikoita.

Tutkimuksen mielenkiintoisin havainto oli, että yksinkertaisin malli suoriutui parhaiten. Ridge-regressio pelkällä viivepiirteellä (Lag1) saavutti selitysasteen R² = 0.50, voittaen monimutkaisemmat mallit kuten LSTM:n (R² = 0.43) ja Random Forestin (R² = 0.42). Tulos korostaa Occamin partaveitsen periaatetta: yksinkertaisin selitys on usein paras. Validointi vahvistettiin global shuffle -placebolla (R² ≈ 0), joka osoitti, ettei mallissa ole datavuotoa.

Alueelliset ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä, vaihdellen Ahvenanmaan -16.5 %:sta Itä-Uusimaan +29.9 %:iin.

Tutkimus osoittaa, että erikoissairaanhoidon palvelukäyttöä voidaan ennustaa kohtuullisella tarkkuudella. Luotettavaan ennakointiin ei tarvita raskaita tekoälyjärjestelmiä – laadukas historiadata ja robusti tilastollinen perusmalli riittävät.

---

**Asiasanat:** erikoissairaanhoito, koneoppiminen, Ridge-regressio, parsimonisuus, hyvinvointialueet, palvelutarve
