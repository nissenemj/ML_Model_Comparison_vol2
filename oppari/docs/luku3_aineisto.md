# 3. AINEISTO JA MENETELMÄT

Tässä luvussa kuvataan tutkimuksen empiirinen toteutus. Ensin esitellään tutkimusasetelma ja käytetty aineisto, jonka jälkeen käydään läpi koneoppimismenetelmät, piirteiden muodostaminen ja validointiprotokolla.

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

Kohdemuuttujaksi valittiin **somaattisen erikoissairaanhoidon hoitojaksot tuhatta asukasta kohti** (Sotkanet ID 2846). Tämä mittari:

- Kuvaa ESH-palveluiden kokonaiskysyntää
- Sisältää kaikki somaattiset hoitojaksot (ei psykiatriaa)
- On vakiintunut palvelutarpeen indikaattori
- Päivittyy vuosittain luotettavasti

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
| Havaintoja | 3713 |
| Alueita | 469 (kunnat, HVA:t) |
| Aikajakso | 2015–2023 (9 vuotta) |
| Alkuperäisiä piirteitä | 21 |
| Johdettuja piirteitä | 6 |
| Yhteensä piirteitä | 27 |

Aikasarja alkaa vuodesta 2015, koska sairastavuusindeksin uusi laskentamenetelmä otettiin käyttöön 2017 ja edeltävät vuodet 2015–2016 mahdollistavat viivepiirteiden laskennan.

## 3.3 Koneoppimismenetelmät

Tutkimuksessa vertailtiin kymmentä eri mallia, jotka edustavat eri malliperheiden vaihtoehtoja:

### 3.3.1 Baseline-mallit

**Mean Baseline**: Ennustaa testiaineistolle koulutusaineiston keskiarvon. Toimii vertailukohtana – hyvän mallin on ylitettävä tämä.

**Naive Baseline**: Ennustaa edellisen vuoden arvon. Aikasarjoille tyypillinen baseline, joka hyödyntää aikasarjan jatkuvuutta.

### 3.3.2 Lineaariset mallit

**Ridge Regression**: L2-regularisoitu lineaarinen regressio. Minimoi häviöfunktion:

$$\mathcal{L} = \sum_{i=1}^{n}(y_i - \hat{y}_i)^2 + \alpha \sum_{j=1}^{p}\beta_j^2$$

missä $\alpha$ on regularisaatioparametri. Regularisaatio estää ylioppimisen pienellä datamäärällä ja vähentää multikollineaarisuuden vaikutusta.

### 3.3.3 Päätöspuumallit

**Random Forest**: Satunnaismetsä, joka keskiarvoistaa usean päätöspuun ennusteet. Hyödyntää bootstrap-aggregointia (bagging) ja piirreotantaa puiden monipuolisuuden varmistamiseksi.

**Gradient Boosting (XGBoost)**: Gradientin tehostus, jossa puut koulutetaan peräkkäin korjaamaan edellisten virheitä. XGBoost on optimoitu toteutus, joka käyttää:
- Toisen asteen Taylor-approksimaatiota
- Regularisaatiota puun rakenteessa
- Rinnakkaislaskentaa

**LightGBM**: Microsoftin kehittämä gradient boosting -toteutus, joka käyttää historiogrammi-pohjaista jakoa ja kasvataa puita lehtitasolta (leaf-wise) toisin kuin XGBoost (level-wise).

### 3.3.4 Aikasarjamallit

**SARIMAX**: Seasonal AutoRegressive Integrated Moving Average with eXogenous variables. Yhdistää:
- AR(p): Autoregressiiviset termit
- I(d): Differensointi stationaarisuuden saavuttamiseksi
- MA(q): Liukuvan keskiarvon termit
- Kausikomponentti (P, D, Q, s)
- Ulkoiset selittäjät (exog)

**Facebook Prophet**: Additiivinen aikasarjamalli, joka mallintaa trendin, kausivaihtelun ja pyhäpäivävaikutukset erikseen. Suunniteltu erityisesti liiketoiminta-aikasarjoille.

### 3.3.5 Syväoppiminen

**LSTM (Long Short-Term Memory)**: Toistuva neuroverkko, joka käyttää porttimekanismeja pitkien riippuvuuksien oppimiseen aikasarjoissa. LSTM-solu sisältää:
- Unohdusportin (forget gate)
- Syöteportin (input gate)
- Tulosteportin (output gate)

### 3.3.6 Ensemble

**Keskiarvo-ensemble**: Yhdistää usean mallin ennusteet painottamattomalla keskiarvolla. Vähentää varianssia ja parantaa ennusteiden vakautta.

