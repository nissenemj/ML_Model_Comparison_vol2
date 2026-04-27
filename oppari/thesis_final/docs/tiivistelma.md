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

Lisäksi tunnistettiin neljä yllättävää muuttujaa, jotka paransivat ennustetarkkuutta: pitkäaikaistyöttömyys, koulutuksen ulkopuolelle jääneet nuoret, psykiatriset avohoitokäynnit ja lapsiperheiden osuus. Nämä muuttujat valittiin LASSO-, Boruta- ja Mutual Information -menetelmien konsensuksella sekä osittaiskorrelaatioanalyysilla Lag1-kontrollin jälkeen. Yllättävien muuttujien lisääminen paransi mallin selitysastetta R² = 0.498 → 0.510 (+2.4 %).

Alueelliset ennusteet vuosille 2024–2026 osoittavat merkittäviä eroja hyvinvointialueiden välillä. Ennusteet ovat suuntaa-antavia, sillä HVA-aggregointi perustuu osittaiseen kunta-mappaukseen (237/396 kuntaa, 60 % kattavuus).

Tutkimus osoittaa, että erikoissairaanhoidon palvelukäyttöä voidaan ennustaa kohtuullisella tarkkuudella vuositason aggregoidulla datalla (R² = 0.50). Luotettavaan ennakointiin ei tarvita raskaita tekoälyjärjestelmiä – laadukas historiadata ja robusti tilastollinen perusmalli riittävät.

---

**Asiasanat:** erikoissairaanhoito, koneoppiminen, Ridge-regressio, parsimonisuus, hyvinvointialueet, palvelutarve, piirrevalinta
