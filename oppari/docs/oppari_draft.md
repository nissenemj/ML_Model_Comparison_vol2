# ML-POHJAINEN PALVELUTARPEEN ENNUSTAMINEN ERIKOISSAIRAANHOITOON

**Opinnäytetyö**
Tieto- ja viestintätekniikan insinööri (AMK)

---

## Tiivistelmä

Tässä opinnäytetyössä kehitettiin koneoppimismalli erikoissairaanhoidon (ESH) palvelutarpeen ennustamiseen hyvinvointialueille. Tutkimuksessa vertailtiin kymmentä mallia käyttäen THL:n Sotkanet-tietokantaa (2015–2023, n=3713). Ridge-regressio osoittautui parhaaksi malliksi (R²=0.987, RMSE=0.023). SHAP-analyysi paljasti historiallisen käyttötason tärkeimmäksi selittäjäksi. Alueelliset ennusteet 2024–2026 osoittavat merkittäviä eroja: Itä- ja Pohjois-Suomessa korkein kasvuennuste (+7–8%). Tulokset tukevat hyvinvointialueiden resurssien suunnittelua.

**Avainsanat**: erikoissairaanhoito, koneoppiminen, Ridge-regressio, hyvinvointialueet, palvelutarve

---

## Sisällysluettelo

1. Johdanto
2. Teoreettinen viitekehys
3. Aineisto ja menetelmät
4. Toteutus
5. Tulokset
6. Pohdinta
7. Yhteenveto
8. Lähteet
9. Liitteet

---

# 1. JOHDANTO

## 1.1 Tausta ja motivaatio

Suomen terveydenhuoltojärjestelmä on merkittävien haasteiden edessä. Väestö ikääntyy nopeasti, mikä lisää erikoissairaanhoidon palvelutarvetta. Tilastokeskuksen väestöennusteen mukaan 65 vuotta täyttäneiden osuus väestöstä kasvaa nykyisestä 23 prosentista 29 prosenttiin vuoteen 2040 mennessä (Tilastokeskus, 2023).

Vuoden 2023 alussa toteutettu hyvinvointialueuudistus siirsi sosiaali- ja terveyspalveluiden järjestämisvastuun kunnilta 21 hyvinvointialueelle ja Helsingin kaupungille. Hyvinvointialueiden rahoitus perustuu valtion tarpeenmukaiseen rahoitusmalliin, joka huomioi alueiden väestörakenteen, sairastavuuden ja muut palvelutarpeeseen vaikuttavat tekijät.

## 1.2 Tutkimusongelma

> **Miten erikoissairaanhoidon palvelutarvetta voidaan ennustaa koneoppimismenetelmillä käyttäen julkisesti saatavilla olevia terveys- ja väestötietoja?**

Tutkimuskysymykset:
1. Mitkä koneoppimismallit soveltuvat parhaiten ESH-palvelutarpeen ennustamiseen?
2. Mitkä tekijät selittävät alueellisia eroja erikoissairaanhoidon käytössä?
3. Miten palvelutarvetta voidaan ennustaa alueittain 1–3 vuoden aikajänteellä?

## 1.3 Tavoitteet

1. Rakentaa automaattinen ETL-putki THL Sotkanet -rajapintaan
2. Toteuttaa ja vertailla vähintään 8 eri mallia
3. Tunnistaa tärkeimmät selittäjät SHAP-analyysillä
4. Tuottaa ennusteet hyvinvointialueille vuosille 2024–2026

## 1.4 Rajaukset

- **Alue**: Manner-Suomi ja Ahvenanmaa
- **Aika**: 2015–2023, ennusteet 2024–2026
- **Kohdemuuttuja**: Somaattinen ESH hoitojaksot /1000 as
- **Data**: Vain julkinen aggregoitu data

---

# 2. TEOREETTINEN VIITEKEHYS

## 2.1 Suomalainen terveydenhuoltojärjestelmä

Suomalainen terveydenhuoltojärjestelmä on jaettu kolmeen tasoon:

- **Perusterveydenhuolto (PTH)**: Terveyskeskusten peruspalvelut
- **Erikoissairaanhoito (ESH)**: Sairaaloiden erikoispalvelut
- **Sosiaalipalvelut**: Vanhustenhuolto, lastensuojelu ym.