## 3.4 Piirteiden muodostaminen (Feature Engineering)

Alkuperäisistä indikaattoreista johdettiin lisäpiirteitä aikasarjamallinnuksen parantamiseksi:

### 3.4.1 Liukuva keskiarvo

```python
df['rolling_mean_3'] = df.groupby('region_id')['esh_hoitojaksot'].transform(
    lambda x: x.rolling(window=3, min_periods=1).mean()
)
```

Kolmen vuoden liukuva keskiarvo tasoittaa satunnaisvaihtelua ja kuvaa pitkän aikavälin trendiä.

### 3.4.2 Differenssi ja prosentuaalinen muutos

```python
df['esh_diff'] = df.groupby('region_id')['esh_hoitojaksot'].diff()
df['esh_pct_change'] = df.groupby('region_id')['esh_hoitojaksot'].pct_change()
```

Differenssi kuvaa absoluuttista muutosta edelliseen vuoteen, prosentuaalinen muutos suhteellista muutosta. Nämä kuvaavat trendin suuntaa ja voimakkuutta.

### 3.4.3 Viivepiirteet (Lag Features)

```python
for lag in [1, 2]:
    df[f'esh_lag{lag}'] = df.groupby('region_id')['esh_hoitojaksot'].shift(lag)
```

Viivepiirteet mahdollistavat mallin oppia aikasarjan autokorrelaatioista.

### 3.4.4 Aikapiirteet

```python
df['year_since_2017'] = df['year'] - 2017
df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
df['post_covid'] = (df['year'] >= 2022).astype(int)
```

COVID-dummy huomioi pandemian aiheuttaman poikkeaman aikasarjassa. Post-COVID kuvaa palautumisvaihetta.

## 3.5 Validointi

### 3.5.1 TimeSeriesSplit

Aikasarjaristvalidointi (TimeSeriesSplit) varmistaa, ettei tulevaisuuden dataa vuoda koulutusaineistoon:

```
Fold 1: Train [2015-2017] → Test [2018]
Fold 2: Train [2015-2018] → Test [2019]
Fold 3: Train [2015-2019] → Test [2020]
Fold 4: Train [2015-2020] → Test [2021]
Fold 5: Train [2015-2021] → Test [2022-2023]
```

Toisin kuin satunnaisessa ristvalidoinnissa, TimeSeriesSplit säilyttää aikajärjestyksen ja estää datavuodon.

### 3.5.2 Suorituskykymetriikat

**Taulukko 3.4.** Käytetyt metriikat

| Metriikka | Kaava | Tulkinta |
|-----------|-------|----------|
| **RMSE** | $\sqrt{\frac{1}{n}\sum(y_i-\hat{y}_i)^2}$ | Neliöllinen virhe, painottaa suuria virheitä |
| **MAE** | $\frac{1}{n}\sum|y_i-\hat{y}_i|$ | Absoluuttinen virhe, helpommin tulkittava |
| **MAPE** | $\frac{100}{n}\sum|\frac{y_i-\hat{y}_i}{y_i}|$ | Suhteellinen virhe prosentteina |
| **R²** | $1 - \frac{SS_{res}}{SS_{tot}}$ | Selitysaste, kuinka paljon mallilla selittyy |

### 3.5.3 Tilastollinen vertailu: Friedman-testi

Mallien suorituskykyerojen tilastollinen merkitsevyys testataan Friedman-testillä, joka on ei-parametrinen vastine toistettujen mittausten ANOVAlle:

$$\chi^2_F = \frac{12n}{k(k+1)}\left[\sum_{j=1}^{k}R_j^2 - \frac{k(k+1)^2}{4}\right]$$

missä $n$ on CV-foldien määrä, $k$ mallien määrä ja $R_j$ mallin $j$ sijoitusten summa.

Nollahypoteesi: Kaikki mallit suoriutuvat yhtä hyvin.
Hylkäysraja: p < 0.05

## 3.6 Mallin tulkinta: SHAP

Mallin tulkittavuus varmistetaan SHAP-analyysillä (SHapley Additive exPlanations), joka perustuu kooperatiivisen peliteorian Shapley-arvoihin:

$$\phi_j = \sum_{S \subseteq N \setminus \{j\}} \frac{|S|!(n-|S|-1)!}{n!}\left[f(S \cup \{j\}) - f(S)\right]$$

SHAP-arvo $\phi_j$ kertoo piirteen $j$ keskimääräisen marginaalikontribuution ennusteeseen. Tämä mahdollistaa:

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
