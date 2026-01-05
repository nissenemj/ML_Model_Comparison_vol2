---
name: data-engineering
description: Julkisten terveysdatalähteiden integrointi ja ETL-putket PTH/ESH-palvelutarpeen ennustamiseen. Käytä kun tarvitset THL Sotkanet, Tilastokeskus PxWeb, Kela tai THL Sampo API -dataa.
---

# Data Engineering Skill

Avoimien terveysdatalähteiden keruu suomalaisista julkisista rajapinnoista PTH- ja ESH-palvelutarpeen ennustamiseen.

## Datalähteet yhteenveto

| Lähde | Sisältö | Päivitys | Tarkkuus | Lisenssi |
|-------|---------|----------|----------|----------|
| **Tilastokeskus PxWeb** | Väestörakenne, työttömyys, tulot | Vuosi/kk | Kunta | CC BY 4.0 |
| **THL Sotkanet** | Terveysindikaattorit (2000+) | Vuosittain | Kunta/HVA | CC BY 4.0 |
| **THL Sampo** | Palvelukäyttö (Hilmo, Avohilmo) | Vuosittain | Kunta/HVA | CC BY 4.0 |
| **Kela Avoindata** | Toimeentulotuki, etuudet | Vuosittain | Kunta | CC BY 4.0 |
| **THL Tartuntataudit** | Influenssa, COVID, RSV | Viikoittain | HVA | CC BY 4.0 |

## API-osoitteet

```python
APIS = {
    "tilastokeskus": "https://pxdata.stat.fi/PxWeb/api/v1/fi/StatFin/",
    "sotkanet": "https://sotkanet.fi/rest/1.1/",
    "sampo": "https://sampo.thl.fi/pivot/prod/",
    "kela": "https://avoindata.fi/data/fi/dataset/",
    "tartuntataudit": "https://sampo.thl.fi/pivot/prod/fi/ttr/"
}
```

## Referenssit

| Referenssi | Sisältö |
|------------|---------|
| [sotkanet-api.md](references/sotkanet-api.md) | THL Sotkanet indikaattorit |
| [pxweb-api.md](references/pxweb-api.md) | Tilastokeskus väestö/talous |
| [kela-api.md](references/kela-api.md) | Kela toimeentulotuki |

---

## 1. Väestörakenne (Tilastokeskus)

Kattava väestörakennedata iän, sukupuolen ja alueen mukaan. Tilastokeskuksen virallinen väestörakennetilasto (OSF).

| Tunnus | Polku | Sisältö | Aikasarja |
|--------|-------|---------|-----------|
| 11ra | vrm/vaerak/ | Väestö 1-v. ikäryhmittäin | 1972-2024 |
| 11re | vrm/vaerak/ | Väestö 5-v. ikäryhmittäin | 1972-2024 |
| 139f | vrm/vaennku/ | Väestöennuste | 2021-2070 |

- **Alue**: Kunnat, HVA, maakunnat
- **Päivitys**: Vuosittain (2024 tiedot 4.4.2025)

---

## 2. Terveyspalvelujen käyttö (THL)

### 2.1 Perusterveydenhuolto (Avohilmo)

| Mittari | Kuvaus | Aikasarja |
|---------|--------|-----------|
| Käynnit alueittain | Terveyskeskuskäynnit/1000 as | 2011-2023 |
| Käyntityyppi | Lääkäri, hoitaja, hammashoito | 2011-2023 |

- **URL**: `sampo.thl.fi/pivot/prod/fi/avohilmo/`

### 2.2 Erikoissairaanhoito (Hilmo)

| Mittari | Sotkanet ID | Yksikkö |
|---------|-------------|---------|
| ESH hoitojaksot | 2846 | /1000 as |
| ESH avokäynnit | 3054 | /1000 as |
| Päivystyskäynnit | 3210 | /1000 as |

- **Aikasarja**: 2014-2024
- **Alue**: HVA/sairaanhoitopiirit

---

## 3. Sairastavuus ja kuolleisuus

### 3.1 Kansallinen terveysindeksi

THL:n, Kelan ja ETK:n yhteinen indeksi (10 kansantautiryhmää).