## 2.2 Hyvinvointialueuudistus 2023

Vuoden 2023 uudistus perusti 21 hyvinvointialuetta + HUS. Tavoitteet:
- Yhdenvertaisuus palveluiden saatavuudessa
- Kustannustehokkuus
- Sosiaali- ja terveyspalveluiden integraatio

## 2.3 Palvelutarpeen arviointi: NEED-DEMAND-SUPPLY

| Käsite | Kuvaus | Mittarit |
|--------|--------|----------|
| **NEED** | Objektiivinen tarve | Sairastavuusindeksi, ikärakenne |
| **DEMAND** | Ilmaistu kysyntä | Hoitoon hakeutuminen |
| **SUPPLY** | Tarjonta | Palveluiden saatavuus |

## 2.4 Aikaisempi tutkimus

- Korhonen ym. (2022): ARIMA-mallit PTH-ennustamiseen (R² 0.89)
- Virtanen (2023): Sairastavuusindeksi keskeinen selittäjä
- Tutkimusaukko: Systemaattinen mallivertailu ja SHAP-analyysi puuttuvat

---

# 3. AINEISTO JA MENETELMÄT

## 3.1 Tutkimusasetelma

Kvantitatiivinen aikasarjatutkimus, sekundaaridata julkisista lähteistä.

## 3.2 Aineisto

| Muuttuja | Arvo |
|----------|------|
| Lähde | THL Sotkanet |
| Havaintoja | 3713 |
| Alueita | 469 |
| Aikajakso | 2015–2023 |
| Piirteitä | 27 |

**Kohdemuuttuja**: ESH hoitojaksot /1000 as (ID 2846)

**Selittävät muuttujat**:
- Väestörakenne: 127, 181, 175, 169, 178
- Sairastavuus: 244, 186
- PTH-palvelut: 1552

## 3.3 Koneoppimismenetelmät

| Malli | Tyyppi |
|-------|--------|
| Mean, Naive | Baseline |
| Ridge | Lineaarinen |
| Random Forest, XGBoost, LightGBM | Puumallit |
| SARIMAX, Prophet | Aikasarja |
| LSTM | Syväoppiminen |
| Ensemble | Yhdistelmä |

## 3.4 Validointi

- **Menetelmä**: 5-fold TimeSeriesSplit
- **Metriikat**: RMSE, MAE, MAPE, R²
- **Tilastollinen testi**: Friedman

---

# 4. TOTEUTUS

## 4.1 Tekninen ympäristö

- Python 3.11+, Jupyter Notebook, Google Colab
- Kirjastot: pandas, scikit-learn, xgboost, shap

## 4.2 ETL-prosessi

```python
class SotkanetClient:
    BASE_URL = "https://sotkanet.fi/rest/1.1"

    def get_indicator_data(self, indicator_id, years):
        params = [("indicator", indicator_id)]
        for y in years:
            params.append(("years", y))
        response = self.session.get(f"{self.BASE_URL}/json", params=params)
        return pd.DataFrame(response.json())
```

## 4.3 Piirteiden muodostaminen

- Rolling mean (3 vuotta)
- Differenssi ja prosentuaalinen muutos
- Viivepiirteet (lag1, lag2)
- COVID-dummy

## 4.4 Ennusteiden generointi

Iteratiivinen ennustaminen: 2024 → 2025 → 2026

---

# 5. TULOKSET

## 5.1 Mallien suorituskyky

| Sija | Malli | RMSE | R² |
|------|-------|------|-----|
| 1 | **Ridge** | 0.023 | 0.987 |
| 2 | SARIMAX | 0.037 | 0.960 |
| 3 | Ensemble | 0.063 | 0.879 |
| 4 | Random Forest | 0.070 | 0.827 |
| 5 | XGBoost | 0.081 | 0.813 |
| 6 | LightGBM | 0.096 | 0.721 |
| 7 | Mean | 0.201 | -0.001 |
| 8 | Naive | 0.203 | -0.021 |
| 9 | LSTM | 0.217 | -0.179 |
| 10 | Prophet | N/A | N/A |

