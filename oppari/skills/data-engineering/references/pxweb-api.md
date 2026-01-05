# Tilastokeskus PxWeb API

## Yleiskuvaus

Tilastokeskuksen PxWeb-rajapinta tarjoaa pääsyn Suomen virallisiin tilastoihin strukturoidussa muodossa.

- **Base URL**: `https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/`
- **Formaatit**: JSON-stat, JSON-stat2, PX, CSV
- **Lisenssi**: CC BY 4.0
- **Dokumentaatio**: https://stat.fi/tup/rajapintapalvelut/index.html

## API-rakenne

PxWeb käyttää hierarkkista rakennetta:

```
/PxWeb/api/v1/{kieli}/{tietokanta}/{aihealue}/{tilasto}/{taulukko}
```

Esimerkki:
```
/PxWeb/api/v1/fi/StatFin/vrm/vaerak/statfin_vaerak_pxt_11ra.px
```

---

## Keskeiset taulukot PTH/ESH-ennustamiseen

### 1. Väestörakenne

| Taulukko | Polku | Sisältö | Aikasarja |
|----------|-------|---------|-----------|
| 11ra | vrm/vaerak/ | Väestö iän (1-v.) ja sukupuolen mukaan | 1972-2024 |
| 11re | vrm/vaerak/ | Väestö 5-v. ikäryhmittäin | 1972-2024 |
| 139f | vrm/vaennku/ | Väestöennuste 2021-2070 | 2021-2070 |

**Päivitys**: Vuosittain (vuoden 2024 tiedot 4.4.2025)

**Alue**: Kunnat, hyvinvointialueet, maakunnat

### 2. Työllisyys

| Taulukko | Polku | Sisältö | Aikasarja |
|----------|-------|---------|-----------|
| 12tf | tyti/ | Työttömien työnhakijoiden %-osuus | 2008-2025 |
| 135y | tyti/tyti/ | Työttömyysaste alueittain | 2008-2025 |

**Päivitys**: Kuukausittain (~3-4 viikon viiveellä)

### 3. Tulotaso

| Taulukko | Polku | Sisältö | Aikasarja |
|----------|-------|---------|-----------|
| Tulonjako | tul/tjt/ | Mediaanitulot kunnittain | 1995-2024 |

**Päivitys**: Vuosittain (vuoden 2024 tiedot 16.12.2025)

---

## Aluekoodit

### Maakunnat

| Koodi | Alue |
|-------|------|
| SSS | Koko maa |
| MK01 | Uusimaa |
| MK02 | Varsinais-Suomi |
| MK04 | Satakunta |
| MK05 | Kanta-Häme |
| MK06 | Pirkanmaa |
| MK07 | Päijät-Häme |
| MK08 | Kymenlaakso |
| MK09 | Etelä-Karjala |
| MK10 | Etelä-Savo |
| MK11 | Pohjois-Savo |
| MK12 | Pohjois-Karjala |
| MK13 | Keski-Suomi |
| MK14 | Etelä-Pohjanmaa |
| MK15 | Pohjanmaa |
| MK16 | Keski-Pohjanmaa |
| MK17 | Pohjois-Pohjanmaa |
| MK18 | Kainuu |
| MK19 | Lappi |
| MK21 | Ahvenanmaa |

### Hyvinvointialueet (2023 alkaen)

| Koodi | Alue |
|-------|------|
| HVA01 | Helsinki |
| HVA02 | Vantaa ja Kerava |
| HVA03 | Länsi-Uusimaa |
| HVA04 | Keski-Uusimaa |
| HVA05 | Itä-Uusimaa |
| ... | (21 + HUS) |

---

## Endpointit

### Tietokannan selaus

```
GET /PxWeb/api/v1/fi/StatFin/
```

Palauttaa aihealueluettelon.

### Taulukon metadata

```
GET /PxWeb/api/v1/fi/StatFin/vrm/vaerak/statfin_vaerak_pxt_11ra.px
```

Palauttaa taulukon muuttujat ja niiden arvot.

**Vastaus (lyhennetty):**
```json
{
  "title": "Väestö iän (1-v.) ja sukupuolen mukaan alueittain",
  "variables": [
    {
      "code": "Alue",
      "text": "Alue",
      "values": ["SSS", "MK01", "MK02"],
      "valueTexts": ["KOKO MAA", "Uusimaa", "Varsinais-Suomi"]
    },
    {
      "code": "Vuosi",
      "text": "Vuosi",
      "values": ["2000", "2001", "2023", "2024"]
    }
  ]
}
```

### Datan haku (POST)

```
POST /PxWeb/api/v1/fi/StatFin/vrm/vaerak/statfin_vaerak_pxt_11ra.px
```

**Request body:**
```json
{
  "query": [
    {
      "code": "Alue",
      "selection": {
        "filter": "item",
        "values": ["SSS", "MK01", "MK02"]
      }
    },
    {
      "code": "Vuosi",
      "selection": {
        "filter": "item",
        "values": ["2020", "2021", "2022", "2023", "2024"]
      }
    }
  ],
  "response": {
    "format": "json-stat2"
  }
}
```