| Indeksi | Sotkanet ID | Tulkinta |
|---------|-------------|----------|
| Sairastavuusindeksi | 244 | 100 = koko maa, >100 = korkeampi |

- **Aikasarja**: 2017-2023
- **Alue**: Kunta, HVA

### 3.2 Kuolleisuus

| Mittari | Sotkanet ID | Aikasarja |
|---------|-------------|-----------|
| Kuolleisuus/100k | 186 | 2000-2022 |

---

## 4. Sosioekonomiset tekijät

### 4.1 Työttömyysaste (Tilastokeskus)

| Taulukko | Päivitys | Aikasarja |
|----------|----------|-----------|
| 12tf | Kuukausittain | 2008-2025 |

### 4.2 Mediaanitulot (Tilastokeskus)

| Sisältö | Päivitys | Aikasarja |
|---------|----------|-----------|
| Mediaanitulo/kunta | Vuosittain | 1995-2024 |

### 4.3 Toimeentulotuki (Kela)

| Aineisto | URL | Aikasarja |
|----------|-----|-----------|
| Perustoimeentulotuki | avoindata.fi | 2017-2024 |

---

## 5. Kausivaihtelusignaalit (THL)

### 5.1 Tartuntatautirekisteri

| Tauti | Päivitys | Aikasarja |
|-------|----------|-----------|
| Influenssa A/B | Viikoittain | 2000-2025 |
| COVID-19 | Viikoittain | 2020-2025 |
| RSV | Viikoittain | 2000-2025 |

- **URL**: `sampo.thl.fi/pivot/prod/fi/ttr/cases/`

### 5.2 Sairaalahoidot (ARI)

- **URL**: `sampo.thl.fi/pivot/prod/fi/epirapo/respinfcare/`
- **Päivitys**: Viikoittain (tiistaisin)
- **Aikasarja**: 2020-2025

---

## Nopea aloitus

### Sotkanet-indikaattorin haku

```python
import requests
import pandas as pd

def fetch_sotkanet_indicator(indicator_id: int, years: list[int]) -> pd.DataFrame:
    """Hae Sotkanet-indikaattori."""
    base_url = "https://sotkanet.fi/rest/1.1"

    params = {
        "indicator": indicator_id,
        "years": ",".join(map(str, years)),
        "genders": "total"
    }

    response = requests.get(f"{base_url}/json", params=params)
    response.raise_for_status()

    df = pd.DataFrame(response.json())
    return df

# Esim: Väestö (127), vuodet 2015-2023
df = fetch_sotkanet_indicator(127, list(range(2015, 2024)))
```

### Välimuistitus

```python
from pathlib import Path
from datetime import datetime

CACHE_DIR = Path("data/raw")

def cached_fetch(func, cache_key: str, max_age_days: int = 7):
    """Välimuistita API-kutsu Parquet-tiedostoon."""
    cache_path = CACHE_DIR / f"{cache_key}.parquet"

    if cache_path.exists():
        age = datetime.now() - datetime.fromtimestamp(cache_path.stat().st_mtime)
        if age.days < max_age_days:
            return pd.read_parquet(cache_path)

    df = func()
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(cache_path)
    return df
```

## Työnkulku

1. **Tunnista indikaattorit** → Katso referensseistä koodit
2. **Tarkista välimuisti** → `data/raw/*.parquet`
3. **Hae API:sta** → Retry-logiikalla
4. **Validoi** → Schema-tarkistus
5. **Yhdistä** → Alue- ja aikakoodi avaimena
6. **Tallenna** → `data/processed/`

## Virheenkäsittely

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
def fetch_with_retry(url: str, params: dict) -> dict:
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()
```

## Huomioita

1. **Lisenssit**: Kaikki lähteet CC BY 4.0 - mainitse lähde
2. **Aluemuutokset**: Kuntaliitokset ja HVA-uudistus 2023
3. **COVID-vaikutus**: 2020-2021 data poikkeuksellista
4. **Rate limits**: Sotkanet ~100 req/min, Tilastokeskus ~50 req/min
5. **Anonymisointi**: Pienet luvut (<4) piilotettu Kelan datassa
