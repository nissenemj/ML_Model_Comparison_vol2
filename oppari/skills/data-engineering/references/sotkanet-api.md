# THL Sotkanet API

## Yleiskuvaus

Sotkanet on THL:n ylläpitämä indikaattoripankki, joka sisältää yli 2000 mittaria suomalaisen väestön terveydestä ja hyvinvoinnista.

- **Base URL**: `https://sotkanet.fi/rest/1.1/`
- **Formaatit**: JSON, CSV
- **Rate limit**: ~100 req/min (epävirallinen)
- **Lisenssi**: CC BY 4.0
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
| KUNTA | Kunnat (~300 kpl) |
| MAAKUNTA | Maakunnat (19 kpl) |
| HYVINVOINTIALUE | Hyvinvointialueet (21 kpl + HUS) |
| ERVA | Erityisvastuualueet (5 kpl) |
| KOKO_MAA | Koko Suomi (1 kpl) |

---

## Keskeiset indikaattorit PTH/ESH-ennustamiseen

### Väestö ja rakenne

| ID | Nimi | Yksikkö | Päivitys |
|----|------|---------|----------|
| 127 | Väestö 31.12 | hlö | Vuosittain |
| 181 | 65 vuotta täyttäneiden osuus | % | Vuosittain |
| 175 | 0-14-vuotiaiden osuus | % | Vuosittain |
| 169 | Väestöllinen huoltosuhde | % | Vuosittain |
| 170 | Väestöennuste | hlö | Vuosittain |
| 178 | Muuttoliike (nettomuutto) | hlö | Vuosittain |

### Sairastavuus

| ID | Nimi | Yksikkö | Tulkinta |
|----|------|---------|----------|
| 244 | THL:n sairastavuusindeksi | indeksi | 100=koko maa, ikävakioitu |
| 284 | Diabetes, erityiskorvausoikeutetut | % | Prevalenssi |
| 417 | Mielenterveyden häiriöt, ESH | /1000 as | Käyttö |
| 3127 | Sydän- ja verisuonitaudit | /1000 as | Käyttö |
| 3156 | Syöpätaudit | /1000 as | Käyttö |
| 286 | Verenpainetauti | % | Prevalenssi |

### Palvelujen käyttö - PTH

| ID | Nimi | Yksikkö | Käyttö mallissa |
|----|------|---------|-----------------|
| 1552 | PTH avohoidon käynnit | /1000 as | Selittäjä/kohde |
| 3084 | Lääkärikäynnit PTH | /1000 as | Selittäjä |
| 3085 | Hoitajakäynnit PTH | /1000 as | Selittäjä |
| 3135 | Suun terveydenhuolto | /1000 as | Selittäjä |

### Palvelujen käyttö - ESH

| ID | Nimi | Yksikkö | Käyttö mallissa |
|----|------|---------|-----------------|
| 2846 | Somaattinen ESH, hoitojaksot | /1000 as | **TARGET** |
| 3054 | ESH avohoitokäynnit | /1000 as | TARGET/selittäjä |
| 3210 | Päivystyskäynnit ESH | /1000 as | TARGET/selittäjä |
| 2852 | Leikkaustoimenpiteet | /1000 as | Selittäjä |
| 3055 | Psykiatria ESH | /1000 as | Selittäjä |

### Sosioekonominen asema

| ID | Nimi | Yksikkö | Vaikutus |
|----|------|---------|----------|
| 181 | Työttömyysaste | % | Lisää palvelutarvetta |
| 3219 | Toimeentulotukea saaneet | % | Korkea = korkea tarve |
| 179 | Yksinasuvat | % | Vähemmän epävirallista hoivaa |
| 3089 | Koulutustaso (perusasteen jälk.) | % | Matala = korkeampi tarve |

---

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

        df["name_fi"] = df["title"].apply(lambda x: x.get("fi", ""))

        return df[["id", "code", "name_fi", "category"]]

    def get_multiple_indicators(
        self,
        indicator_ids: list[int],
        years: list[int]
    ) -> pd.DataFrame:
        """Hae useita indikaattoreita ja yhdistä."""

        result = None

        for ind_id in indicator_ids:
            df = self.get_indicator_data(ind_id, years)
            if result is None:
                result = df
            else:
                result = result.merge(
                    df,
                    on=["region_id", "year"],
                    how="outer"
                )

        return result


# Käyttöesimerkki
if __name__ == "__main__":
    client = SotkanetClient()

    # Hae väestö ja sairastavuus 2017-2023
    indicators = [127, 244, 2846]  # Väestö, sairastavuusindeksi, ESH
    years = list(range(2017, 2024))

    df = client.get_multiple_indicators(indicators, years)

    # Hae aluenimet
    regions = client.get_regions(category="HYVINVOINTIALUE")

    # Yhdistä
    df = df.merge(regions, left_on="region_id", right_on="id")
    print(df.head())
```

---

## Virhetilanteet

| HTTP-koodi | Syy | Toimenpide |
|------------|-----|------------|
| 400 | Virheelliset parametrit | Tarkista indikaattorin ID ja vuodet |
| 404 | Indikaattoria ei löydy | Tarkista ID /indicators-endpointista |
| 429 | Rate limit | Odota 60s, retry |
| 500 | Palvelinvirhe | Retry myöhemmin |

---

## Huomioita

1. **Aluemuutokset**: Kuntaliitokset muuttavat aluekoodeja - käytä HVA/maakuntatasoa
2. **Puuttuvat arvot**: Joillekin indikaattoreille ei ole dataa kaikille vuosille/alueille
3. **Ikävakiointi**: Osa indikaattoreista ikävakioitu (merkitty kuvauksessa)
4. **Päivitystiheys**: Useimmat indikaattorit päivittyvät vuosittain
5. **HVA 2023**: Hyvinvointialuetiedot saatavilla 2023 alkaen
6. **Sairastavuusindeksi**: Uusi menetelmä 2017 alkaen, ei vertailtavissa vanhaan

## Viitteet

- THL Sotkanet: https://sotkanet.fi/sotkanet/fi/
- API-dokumentaatio: https://sotkanet.fi/sotkanet/fi/ohje/rajapinta
- Kansallinen terveysindeksi: https://thl.fi/tilastot-ja-data/tilastot-aiheittain/kansallinen-terveysindeksi