---

## Python-esimerkki

```python
import requests
import pandas as pd
from io import StringIO
from typing import Optional

class PxWebClient:
    """Tilastokeskus PxWeb API -asiakas."""

    BASE_URL = "https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin"

    def __init__(self):
        self.session = requests.Session()

    def get_table_metadata(self, table_path: str) -> dict:
        """Hae taulukon metadata."""
        url = f"{self.BASE_URL}/{table_path}"
        response = self.session.get(url, timeout=30)
        response.raise_for_status()
        return response.json()

    def query_table_csv(
        self,
        table_path: str,
        query: list[dict]
    ) -> pd.DataFrame:
        """Hae data taulukosta CSV-muodossa."""

        url = f"{self.BASE_URL}/{table_path}"

        body = {
            "query": query,
            "response": {"format": "csv"}
        }

        response = self.session.post(
            url,
            json=body,
            timeout=60
        )
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text), sep=",")
        return df

    def get_population_by_region(
        self,
        regions: list[str],
        years: list[str]
    ) -> pd.DataFrame:
        """Hae väestödata alueittain."""

        table_path = "vrm/vaerak/statfin_vaerak_pxt_11ra.px"

        query = [
            {
                "code": "Alue",
                "selection": {"filter": "item", "values": regions}
            },
            {
                "code": "Vuosi",
                "selection": {"filter": "item", "values": years}
            },
            {
                "code": "Sukupuoli",
                "selection": {"filter": "item", "values": ["SSS"]}
            }
        ]

        return self.query_table_csv(table_path, query)

    def get_unemployment_rate(
        self,
        regions: list[str],
        months: list[str]
    ) -> pd.DataFrame:
        """Hae työttömyysaste alueittain."""

        table_path = "tyti/statfin_tyti_pxt_12tf.px"

        query = [
            {
                "code": "Alue",
                "selection": {"filter": "item", "values": regions}
            },
            {
                "code": "Kuukausi",
                "selection": {"filter": "item", "values": months}
            }
        ]

        return self.query_table_csv(table_path, query)


# Käyttöesimerkki
if __name__ == "__main__":
    client = PxWebClient()

    # Hae väestö maakunittain
    regions = ["MK01", "MK02", "MK06", "MK11"]
    years = ["2020", "2021", "2022", "2023", "2024"]

    df = client.get_population_by_region(regions, years)
    print(df.head())

    # Hae työttömyys kuukausittain
    months = ["2024M01", "2024M02", "2024M03"]
    unemp = client.get_unemployment_rate(regions, months)
    print(unemp.head())
```

---

## JSON-stat2 -formaatti

PxWeb palauttaa datan JSON-stat2 -formaatissa, joka on tehokas tiivistetty esitys tilastodatalle.

```json
{
  "version": "2.0",
  "class": "dataset",
  "label": "Väestö 31.12. muuttujina Alue, Vuosi...",
  "id": ["Alue", "Vuosi", "Tiedot"],
  "size": [21, 4, 1],
  "dimension": {
    "Alue": {
      "category": {
        "index": {"SSS": 0, "MK01": 1},
        "label": {"SSS": "KOKO MAA", "MK01": "Uusimaa"}
      }
    }
  },
  "value": [5548241, 5563970]
}
```

**Suositus**: Käytä CSV-formaattia yksinkertaisuuden vuoksi, tai `pyjstat`-kirjastoa JSON-stat käsittelyyn.

---

## Virhetilanteet

| HTTP-koodi | Syy | Toimenpide |
|------------|-----|------------|
| 400 | Virheellinen query | Tarkista muuttujien koodit ja arvot |
| 404 | Taulukkoa ei löydy | Tarkista polku |
| 413 | Liian suuri pyyntö | Rajaa aikasarjaa tai alueita |
| 429 | Rate limit | Odota, retry |

---

## Huomioita

1. **Taulukoiden versiot**: Taulukot päivittyvät ja polut voivat muuttua
2. **Kieliversiot**: `/fi/`, `/sv/`, `/en/` - käytä suomea selkeyden vuoksi
3. **Rate limit**: ~50 req/min (epävirallinen)
4. **Pyjstat**: `pip install pyjstat` JSON-stat-käsittelyyn
5. **HVA-alueluokitus**: Saatavilla 2023 alkaen
6. **Pienet luvut**: Tietosuojasyistä pyöristetty pienissä kunnissa

## Viitteet

- Tilastokeskus rajapintapalvelut: https://stat.fi/tup/rajapintapalvelut/index.html
- PxWeb API dokumentaatio: https://www.scb.se/en/services/statistical-programs-for-px-files/px-web/pxweb-api/
- StatFin-tietokanta: https://pxdata.stat.fi/PxWeb/pxweb/fi/StatFin/
