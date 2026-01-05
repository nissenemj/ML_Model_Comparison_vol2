"""
# Google Colab Data Loader - Oppari Data Pipeline
# ===============================================
#
# OHJEET COLAB-KÄYTTÖÖN:
# 1. Kopioi koko tämä skripti Colab-soluun.
# 2. Aja solu.
# 3. Data tallentuu 'data/raw' -kansioon Colabissa.
# 4. Voit ladata tiedostot omalle koneelle vasemman paneelin 'Files'-valikosta.
"""

# Asennetaan tarvittavat kirjastot (Colabissa tämä rivi ajetaan komentona)
try:
    import google.colab
    IN_COLAB = True
    print("Running in Google Colab, installing dependencies...")
    !pip install -q pandas requests pyarrow
except ImportError:
    IN_COLAB = False
    print("Running locally.")

import requests
import pandas as pd
import json
import logging
from io import StringIO
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union
import time

# Aseta logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# =============================================================================
# KONFIGURAATIO
# =============================================================================

# Hakemistot
DATA_DIR = Path("data")
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

# Luo hakemistot
for d in [RAW_DIR, PROCESSED_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# =============================================================================
# 1. SOTKANET LOADER
# =============================================================================

class SotkanetLoader:
    """Lataa dataa THL:n Sotkanet API:sta."""
    
    BASE_URL = "https://sotkanet.fi/rest/1.1"
    
    # R4-hankkeelle relevantit indikaattorit
    INDICATORS = {
        'SAIRASTAVUUS': {
            244: 'Sairastavuusindeksi (ikävakioimaton)',
            186: 'Kuolleisuus',
        },
        'DEMOGRAFIA': {
            127: 'Väestö 31.12.',
        },
        'PALVELUT': {
            2965: 'PTH-avohoidon käynnit',
            1552: 'ESH-hoitojaksot',
        }
    }

    def fetch_data(self, years: List[int]) -> pd.DataFrame:
        """Hakee määritellyt indikaattorit kaikille vuosille."""
        all_data = []
        
        for category, indicators in self.INDICATORS.items():
            for ind_id, ind_name in indicators.items():
                logger.info(f"Sotkanet: Haetaan {ind_name} ({ind_id})...")
                
                for year in years:
                    try:
                        url = f"{self.BASE_URL}/csv"
                        params = {"indicator": ind_id, "years": year, "genders": "total"}
                        
                        r = requests.get(url, params=params, timeout=30)
                        r.raise_for_status()
                        
                        df = pd.read_csv(StringIO(r.text), sep=";")
                        if not df.empty:
                            df["indicator_id"] = ind_id
                            df["indicator_name"] = ind_name
                            df["category"] = category
                            all_data.append(df)
                            
                    except Exception as e:
                        logger.error(f"Virhe haettaessa {ind_id}/{year}: {e}")
                        
        if not all_data:
            return pd.DataFrame()
            
        combined = pd.concat(all_data, ignore_index=True)
        # Yksinkertaistetaan ja siistitään data
        cols_map = {
            "region": "region",
            "year": "year",
            "primary value": "value",
            "indicator_name": "indicator",
            "indicator_id": "indicator_id"
        }
        
        # Valitse ja nimeä uudelleen sarakkeet jotka ovat olemassa
        available_cols = [c for c in cols_map.keys() if c in combined.columns.lower()]
        final_cols = [cols_map[c] for c in available_cols]
        rename_dict = {k: v for k, v in cols_map.items() if k in combined.columns.lower()}
        
        combined.columns = combined.columns.str.lower()
        df_final = combined.rename(columns=rename_dict)
        
        # Palauta vain halutut sarakkeet jos ne löytyvät
        keep_cols = ["year", "region", "indicator", "value", "indicator_id"]
        return df_final[[c for c in keep_cols if c in df_final.columns]]

# =============================================================================
# 2. PXWEB LOADER (Tilastokeskus)
# =============================================================================

class PxWebLoader:
    """Lataa dataa Tilastokeskuksen PxWeb API:sta."""
    
    # Esimerkki: Väestö iän (5-v) ja sukupuolen mukaan alueittain
    URL = "https://pxdata.stat.fi/PXWeb/api/v1/fi/StatFin/vrm/vaerak/statfin_vaerak_pxt_11ra.px"
    
    def fetch_population_data(self) -> pd.DataFrame:
        """Hakee väestötiedot POST-kyselyllä."""
        
        # Kysely 5 viimeisimmälle vuodelle, kaikki alueet
        query = {
          "query": [
            {"code": "Vuosi", "selection": {"filter": "top", "values": ["5"]}},
            {"code": "Tiedot", "selection": {"filter": "item", "values": ["vaesto"]}}
          ],
          "response": {"format": "json"}
        }
        
        logger.info(f"PxWeb: Haetaan väestötietoja ({self.URL})...")
        
        try:
            r = requests.post(self.URL, json=query, timeout=60)
            r.raise_for_status()
            data = r.json()
            
            # Parsitaan JSON
            columns = [c["code"] for c in data["columns"]]
            rows = []
            for item in data["data"]:
                row = item["key"] + item["values"]
                rows.append(row)
            
            df = pd.DataFrame(rows, columns=columns + ["value"])
            df["value"] = pd.to_numeric(df["value"], errors="coerce")
            
            logger.info(f"PxWeb: Ladattu {len(df)} riviä.")
            return df
            
        except Exception as e:
            logger.error(f"PxWeb virhe: {e}")
            return pd.DataFrame()

# =============================================================================
# 3. KELA LOADER
# =============================================================================

class KelaLoader:
    """Lataa Kela-dataa avoindata.fi:stä (CSV)."""
    
    DATASETS = {
        "sairauspaivarahat": "https://www.avoindata.fi/data/fi/dataset/sairauspaivarahojen-saajat-ja-maksetut-etuudet-sairauspaaaryhmittain",
        # Todellinen suora CSV linkki pitäisi hakea API:sta, tässä käytetään geneeristä logiikkaa tai tunnettua URLia jos on
    }
    
    # Esimerkki suora URL (tämä voi vanhentua, API on parempi mutta yksinkertaistetaan)
    # Käytetään API:a hakemaan resurssin URL
    API_URL = "https://www.avoindata.fi/data/api/3/action/package_show?id=kelan-etuuksien-saajat-ja-maksetut-etuudet"

    def fetch_kela_benefits(self) -> pd.DataFrame:
        """Hakee Kelan etuustiedot."""
        logger.info("Kela: Haetaan etuusdataa...")
        
        try:
            r = requests.get(self.API_URL, timeout=30)
            data = r.json()
            
            if not data.get("success"):
                logger.error("Kela API epäonnistui.")
                return pd.DataFrame()
            
            # Etsi CSV resurssi
            resources = data["result"]["resources"]
            csv_url = None
            for res in resources:
                if res["format"].lower() == "csv":
                    csv_url = res["url"]
                    break
            
            if not csv_url:
                logger.warning("Kela CSV-resurssia ei löytynyt paketista.")
                return pd.DataFrame()
                
            logger.info(f"Ladataan CSV: {csv_url}")
            df = pd.read_csv(csv_url, sep=";") # Kela käyttää usein ; erottimena
            
            logger.info(f"Kela: Ladattu {len(df)} riviä.")
            return df
            
        except Exception as e:
            logger.error(f"Kela latausvirhe: {e}")
            return pd.DataFrame()

# =============================================================================
# MAIN EXECUTION
# =============================================================================

def run_pipeline():
    print("="*60)
    print("🚀 ALOITETAAN DATALATAUS (COLAB)")
    print("="*60)
    
    # 1. Sotkanet
    sotka = SotkanetLoader()
    df_sotka = sotka.fetch_data(years=[2020, 2021, 2022, 2023])
    if not df_sotka.empty:
        path = RAW_DIR / "sotkanet_data.parquet"
        df_sotka.to_parquet(path, index=False)
        print(f"✅ Sotkanet tallennettu: {path} ({len(df_sotka)} riviä)")
    
    # 2. PxWeb
    px = PxWebLoader()
    df_px = px.fetch_population_data()
    if not df_px.empty:
        path = RAW_DIR / "tilastokeskus_vaesto.parquet"
        df_px.to_parquet(path, index=False)
        print(f"✅ Tilastokeskus tallennettu: {path} ({len(df_px)} riviä)")
        
    # 3. Kela
    kela = KelaLoader()
    df_kela = kela.fetch_kela_benefits()
    if not df_kela.empty:
        path = RAW_DIR / "kela_etuudet.parquet"
        df_kela.to_parquet(path, index=False)
        print(f"✅ Kela tallennettu: {path} ({len(df_kela)} riviä)")
        
    print("\n" + "="*60)
    print("🎉 VALMIS! Tiedostot ovat 'data/raw' kansiossa.")
    print("="*60)
    
    # Listataan tiedostot
    print("\nTallennetut tiedostot:")
    for f in RAW_DIR.glob("*"):
        size_mb = f.stat().st_size / (1024*1024)
        print(f"- {f.name} ({size_mb:.1f} MB)")

if __name__ == "__main__":
    run_pipeline()