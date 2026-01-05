import pandas as pd
import numpy as np
from sklearn.linear_model import Ridge
import requests
import warnings
import time

warnings.filterwarnings('ignore')

# --- CONFIG ---
INDICATORS = {
    'esh_hoitojaksot': 2846,
    'vaesto': 127,
    'vaesto_65plus': 181,
    'vaesto_0_14': 175,
    'muuttoliike': 178,
    'sairastavuusindeksi': 5641,
    'kuolleisuus': 186
}
YEARS = list(range(2015, 2024))

def fetch_sotkanet(indicator_id, years):
    url = "https://sotkanet.fi/rest/1.1/json"
    # Build query string manually to ensure correct format: years=2020&years=2021...
    query = f"?indicator={indicator_id}&genders=total"
    for y in years:
        query += f"&years={y}"
    
    full_url = url + query
    try:
        r = requests.get(full_url, timeout=30)
        r.raise_for_status()
        data = r.json()
        if not data: return pd.DataFrame()
        df = pd.DataFrame(data)
        # Rename
        rename_map = {'region': 'region_id', 'indicator': 'indicator_id', 'value': 'value'}
        df = df.rename(columns=rename_map)
        return df[['region_id', 'year', 'value']]
    except Exception as e:
        print(f"Failed to fetch {indicator_id}: {e}")
        return pd.DataFrame()

def get_data():
    print("Fetching data from Sotkanet...")
    dfs = []
    for name, ind_id in INDICATORS.items():
        print(f"  {name}...", end=" ", flush=True)
        df = fetch_sotkanet(ind_id, YEARS)
        if not df.empty:
            df = df.rename(columns={'value': name})
            dfs.append(df)
            print("OK")
        else:
            print("Empty")
            
    if not dfs:
        return None
        
    # Merge all
    merged = dfs[0]
    for df in dfs[1:]:
        merged = merged.merge(df, on=['region_id', 'year'], how='outer')
        
    return merged

