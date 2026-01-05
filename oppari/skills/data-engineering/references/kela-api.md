# Kela Avoindata

## Yleiskuvaus

Kansaneläkelaitos (Kela) julkaisee avointa dataa sosiaaliturvan etuuksista ja niiden käytöstä.

- **Portal**: https://avoindata.fi/data/fi/organization/kela
- **Formaatit**: CSV, JSON
- **Lisenssi**: CC BY 4.0
- **Rajapinta**: CKAN API

## Keskeiset datasetit PTH/ESH-ennustamiseen

### 1. Perustoimeentulotuki

Perustoimeentulotuen saajien määrät kunnittain.

| Ominaisuus | Arvo |
|------------|------|
| **URL** | https://avoindata.fi/data/fi/dataset/perustoimeentulotuki |
| **Aikasarja** | 2017-2024 |
| **Päivitys** | Vuosittain (viimeisin 1/2025) |
| **Tarkkuus** | Kunta, kuukausi, ikäryhmä |
| **Sarakkeet** | kunta, kuukausi, ikäryhmä, saajat |

**Huom**: Kela otti perustoimeentulotuen vastuun 1.1.2017.

### 2. Sairauspäiväraha

Sairauspäivärahaa saaneiden määrät.

| Ominaisuus | Arvo |
|------------|------|
| **URL** | avoindata.fi/data/fi/dataset/sairauspaivararaha |
| **Sisältö** | Saajat diagnooseittain ja alueittain |

### 3. Työkyvyttömyyseläke

Työkyvyttömyyseläkkeensaajien määrät.

| Ominaisuus | Arvo |
|------------|------|
| **URL** | avoindata.fi/data/fi/dataset/tyokyvyttomyyselake |
| **Sisältö** | Saajat ja uudet tapaukset |

### 4. Lääkekorvaukset

Lääkekorvauksia saaneiden määrät.

| Ominaisuus | Arvo |
|------------|------|
| **URL** | avoindata.fi/data/fi/dataset/laakekorvaukset |
| **Sisältö** | Korvausluokat, ATC-ryhmät |

---

## Perustoimeentulotuki - yksityiskohdat

### CSV-rakenne

```
kunta;kuukausi;ikäryhmä;sukupuoli;saajat
Helsinki;202401;18-24;Miehet;1234
Helsinki;202401;18-24;Naiset;1456
...
```

### Ikäryhmät

| Koodi | Kuvaus |
|-------|--------|
| 18-24 | Nuoret aikuiset |
| 25-34 | |
| 35-44 | |
| 45-54 | |
| 55-64 | |
| 65+ | Eläkeikäiset |

### Anonymisointi

- **Alle 4 henkilön luvut**: Korvattu arvolla "Tuntematon"
- **Pienet kunnat**: Erityisen haavoittuvia
- **Käsittely**: Suodata pois tai impute

---

## Python-esimerkki

### Suora CSV-lataus

```python
import pandas as pd
import requests
from io import StringIO

def fetch_toimeentulotuki_csv(url: str) -> pd.DataFrame:
    """Lataa Kelan toimeentulotukidata CSV:stä."""

    response = requests.get(url, timeout=60)
    response.raise_for_status()

    df = pd.read_csv(
        StringIO(response.text),
        sep=";",
        encoding="utf-8"
    )

    return df


def preprocess_kela_data(df: pd.DataFrame) -> pd.DataFrame:
    """Esikäsittele Kelan data."""

    # Poista anonymisoidut rivit
    df = df[df["saajat"] != "Tuntematon"].copy()

    # Muunna numeroksi
    df["saajat"] = pd.to_numeric(df["saajat"])

    # Parsitaan kuukausi
    df["vuosi"] = df["kuukausi"].astype(str).str[:4].astype(int)
    df["kk"] = df["kuukausi"].astype(str).str[4:6].astype(int)

    return df


def aggregate_annual(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregoi vuositasolle."""

    annual = df.groupby(["kunta", "vuosi"]).agg({
        "saajat": "sum"
    }).reset_index()

    return annual


# Käyttöesimerkki
if __name__ == "__main__":
    # Tarkista oikea URL avoindata.fi:stä
    url = "https://avoindata.fi/.../perustoimeentulotuki.csv"

    df = fetch_toimeentulotuki_csv(url)
    df = preprocess_kela_data(df)
    annual = aggregate_annual(df)

    print(annual.head())
```

### CKAN API -haku

```python
import requests

def get_dataset_resources(dataset_id: str) -> list:
    """Hae datasetin resurssit CKAN API:sta."""

    url = "https://avoindata.fi/api/3/action/package_show"
    params = {"id": dataset_id}

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    if data["success"]:
        return data["result"]["resources"]
    return []


# Esimerkki: Etsi perustoimeentulotuki CSV
resources = get_dataset_resources("perustoimeentulotuki")
for r in resources:
    if r["format"].lower() == "csv":
        print(f"CSV URL: {r['url']}")
```

---

## Käyttö ennustemalleissa

### Indikaattorit

| Indikaattori | Laskenta | Käyttö |
|--------------|----------|--------|
| Toimeentulotuki-% | saajat / väestö * 100 | Sosioek. selittäjä |
| Nuorten tt-tuki | 18-24 saajat / 18-24 väestö | Nuorten tilanne |
| Työikäisten tt-tuki | 25-64 saajat / 25-64 väestö | Työikäisten tilanne |

### Yhdistäminen muihin lähteisiin

```python
def calculate_toimeentulotuki_rate(
    kela_df: pd.DataFrame,
    population_df: pd.DataFrame
) -> pd.DataFrame:
    """Laske toimeentulotuen osuus väestöstä."""

    # Yhdistä väestöön
    merged = kela_df.merge(
        population_df,
        on=["kunta", "vuosi"],
        how="left"
    )

    # Laske osuus
    merged["tt_rate"] = merged["saajat"] / merged["vaesto"] * 100

    return merged
```

---

## Muut Kela-aineistot

### Työkyvyttömyysindeksi

THL:n kansallinen terveysindeksi sisältää työkyvyttömyysindeksin, joka perustuu Kelan etuuksiin:
- Sairauspäiväraha
- Työkyvyttömyyseläke
- Kuntoutustuet

**Saatavilla**: THL Sotkanet (osaindeksit)

### Lääkekorvaukset

Erityiskorvausoikeutettujen määrät:
- Diabetes (ID 284 Sotkanetissä)
- Verenpainetauti (ID 286)
- Astma (ID 285)

---

## Huomioita

1. **Aikasarja alkaa 2017**: Kela otti perustoimeentulotuen vastuun
2. **Anonymisointi**: <4 henkilöä piilotettu
3. **Kuntaliitokset**: Tarkista kuntakoodit vuosittain
4. **Kuukausitaso**: Mahdollistaa kausivaihtelun analyysin
5. **Hyvinvointialueet**: 2023 alkaen raportoitu myös HVA-tasolla
6. **Latausviive**: Suuret tiedostot (~7-8 MB)

## Viitteet

- Kela Avoindata: https://www.kela.fi/avoindata
- Avoindata.fi Kela: https://avoindata.fi/data/fi/organization/kela
- Kelasto tilastotietokanta: https://www.kela.fi/kelasto
- Tietotarjotin: https://tietotarjotin.fi/
