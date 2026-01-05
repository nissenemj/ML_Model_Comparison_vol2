# Tilastokeskus PxWeb API

## Yleiskuvaus

Tilastokeskuksen PxWeb-rajapinta tarjoaa pääsyn Suomen virallisiin tilastoihin strukturoidussa muodossa.

- **Base URL**: `https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/`
- **Formaatit**: JSON-stat, PX, CSV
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
      "values": ["SSS", "MK01", "MK02", ...],
      "valueTexts": ["KOKO MAA", "Uusimaa", "Varsinais-Suomi", ...]
    },
    {
      "code": "Vuosi",
      "text": "Vuosi",
      "values": ["2000", "2001", ..., "2023"]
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
        "values": ["2020", "2021", "2022", "2023"]
      }
    }
  ],
  "response": {
    "format": "json-stat2"
  }
}
```

## Keskeiset taulukot opinnäytetyöhön

### Väestörakenne

| Taulukko | Polku | Sisältö |
|----------|-------|---------|
| 11ra | vrm/vaerak/ | Väestö iän ja sukupuolen mukaan |
| 11re | vrm/vaerak/ | Väestö 5-v. ikäryhmittäin |
| 139f | vrm/vaennku/ | Väestöennuste |

### Talous ja työllisyys

| Taulukko | Polku | Sisältö |
|----------|-------|---------|
| 115h | tyti/tyti/ | Työlliset toimialoittain |
| 135y | tyti/tyti/ | Työttömyysaste |
| 125r | tul/tjt/ | Tulotaso alueittain |

## Aluekoodit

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

## Python-esimerkki

```python
import requests
import pandas as pd
from pyjstat import pyjstat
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
    
    def query_table(
        self,
        table_path: str,
        query: dict,
        response_format: str = "json-stat2"
    ) -> pd.DataFrame:
        """Hae data taulukosta."""
        
        url = f"{self.BASE_URL}/{table_path}"
        
        body = {
            "query": query,
            "response": {"format": response_format}
        }
        
        response = self.session.post(
            url,
            json=body,
            timeout=60
        )
        response.raise_for_status()
        
        # Parsitaan JSON-stat DataFrame:ksi
        dataset = pyjstat.Dataset.read(response.text)
        df = dataset.write('dataframe')
        
        return df
    
    def get_population_by_region(
        self,
        regions: list[str],
        years: list[str],
        age_groups: Optional[list[str]] = None
    ) -> pd.DataFrame:
        """Hae väestödata alueittain."""
        
        table_path = "vrm/vaerak/statfin_vaerak_pxt_11re.px"
        
        query = [
            {
                "code": "Alue",
                "selection": {
                    "filter": "item",
                    "values": regions
                }
            },
            {
                "code": "Vuosi",
                "selection": {
                    "filter": "item",
                    "values": years
                }
            },
            {
                "code": "Sukupuoli",
                "selection": {
                    "filter": "item",
                    "values": ["SSS"]  # Yhteensä
                }
            }
        ]
        
        if age_groups:
            query.append({
                "code": "Ikä",
                "selection": {
                    "filter": "item",
                    "values": age_groups
                }
            })
        
        return self.query_table(table_path, query)
    
    def get_unemployment_rate(
        self,
        regions: list[str],
        years: list[str]
    ) -> pd.DataFrame:
        """Hae työttömyysaste alueittain."""
        
        table_path = "tyti/tyti/statfin_tyti_pxt_135y.px"
        
        query = [
            {
                "code": "Alue",
                "selection": {
                    "filter": "item",
                    "values": regions
                }
            },
            {
                "code": "Vuosi",
                "selection": {
                    "filter": "item",
                    "values": years
                }
            }
        ]
        
        return self.query_table(table_path, query)


# Käyttöesimerkki
if __name__ == "__main__":
    client = PxWebClient()
    
    # Hae väestö maakunittain
    regions = ["MK01", "MK02", "MK06", "MK11"]  # Uusimaa, V-Suomi, Pirkanmaa, P-Savo
    years = ["2020", "2021", "2022", "2023"]
    
    df = client.get_population_by_region(regions, years)
    print(df.head())
```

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
        "index": {"SSS": 0, "MK01": 1, ...},
        "label": {"SSS": "KOKO MAA", "MK01": "Uusimaa", ...}
      }
    }
  },
  "value": [5548241, 5563970, ...]
}
```

`pyjstat`-kirjasto muuntaa tämän DataFrameksi automaattisesti.

## Virhetilanteet

| HTTP-koodi | Syy | Toimenpide |
|------------|-----|------------|
| 400 | Virheellinen query | Tarkista muuttujien koodit ja arvot |
| 404 | Taulukkoa ei löydy | Tarkista polku |
| 413 | Liian suuri pyyntö | Rajaa aikasarjaa tai alueita |
| 429 | Rate limit | Odota, retry |

## Huomioita

1. **Taulukoiden versiot**: Taulukot päivittyvät ja polut voivat muuttua
2. **Kieliversiot**: `/fi/`, `/sv/`, `/en/` - käytä suomea selkeyden vuoksi
3. **Muuttujien järjestys**: Query-muuttujien järjestys voi vaikuttaa vastaukseen
4. **Pyjstat-riippuvuus**: `pip install pyjstat` JSON-stat-käsittelyyn
