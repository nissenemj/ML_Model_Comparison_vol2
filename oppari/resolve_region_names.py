import pandas as pd
import requests
import json

# 1. Get unique IDs from data
try:
    df = pd.read_csv('data/processed/merged_indicators.csv')
    if 'region' in df.columns: df = df.rename(columns={'region': 'region_id'})
    unique_ids = sorted(df['region_id'].unique().tolist())
    print(f"Unique Region IDs in data: {unique_ids}")
except Exception as e:
    print(f"Could not read data: {e}")
    unique_ids = []

# 2. Try to fetch names
print("\nFetching region names...")
url = "https://sotkanet.fi/rest/1.1/regions"
try:
    r = requests.get(url, verify=False, timeout=10) # Verify=False to avoid SSL issues
    print(f"Status Code: {r.status_code}")
    if r.status_code == 200:
        data = r.json()
        print(f"Regions received: {len(data)}")
        
        # Create map
        id_map = {}
        for item in data:
            id_map[item['id']] = item['title']['fi']
            
        # Print matches
        print("\n--- MATCHED REGIONS ---")
        for rid in unique_ids:
            name = id_map.get(rid, "UNKNOWN")
            print(f"ID {rid}: {name}")
            
    else:
        print("Failed to fetch regions.")
        print(r.text[:200])
except Exception as e:
    print(f"Error fetching: {e}")
