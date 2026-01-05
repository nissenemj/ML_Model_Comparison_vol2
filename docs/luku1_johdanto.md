# 1. JOHDANTO

## 1.1 Tausta ja motivaatio

Suomen terveydenhuoltojärjestelmä on merkittävien haasteiden edessä. Väestö ikääntyy nopeasti, mikä lisää erikoissairaanhoidon palvelutarvetta. Tilastokeskuksen väestöennusteen mukaan 65 vuotta täyttäneiden osuus väestöstä kasvaa nykyisestä 23 prosentista 29 prosenttiin vuoteen 2040 mennessä (Tilastokeskus, 2023). Samaan aikaan työikäisen väestön suhteellinen osuus pienenee, mikä heikentää huoltosuhdetta ja vaikeuttaa terveydenhuollon rahoitusta.

Vuoden 2023 alussa toteutettu hyvinvointialueuudistus siirsi sosiaali- ja terveyspalveluiden järjestämisvastuun kunnilta 21 hyvinvointialueelle ja Helsingin kaupungille. Uudistuksen tavoitteena on parantaa palveluiden saatavuutta ja yhdenvertaisuutta sekä hillitä kustannusten kasvua. Hyvinvointialueiden rahoitus perustuu valtion tarpeenmukaiseen rahoitusmalliin, joka huomioi alueiden väestörakenteen, sairastavuuden ja muut palvelutarpeeseen vaikuttavat tekijät (STM, 2023).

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

### Osatavoite 1: Datan keruu ja esikäsittely
- Rakentaa automaattinen ETL-putki THL Sotkanet -rajapintaan
- Yhdistää terveysindikaattorit, väestötiedot ja sosioekonominen data
- Käsitellä puuttuvat arvot ja poikkeavat havainnot

### Osatavoite 2: Mallien kehitys ja vertailu
- Toteuttaa ja kouluttaa vähintään 8 eri mallia
- Käyttää aikasarjaristvalidointia (TimeSeriesSplit) ylioppimisen estämiseksi
- Vertailla malleja tilastollisesti (Friedman-testi)

### Osatavoite 3: Piirreanalyysi
- Tunnistaa tärkeimmät selittäjät SHAP-analyysillä
- Tulkita tuloksia terveydenhuollon viitekehyksessä (NEED-DEMAND-SUPPLY)

### Osatavoite 4: Alueelliset ennusteet
- Tuottaa ennusteet kaikille hyvinvointialueille vuosille 2024–2026
- Luokitella alueet trendin perusteella ja antaa toimenpidesuosituksia

### Osatavoite 5: Dokumentointi
- Raportoida tulokset tieteellisen käytännön mukaisesti
- Julkaista koodi ja data avoimesti toistettavuuden varmistamiseksi

## 1.4 Rajaukset

Tutkimus rajataan seuraavasti:

### Maantieteellinen rajaus
- Koko Manner-Suomi ja Ahvenanmaa
- Aluetaso: kunnat ja hyvinvointialueet (2023 alkaen)

### Ajallinen rajaus
- Aikasarja 2015–2023 (9 vuotta)
- Ennusteet 2024–2026

### Kohdemuuttuja
- Somaattisen erikoissairaanhoidon hoitojaksot tuhatta asukasta kohti (Sotkanet ID 2846)
- Ei sisällä psykiatrista erikoissairaanhoitoa, perusterveydenhuoltoa tai sosiaalipalveluita

### Data
- Vain julkisesti saatavilla oleva, aggregoitu data
- Ei yksilötason tietoja (rekisteritutkimuksen ulkopuolella)
- Pääasiallinen lähde: THL Sotkanet

### Menetelmät
- Ohjattu oppiminen (regressio)
- Aikasarjamallit ja koneoppimismallit
- Ei vahvistusoppimista tai generatiivisia malleja

## 1.5 Opinnäytetyön rakenne

Opinnäytetyö etenee IMRaD-rakenteen mukaisesti:

**Luku 2: Teoreettinen viitekehys**
- Esitellään suomalainen terveydenhuoltojärjestelmä ja hyvinvointialueet
- Käsitellään palvelutarpeen arvioinnin teoreettiset perusteet (NEED-DEMAND-SUPPLY)
- Luodaan katsaus aiempaan tutkimukseen

**Luku 3: Aineisto ja menetelmät**
- Kuvataan käytetyt datalähteet (Sotkanet, Tilastokeskus, Kela)
- Esitellään mallinnusmenetelmät ja validointitapa

**Luku 4: Toteutus**
- Kuvataan ETL-putken ja mallinnusohjelmiston toteutus
- Esitellään tekninen arkkitehtuuri

**Luku 5: Tulokset**
- Esitellään mallien vertailu ja tilastollinen analyysi
- Raportoidaan SHAP-tulokset ja alueelliset ennusteet

**Luku 6: Pohdinta**
- Tulkitaan tuloksia terveydenhuollon kontekstissa
- Käsitellään rajoituksia ja jatkotutkimusmahdollisuuksia

**Luku 7: Yhteenveto**
- Tiivistetään keskeiset löydökset ja käytännön merkitys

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