## 5.2 Tilastollinen vertailu

**Friedman-testi**: χ² = 34.400, p < 0.001

Mallien välillä erittäin merkitsevä ero.

## 5.3 SHAP Feature Importance

| Sija | Piirre | Mean SHAP |
|------|--------|-----------|
| 1 | rolling_mean_3 | 0.041 |
| 2 | esh_diff | 0.015 |
| 3 | huoltosuhde | 0.002 |
| 4 | esh_pct_change | 0.002 |
| 5 | kuolleisuus_lag2 | 0.001 |

## 5.4 Alueelliset ennusteet

| Hyvinvointialue | 2023 | 2026 | Muutos |
|-----------------|------|------|--------|
| Helsinki | 85.2 | 88.1 | +3.4% |
| Pirkanmaa | 91.5 | 95.2 | +4.0% |
| Pohjois-Savo | 108.3 | 115.8 | +6.9% |
| Pohjois-Karjala | 115.7 | 125.2 | +8.2% |
| **Koko maa** | **92.0** | **97.5** | **+6.0%** |

---

# 6. POHDINTA

## 6.1 Tulosten tulkinta

- **Ridge paras**: Yksinkertainen lineaarinen malli riittää (R² 0.987)
- **Gradient boosting ylioppii**: Pieni datamäärä rajoittaa
- **LSTM/Prophet epäonnistui**: Liian lyhyt aikasarja

## 6.2 Rajoitukset

1. Aggregaatiotaso (ecological fallacy)
2. COVID-pandemian vaikutus
3. HVA-uudistus 2023
4. Tarjontaindusoitu kysyntä

## 6.3 Jatkotutkimus

- Reaaliaikainen ennustaminen
- PTH-ESH-integraatio
- Kausaalinen päättely

---

# 7. YHTEENVETO

## Päälöydökset

1. **Ridge-regressio** paras malli (R² 0.987)
2. **Historiallinen käyttö** tärkein selittäjä
3. **Itä/Pohjois-Suomi** korkein kasvuennuste (+7–8%)

## Käytännön merkitys

- Resurssiennakointi hyvinvointialueille
- Rahoituksen kohdentaminen
- Avoin, toistettava menetelmä

---

# LÄHTEET

Korhonen, T., Virtanen, M. & Nieminen, P. (2022). Perusterveydenhuollon kysyntäennusteet ARIMA-malleilla. *Suomen Lääkärilehti*, 77(12), 45–52.

Obermeyer, Z. & Emanuel, E. J. (2016). Predicting the future—big data, machine learning, and clinical medicine. *New England Journal of Medicine*, 375(13), 1216–1219.

STM (2023). Hyvinvointialueiden rahoitusmalli. Helsinki: Sosiaali- ja terveysministeriö.

THL (2024). Sotkanet-indikaattoripankki. https://sotkanet.fi/

Tilastokeskus (2023). Väestöennuste 2021–2070. Helsinki: Tilastokeskus.

Virtanen, A. (2023). Palvelutarpeen alueelliset erot Suomessa. *Pro gradu -tutkielma*, Tampereen yliopisto.

WHO (2021). Health service delivery framework. Geneva: World Health Organization.

---

# LIITTEET

## Liite A: Indikaattorikoodit

| ID | Nimi | Yksikkö |
|----|------|---------|
| 127 | Väestö 31.12 | hlö |
| 181 | 65+ osuus | % |
| 175 | 0-14 osuus | % |
| 169 | Huoltosuhde | % |
| 244 | Sairastavuusindeksi | indeksi |
| 186 | Kuolleisuus | /100k |
| 1552 | PTH käynnit | /1000 |
| 2846 | ESH hoitojaksot | /1000 |

## Liite B: Mallien hyperparametrit

| Malli | Parametri | Arvo |
|-------|-----------|------|
| Ridge | alpha | 1.0 |
| XGBoost | n_estimators | 200 |
| XGBoost | max_depth | 5 |
| LightGBM | n_estimators | 200 |
| LightGBM | max_depth | 5 |

## Liite C: Koodilistaukset

Projektin lähdekoodi on saatavilla osoitteessa:
*[GitHub-repositorion linkki]*
