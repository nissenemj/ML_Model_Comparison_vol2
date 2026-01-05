# THL Sotkanet API

## Yleiskuvaus

Sotkanet on THL:n ylläpitämä indikaattoripankki, joka sisältää yli 2000 mittaria suomalaisen väestön terveydestä ja hyvinvoinnista.

- **Base URL**: `https://sotkanet.fi/rest/1.1/`
- **Formaatit**: JSON, CSV
- **Rate limit**: ~100 req/min (epävirallinen)
- **Dokumentaatio**: https://sotkanet.fi/sotkanet/fi/ohje/rajapinta

## Endpointit

### Indikaattorien haku

```
GET /indicators
```

Palauttaa kaikki indikaattorit.

**Vastaus (lyhennetty):**
```json
[
  {
    "id": 127,
    "title": {
      "fi": "Väestö 31.12.",
      "sv": "Befolkning 31.12.",
      "en": "Population on 31 Dec"
    },
    "organization": {
      "id": 2,
      "title": {"fi": "Tilastokeskus"}
    }
  }
]
```

### Datan haku

```
GET /json
```

**Parametrit:**

| Parametri | Tyyppi | Pakollinen | Kuvaus |
|-----------|--------|------------|--------|
| indicator | int | Kyllä | Indikaattorin ID |
| years | string | Kyllä | Vuodet pilkuilla (esim. "2020,2021,2022") |
| genders | string | Ei | "male", "female", "total" (oletus: kaikki) |
| region | string | Ei | Aluekoodit pilkuilla |

**Esimerkki:**
```
GET /json?indicator=127&years=2020,2021,2022&genders=total
```

**Vastaus:**
```json
[
  {
    "region": 920,
    "indicator": 127,
    "year": 2022,
    "gender": "total",
    "value": 5548241.0,
    "absValue": 5548241
  }
]
```

### Alueiden haku

```
GET /regions
```

**Vastaus (lyhennetty):**
```json
[
  {
    "id": 920,
    "code": "SSS",
    "title": {"fi": "Koko maa"},
    "category": "MAAKUNTA"
  },
  {
    "id": 1,
    "code": "020",
    "title": {"fi": "Akaa"},
    "category": "KUNTA"
  }
]
```

### Aluekategoriat

| Kategoria | Kuvaus |
|-----------|--------|
| KUNTA | Kunnat (310 kpl) |
| MAAKUNTA | Maakunnat (19 kpl) |
| ERVA | Erityisvastuualueet (5 kpl) |
| SUURALUE | Suuralue (NUTS2, 5 kpl) |
| KOKO_MAA | Koko Suomi (1 kpl) |

## Keskeiset indikaattorit opinnäytetyöhön

### Väestö ja rakenne

| ID | Nimi | Yksikkö |
|----|------|---------|
| 127 | Väestö 31.12 | hlö |
| 181 | 65 vuotta täyttäneiden osuus | % |
| 170 | Väestöennuste | hlö |
| 169 | Väestöllinen huoltosuhde | % |
| 175 | 0-14-vuotiaiden osuus | % |

### Sairastavuus

| ID | Nimi | Yksikkö |
|----|------|---------|
| 244 | THL:n sairastavuusindeksi | indeksi (100=maa) |
| 284 | Diabetes, erityiskorvausoikeutetut | % |
| 417 | Mielenterveyden häiriöt, erikoissairaanhoito | /1000 as |
| 3127 | Sydän- ja verisuonitaudit | /1000 as |

### Palvelujen käyttö

| ID | Nimi | Yksikkö |
|----|------|---------|
| 1552 | Perusterveydenhuollon avohoidon käynnit | /1000 as |
| 2846 | Somaattinen erikoissairaanhoito, hoitojaksot | /1000 as |
| 3210 | Päivystyskäynnit erikoissairaanhoidossa | /1000 as |
| 3054 | Erikoissairaanhoidon avohoitokäynnit | /1000 as |