def get_region_names():
    # Hardcoded mapping based on standard Finnish ISO-like codes/Maakunnat
    # Hyvinvointialueet mostly follow these.
    mapping = {
        1: "Uusimaa", # Often aggregate in older data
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
    return mapping

def create_features(df):
    df = df.copy()
    df = df.sort_values(['region_id', 'year'])
    
    # Fill gaps softly
    df = df.groupby('region_id').apply(lambda x: x.ffill().bfill()).reset_index(drop=True)
    
    # Features
    if 'vaesto_65plus' in df.columns and 'vaesto_0_14' in df.columns:
        df['aging_index'] = df['vaesto_65plus'] / df['vaesto_0_14'].replace(0, np.nan)
        
    df['year_since_2015'] = df['year'] - 2015
    df['covid_period'] = df['year'].isin([2020, 2021]).astype(int)
    df['post_covid'] = (df['year'] >= 2022).astype(int)
    
    # Lags
    for col in ['esh_hoitojaksot', 'sairastavuusindeksi', 'kuolleisuus']:
        if col in df.columns:
            df[f'{col}_lag1'] = df.groupby('region_id')[col].shift(1)
            # Simple fill for lag: backfill first value to avoid losing 2016 prediction capability
            # But correct way for ML is dropna. Ridge needs valid inputs.
    
    # Interaction
    if 'vaesto_65plus' in df.columns and 'sairastavuusindeksi' in df.columns:
        df['elderly_x_morbidity'] = df['vaesto_65plus'] * df['sairastavuusindeksi'] / 100
        
    return df

def main():
    # 1. Get Data
    df = get_data()
    if df is None:
        # Fallback to local if fetch fails completely (internet issue)
        print("Fetching failed. Trying local subset...")
        try:
            df = pd.read_csv('data/processed/merged_indicators.csv')
            if 'region' in df.columns: df = df.rename(columns={'region': 'region_id'})
            # Map columns to expected names if possible
            col_map = {'esh_target': 'esh_hoitojaksot', 'mortality': 'kuolleisuus', 'population': 'vaesto'}
            df = df.rename(columns=col_map)
            print("Loaded local dataset.")
        except:
            print("No data available.")
            return

    # 2. Process
    df = create_features(df)
    
    # 3. Train
    TARGET = 'esh_hoitojaksot'
    if TARGET not in df.columns:
        print(f"Target {TARGET} not found.")
        return
        
    # Drop rows where Target is NaN (can't learn)
    df = df.dropna(subset=[TARGET])
    
    # Fill feature NaNs with 0 (e.g. first years of lag)
    # In rigorous ML we drop initial years, but for Ridge 0-fill is often acceptable baseline
    # or better: forward fill/mean fill.
    df = df.fillna(0)
    
    exclude = ['region_id', 'year', TARGET]
    numerics = [c for c in df.columns if c not in exclude and pd.api.types.is_numeric_dtype(df[c])]
    
    X = df[numerics]
    y = df[TARGET]
    
    model = Ridge()
    model.fit(X, y)
    
    # 4. Predict 2024-2026
    r_map = get_region_names()
    results = []
    
    for rid in df['region_id'].unique():
        # Only major regions (HVA codes usually < 1000 or specific set? Sotkanet has many region types)
        # We assume dataset contains HVAs.
        
        # Take latest actual year
        last_row = df[df['region_id'] == rid].sort_values('year').iloc[-1]
        
        # Predict iterative
        # Simplification: use static features + trend for lags
        
        # We just predict 2024 based on 2023 values (lag1 = 2023 value)
        # For 2025, lag1 = 2024 prediction
        
        curr = last_row.copy()
        
        preds = {}
        for yr in [2024, 2025, 2026]:
            row = curr.copy()
            row['year'] = yr
            row['year_since_2015'] = yr - 2015
            row['covid_period'] = 0
            row['post_covid'] = 1
            
            # Note: numeric_cols variable needs to be accessible
            numeric_cols = numerics 

            # Update Lag1 from previous step (curr is prev year)
            if 'esh_hoitojaksot_lag1' in numeric_cols:
                 row['esh_hoitojaksot_lag1'] = curr[TARGET] 
            
            # Construct X vector
            # Fill missing with static
            for c in numeric_cols:
                if c not in row:
                    row[c] = curr[c] # Naive static
            
            input_X = row[numeric_cols].to_frame().T
            input_X = input_X.fillna(0)
            pred = model.predict(input_X)[0]
            preds[yr] = pred
            
            # Prepare next step
            curr = row.copy()
            curr[TARGET] = pred
            
        r_name = r_map.get(rid, f"Alue {rid}") # Fallback to ID
        
        # Calculate Trend
        pred_23 = last_row[TARGET]
        pred_24 = preds[2024]
        pred_26 = preds[2026]
        
        diff_26_23 = pred_26 - pred_23
        pct_change = (diff_26_23 / pred_23) * 100 if pred_23 != 0 else 0
        
        # Determine Recommendation
        trend_arrow = "→"
        rec = "Seuraa tilannetta"
        
        if pct_change > 10.0:
            trend_arrow = "↑↑"
            rec = "KRIITTINEN: Merkittävä kysynnän kasvu"
        elif pct_change > 2.0:
            trend_arrow = "↗"
            rec = "Varmista resurssit, hoitopolkujen tehostus"
        elif pct_change < -10.0:
            trend_arrow = "↓↓"
            rec = "Merkittävä lasku: Rakenteelliset muutokset"
        elif pct_change < -2.0:
            trend_arrow = "↘"
            rec = "Sopeuta kapasiteettia, resurssien uudelleenkohdennus"
            
        results.append({
            'Alue': r_name,
            '2023_Act': pred_23,
            '2024_Pred': pred_24,
            '2026_Pred': pred_26,
            'Trendi': f"{trend_arrow} {pct_change:+.1f}%",
            'Suositus': rec
        })
        
    # Output Table
    res_df = pd.DataFrame(results)
    # Sort by Name for list
    res_df = res_df.sort_values('Alue')
    
    print("\n" + "="*120)
    print("ENNUSTERAPORTTI HYVINVOINTIALUEILLE 2024-2026 (ESH Hoitojaksot / 1000 as)")
    print("="*120)
    # Markdown compatible format output
    print(f"| {'Hyvinvointialue':<25} | {'2023 (Tot)':<10} | {'2024 (Enn)':<10} | {'2026 (Enn)':<10} | {'Trendi (3v)':<15} | {'Toimenpidesuositus':<40} |")
    print(f"|{'---':<25} |{'---':<10} |{'---':<10} |{'---':<10} |{'---':<15} |{'---':<40} |")
    
    for i, r in res_df.iterrows():
        print(f"| {r['Alue']:<25} | {r['2023_Act']:<10.1f} | {r['2024_Pred']:<10.1f} | {r['2026_Pred']:<10.1f} | {r['Trendi']:<15} | {r['Suositus']:<40} |")
    print("="*120)

if __name__ == "__main__":
    main()
