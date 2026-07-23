import pandas as pd
import os

def run_task1_exploration():
    file_path = "data/raw/ethiopia_fi_unified_data.xlsx"
    ref_path = "data/raw/reference_codes.xlsx"
    
    print("=== TASK 1: DATA EXPLORATION & SCHEMA INSPECTION ===")
    
    # 1. Load Datasets
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Missing primary data file at {file_path}")
    
    xls = pd.ExcelFile(file_path)
    df_data = pd.read_excel(xls, sheet_name=0) # Sheet 1: observations, events, targets
    df_impacts = pd.read_excel(xls, sheet_name=1) # Sheet 2: impact_links
    
    print(f"Successfully loaded {file_path}")
    print(f" - Data Sheet rows/columns: {df_data.shape}")
    print(f" - Impact Links Sheet rows/columns: {df_impacts.shape}")
    
    # 2. Count records by record_type, pillar, source_type, and confidence
    print("\n--- Record Type Breakdown ---")
    if 'record_type' in df_data.columns:
        print(df_data['record_type'].value_counts(dropna=False))
        
    print("\n--- Pillar Breakdown ---")
    if 'pillar' in df_data.columns:
        print(df_data['pillar'].value_counts(dropna=False))
        
    print("\n--- Source Type Breakdown ---")
    if 'source_type' in df_data.columns:
        print(df_data['source_type'].value_counts(dropna=False))
        
    print("\n--- Confidence Level Breakdown ---")
    if 'confidence' in df_data.columns:
        print(df_data['confidence'].value_counts(dropna=False))

    # 3. Identify temporal range of observations
    if 'observation_date' in df_data.columns:
        valid_dates = pd.to_datetime(df_data['observation_date'], errors='coerce')
        print(f"\n--- Temporal Range ---")
        print(f"Earliest observation: {valid_dates.min()}")
        print(f"Latest observation: {valid_dates.max()}")

    # 4. List all unique indicator codes and their coverage
    print("\n--- Unique Indicators & Coverage ---")
    if 'indicator_code' in df_data.columns:
        print(df_data['indicator_code'].value_counts(dropna=False))

    # 5. Review reference codes if available
    if os.path.exists(ref_path):
        ref_xls = pd.ExcelFile(ref_path)
        print(f"\nReference codes sheets available: {ref_xls.sheet_names}")

    print("\n=== Task 1 Exploration Complete ===")

if __name__ == "__main__":
    run_task1_exploration()