### Sosioekonominen asema

| ID | Nimi | Yksikkö |
|----|------|---------|
| 181 | Työttömät, % työvoimasta | % |
| 3219 | Toimeentulotukea saaneet | % väestöstä |
| 179 | Yksinasuvat | % asuntokunnista |
| 3089 | Perusasteen jälkeinen tutkinto | % 15+ väestöstä |

## Python-esimerkki

```python
import requests
import pandas as pd
from typing import Optional

class SotkanetClient:
    """THL Sotkanet API -asiakas."""
    
    BASE_URL = "https://sotkanet.fi/rest/1.1"
    
    def __init__(self):
        self.session = requests.Session()
    
    def get_indicator_data(
        self,
        indicator_id: int,
        years: list[int],
        regions: Optional[list[int]] = None,
        gender: str = "total"
    ) -> pd.DataFrame:
        """Hae indikaattorin data."""
        
        params = {
            "indicator": indicator_id,
            "years": ",".join(map(str, years)),
            "genders": gender
        }
        
        if regions:
            params["region"] = ",".join(map(str, regions))
        
        response = self.session.get(
            f"{self.BASE_URL}/json",
            params=params,
            timeout=30
        )
        response.raise_for_status()
        
        data = response.json()
        if not data:
            return pd.DataFrame()
        
        df = pd.DataFrame(data)
        df = df.rename(columns={
            "region": "region_id",
            "indicator": "indicator_id",
            "value": f"indicator_{indicator_id}"
        })
        
        return df[["region_id", "year", f"indicator_{indicator_id}"]]
    
    def get_regions(self, category: Optional[str] = None) -> pd.DataFrame:
        """Hae alueet."""
        response = self.session.get(
            f"{self.BASE_URL}/regions",
            timeout=30
        )
        response.raise_for_status()
        
        df = pd.DataFrame(response.json())
        
        if category:
            df = df[df["category"] == category]
        
        # Puretaan title-dict
        df["name_fi"] = df["title"].apply(lambda x: x.get("fi", ""))
        
        return df[["id", "code", "name_fi", "category"]]
    
    def get_indicators_list(self) -> pd.DataFrame:
        """Hae indikaattorilista."""
        response = self.session.get(
            f"{self.BASE_URL}/indicators",
            timeout=60
        )
        response.raise_for_status()
        
        df = pd.DataFrame(response.json())
        df["title_fi"] = df["title"].apply(lambda x: x.get("fi", ""))
        
        return df[["id", "title_fi"]]


# Käyttöesimerkki
if __name__ == "__main__":
    client = SotkanetClient()
    
    # Hae väestö maakunittain 2015-2023
    df = client.get_indicator_data(
        indicator_id=127,
        years=list(range(2015, 2024))
    )
    
    # Hae maakuntien nimet
    regions = client.get_regions(category="MAAKUNTA")
    
    # Yhdistä
    df = df.merge(regions, left_on="region_id", right_on="id")
    print(df.head())
```

## Virhetilanteet

| HTTP-koodi | Syy | Toimenpide |
|------------|-----|------------|
| 400 | Virheelliset parametrit | Tarkista indikaattorin ID ja vuodet |
| 404 | Indikaattoria ei löydy | Tarkista ID /indicators-endpointista |
| 429 | Rate limit | Odota 60s, retry |
| 500 | Palvelinvirhe | Retry myöhemmin |

## Huomioita

1. **Aluemuutokset**: Kuntaliitokset muuttavat aluekoodeja - käytä maakuntatasoa jos mahdollista
2. **Puuttuvat arvot**: Joillekin indikaattoreille ei ole dataa kaikille vuosille/alueille
3. **Ikävakiointi**: Osa indikaattoreista ikävakioitu (merkitty kuvauksessa)
4. **Päivitystiheys**: Useimmat indikaattorit päivittyvät vuosittain
