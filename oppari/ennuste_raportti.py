# -*- coding: utf-8 -*-
"""
ESH Palvelutarpeen Ennusteraportti Hyvinvointialueille (2024-2026)

Tämä skripti hyödyntää projektissa olevia skill-tiedostoja:
- skills/data-engineering: Sotkanet API
- skills/healthcare-domain: HVA-koodit ja indikaattorit
- skills/ml-modeling: Validointi ja piirteet
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import Ridge
import requests
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# KONFIGURAATIO (skills/healthcare-domain/references/indicators.md)
# =============================================================================

# ESH-käynnit kohdemuuttujana (TARGET)
TARGET_INDICATOR = 2846  # Somaattinen ESH hoitojaksot /1000 as

# Selittävät muuttujat (Feature Categories)
FEATURE_INDICATORS = {
    'vaesto': 127,              # Väestö 31.12
    'vaesto_65plus': 181,       # 65+ osuus
    'vaesto_0_14': 175,         # 0-14 osuus
    'huoltosuhde': 169,         # Väestöllinen huoltosuhde
    'muuttoliike': 178,         # Nettomuutto
    'sairastavuusindeksi': 244, # THL sairastavuusindeksi (ikävakioitu)
    'kuolleisuus': 186,         # Kuolleisuus /100k
    'pth_kaynnt': 1552,         # PTH avokäynnit /1000
}

YEARS = list(range(2017, 2024))  # 2017 alkaen (sairastavuusindeksi)

# Hyvinvointialueet (skills/healthcare-domain/SKILL.md)
HVA_CODES = {
    # Sotkanet käyttää maakuntakoodeja, HVA-koodit 2023 alkaen
    # Tässä maakuntakoodit jotka vastaavat suunnilleen HVA-alueita
    1: "Uusimaa / HUS-alue",
    2: "Varsinais-Suomen HVA",
    4: "Satakunnan HVA",
    5: "Kanta-Hämeen HVA",
    6: "Pirkanmaan HVA",
    7: "Päijät-Hämeen HVA",
    8: "Kymenlaakson HVA",
    9: "Etelä-Karjalan HVA",
    10: "Etelä-Savon HVA",
    11: "Pohjois-Savon HVA",
    12: "Pohjois-Karjalan HVA",
    13: "Keski-Suomen HVA",
    14: "Etelä-Pohjanmaan HVA",
    15: "Pohjanmaan HVA",
    16: "Keski-Pohjanmaan HVA",
    17: "Pohjois-Pohjanmaan HVA",
    18: "Kainuun HVA",
    19: "Lapin HVA",
    21: "Ahvenanmaa"
}

# =============================================================================
# SOTKANET CLIENT (skills/data-engineering/references/sotkanet-api.md)
# =============================================================================

class SotkanetClient:
    """THL Sotkanet API -asiakas."""
    
    BASE_URL = "https://sotkanet.fi/rest/1.1"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0) Thesis-ML-Analysis",
            "Accept": "application/json"
        })
    
    def get_indicator_data(self, indicator_id: int, years: list, gender: str = "total") -> pd.DataFrame:
        """Hae indikaattorin data."""
        # API käyttää years-parametria toistettuna: years=2020&years=2021
        params = [("indicator", indicator_id), ("genders", gender)]
        for y in years:
            params.append(("years", y))
        
        try:
            response = self.session.get(f"{self.BASE_URL}/json", params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            if not data:
                return pd.DataFrame()
            
            df = pd.DataFrame(data)
            df = df.rename(columns={"region": "region_id", "value": f"ind_{indicator_id}"})
            return df[["region_id", "year", f"ind_{indicator_id}"]]
        except Exception as e:
            print(f"  [!] Virhe haettaessa {indicator_id}: {e}")
            return pd.DataFrame()
    
    def get_regions(self, category: str = "MAAKUNTA") -> dict:
        """Hae alueet nimikartaksi."""
        try:
            r = self.session.get(f"{self.BASE_URL}/regions", timeout=30)
            r.raise_for_status()
            data = r.json()
            
            mapping = {}
            for item in data:
                if category is None or item.get("category") == category:
                    name = item.get("title", {}).get("fi", "")
                    mapping[item["id"]] = name
            return mapping
        except Exception as e:
            print(f"  [!] Alueiden haku epäonnistui: {e}")
            return {}

# =============================================================================
# FEATURE ENGINEERING (skills/ml-modeling/SKILL.md)
# =============================================================================

def create_healthcare_features(df: pd.DataFrame) -> pd.DataFrame:
    """Luo terveysalan piirteet."""
    df = df.copy()
    df = df.sort_values(["region_id", "year"])
    
    # Täytä puuttuvat
    df = df.groupby("region_id").apply(lambda x: x.ffill().bfill()).reset_index(drop=True)
    
    # Ikärakenne
    if 'ind_181' in df.columns and 'ind_175' in df.columns:
        df['elderly_ratio'] = df['ind_181'] / 100
        df['child_ratio'] = df['ind_175'] / 100
    
    # Sairastavuus normalisoitu
    if 'ind_244' in df.columns:
        df['morbidity_normalized'] = df['ind_244'] / 100
    
    # Aikasarjapiirteet
    df['year_since_2017'] = df['year'] - 2017
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
    df['post_covid'] = (df['year'] >= 2022).astype(int)
    
    # Lag-piirteet (skills/ml-modeling referenssien mukaan)
    target_col = f"ind_{TARGET_INDICATOR}"
    if target_col in df.columns:
        df[f'{target_col}_lag1'] = df.groupby('region_id')[target_col].shift(1)
    
    return df

# =============================================================================
# SUOSITUSTEN GENEROINTI (domain logic)
# =============================================================================

def get_recommendation(pct_change: float, trend_23_act: float) -> tuple:
    """Palauta trendi-ikoni ja suositus."""
    if pct_change > 10.0:
        return "↑↑", "KRIITTINEN: Lisää kapasiteettia"
    elif pct_change > 3.0:
        return "↗", "Varmista resurssit, tehosta hoitopolkuja"
    elif pct_change < -10.0:
        return "↓↓", "Sopeutustoimet, palveluverkko"
    elif pct_change < -3.0:
        return "↘", "Resurssien uudelleenkohdentaminen"
    else:
        return "→", "Seuraa tilannetta"

# =============================================================================
# PÄÄOHJELMA
# =============================================================================

def main():
    print("=" * 80)
    print("ESH PALVELUTARPEEN ENNUSTERAPORTTI")
    print("=" * 80)
    
    client = SotkanetClient()
    
    # 1. HAE DATA
    print("\n[1/4] Haetaan dataa Sotkanetistä...")
    
    # Kohdemuuttuja
    target_df = client.get_indicator_data(TARGET_INDICATOR, YEARS)
    if target_df.empty:
        print("VIRHE: Kohdemuuttujan haku epäonnistui.")
        return
    target_df = target_df.rename(columns={f"ind_{TARGET_INDICATOR}": "esh_hoitojaksot"})
    
    merged = target_df.copy()
    
    # Selittävät
    for name, ind_id in FEATURE_INDICATORS.items():
        print(f"  Haetaan {name} (ID {ind_id})...", end=" ", flush=True)
        df = client.get_indicator_data(ind_id, YEARS)
        if not df.empty:
            merged = merged.merge(df, on=["region_id", "year"], how="left")
            print("OK")
        else:
            print("TYHJÄ")
    
    print(f"\n  Yhdistetty data: {merged.shape}")
    
    # 2. FEATURE ENGINEERING
    print("\n[2/4] Luodaan piirteet...")
    data = create_healthcare_features(merged)
    
    # 3. MALLINNA
    print("\n[3/4] Koulutetaan Ridge-malli...")
    
    # Target
    TARGET = "esh_hoitojaksot"
    data = data.dropna(subset=[TARGET])
    data = data.fillna(0)
    
    exclude = ["region_id", "year", TARGET]
    feature_cols = [c for c in data.columns if c not in exclude and pd.api.types.is_numeric_dtype(data[c])]
    
    X = data[feature_cols]
    y = data[TARGET]
    
    model = Ridge(alpha=1.0)
    model.fit(X, y)
    print(f"  Malli koulutettu ({len(X)} riviä, {len(feature_cols)} piirrettä)")
    
    # 4. ENNUSTA 2024-2026
    print("\n[4/4] Generoidaan ennusteet...")
    
    # Hae alueelta
    region_names = client.get_regions("MAAKUNTA")
    if not region_names:
        region_names = HVA_CODES
    
    results = []
    
    for rid in data["region_id"].unique():
        # Viimeisin vuosi (2023)
        last_row = data[data["region_id"] == rid].sort_values("year").iloc[-1]
        
        rname = region_names.get(rid, HVA_CODES.get(rid, f"Alue {rid}"))
        
        # Ennusta iteratiivisesti
        curr = last_row.copy()
        preds = {}
        
        for yr in [2024, 2025, 2026]:
            row = curr.copy()
            row["year"] = yr
            row["year_since_2017"] = yr - 2017
            row["covid_period"] = 0
            row["post_covid"] = 1
            
            # Päivitä lag
            if f"ind_{TARGET_INDICATOR}_lag1" in feature_cols:
                row[f"ind_{TARGET_INDICATOR}_lag1"] = curr[TARGET]
            
            input_X = row[feature_cols].to_frame().T.fillna(0)
            pred = model.predict(input_X)[0]
            preds[yr] = pred
            
            # Seuraava kierros
            curr = row.copy()
            curr[TARGET] = pred
        
        # Trendi
        val_23 = last_row[TARGET]
        val_26 = preds[2026]
        pct_change = ((val_26 - val_23) / val_23) * 100 if val_23 != 0 else 0
        
        trend_icon, rec = get_recommendation(pct_change, val_23)
        
        results.append({
            "Hyvinvointialue": rname,
            "2023": val_23,
            "2024": preds[2024],
            "2026": preds[2026],
            "Trendi": f"{trend_icon} {pct_change:+.1f}%",
            "Toimenpidesuositus": rec
        })
    
    # TULOSTA RAPORTTI
    result_df = pd.DataFrame(results).sort_values("Hyvinvointialue")
    
    print("\n")
    print("=" * 120)
    print("ENNUSTERAPORTTI: ESH Hoitojaksot / 1000 asukasta (2024-2026)")
    print("=" * 120)
    
    # Markdown-taulukko
    print(f"\n| {'Hyvinvointialue':<30} | {'2023 (Tot)':<12} | {'2024 (Enn)':<12} | {'2026 (Enn)':<12} | {'Trendi':<15} | {'Toimenpidesuositus':<35} |")
    print(f"|{'-'*30}|{'-'*13}|{'-'*13}|{'-'*13}|{'-'*16}|{'-'*36}|")
    
    for _, r in result_df.iterrows():
        print(f"| {r['Hyvinvointialue']:<30} | {r['2023']:<12.1f} | {r['2024']:<12.1f} | {r['2026']:<12.1f} | {r['Trendi']:<15} | {r['Toimenpidesuositus']:<35} |")
    
    print("\n" + "=" * 120)
    
    # Tallenna CSV
    result_df.to_csv("hva_ennuste_2024_2026.csv", index=False, encoding="utf-8-sig")
    print("\nTulokset tallennettu: hva_ennuste_2024_2026.csv")

if __name__ == "__main__":
    main()
