---
name: data-engineering
description: Julkisten terveysdatalähteiden integrointi ja ETL-putket. Käytä kun tarvitset THL Sotkanet, Tilastokeskus PxWeb tai Kela API -dataa, välimuistiratkaisuja, datan validointia tai automatisoidua datan keruuta.
---

# Data Engineering Skill

Terveysdatan keruu suomalaisista julkisista rajapinnoista.

## Datalähteet

| Lähde | Käyttö | Referenssi |
|-------|--------|------------|
| THL Sotkanet | Terveysindikaattorit | [sotkanet-api.md](references/sotkanet-api.md) |
| Tilastokeskus | Väestö, talous | [pxweb-api.md](references/pxweb-api.md) |
| Kela | Sosiaaliturvadata | [kela-api.md](references/kela-api.md) |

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
import hashlib

CACHE_DIR = Path("data/raw")

def cached_fetch(func, cache_key: str, max_age_days: int = 7):
    """Välimuistita API-kutsu Parquet-tiedostoon."""
    cache_path = CACHE_DIR / f"{cache_key}.parquet"
    
    if cache_path.exists():
        age = (datetime.now() - datetime.fromtimestamp(cache_path.stat().st_mtime))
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

## Datan yhdistäminen

```python
def merge_indicators(dataframes: list[pd.DataFrame], 
                     on: list[str] = ["region_code", "year"]) -> pd.DataFrame:
    """Yhdistä useita indikaattoreita."""
    result = dataframes[0]
    for df in dataframes[1:]:
        result = result.merge(df, on=on, how="outer")
    return result
```

## Referenssit

- [sotkanet-api.md](references/sotkanet-api.md) - THL Sotkanet API
- [pxweb-api.md](references/pxweb-api.md) - Tilastokeskus PxWeb
- [kela-api.md](references/kela-api.md) - Kela Avoindata
