import pandas as pd
import sys

print("Pandas version:", pd.__version__)

try:
    df = pd.read_csv('data/processed/merged_indicators.csv')
    print("CSV Columns:")
    for c in df.columns:
        print(c)
except Exception as e:
    print("CSV failed:", e)

print("-" * 20)

try:
    # force engine if needed, though 'auto' is default
    df = pd.read_parquet('data/processed/raw_indicators.parquet')
    print("\nParquet Columns:")
    for c in df.columns:
        print(c)
except Exception as e:
    print("Parquet failed:", e)
