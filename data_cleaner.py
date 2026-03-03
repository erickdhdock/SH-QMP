import pandas as pd
import numpy as np

def run(csv_file):
    print(f"Loading data from {csv_file}...\n")
    # 1. Load the data once
    df = pd.read_csv(csv_file)

    # 2. Pass the dataframe through the cleaning pipeline
    # 5.1 - Modifying HH.Marital.Status
    df = clean_marital_status(df)
    
    # 5.2 - Modifying HH.Smokes.Cigs
    df = clean_smoking_status(df)

    # 5.3 - Further Modifications (Age, Spouse Smokes, Diarrhea, ARI, Immunisation)
    df = further_modifications(df)

    # 3. Save the fully cleaned dataset at the very end
    cleaned_file_name = 'cleaned_data.csv'
    df.to_csv(cleaned_file_name, index=False)
    print(f"\nFully cleaned dataset saved as: '{cleaned_file_name}'")
    
    return df

def clean_marital_status(df):
    print("\n--- Running 5.1: Modifying HH.Marital.Status ---")
    id_col = 'ID' 
    corrections = {11: 1, 22: 2, 5: 4}
    
    invalid_rows = df[df['HH.Marital.Status'].isin(corrections.keys())].copy()
    
    if not invalid_rows.empty:
        print(f"Found {len(invalid_rows)} invalid records. Fixing...")
    
    df['HH.Marital.Status'] = df['HH.Marital.Status'].replace(corrections)
    return df

def clean_smoking_status(df):
    print("\n--- Running 5.2: Modifying HH.Smokes.Cigs ---")
    if 'HH.Number.Cigs' in df.columns:
        df['HH.Is.Smoker'] = np.where(df['HH.Number.Cigs'] > 0, 1, 0)
        if 'HH.Smokes.Cigs' in df.columns:
            df = df.drop(columns=['HH.Smokes.Cigs'])
        print("Success: Fixed HH smoking status.")
    return df

def further_modifications(df):
    print("\n--- Running 5.3: Further Modifications ---")
    
    # 1. Child1.Age: Remove negative signs (absolute value)
    if 'Child1.Age' in df.columns:
        # pd.to_numeric ensures it's treated as numbers, just in case there are string artifacts
        df['Child1.Age'] = pd.to_numeric(df['Child1.Age'], errors='coerce').abs()
        print("Fixed: Child1.Age (removed negative signs)")

    # 2. Spouse.Smokes.Cigs: Fix depending on Spouse.Number.Cigs
    if 'Spouse.Number.Cigs' in df.columns:
        df['Spouse.Is.Smoker'] = np.where(df['Spouse.Number.Cigs'] > 0, 1, 0)
        if 'Spouse.Smokes.Cigs' in df.columns:
            df = df.drop(columns=['Spouse.Smokes.Cigs'])
        print("Fixed: Spouse.Smokes.Cigs (created Spouse.Is.Smoker)")

    # 3. Diarrhea: Reclassify 8 > 1, 9 > 1, retain 0
    # Note: Added 'Diarrhoea' spelling just in case, based on your earlier dataset mention
    diarrhea_cols = [c for c in ['Child1.Diarrhea', 'ChildOther.Diarrhea', 'Child1.Diarrhoea', 'ChildOther.Diarrhoea'] if c in df.columns]
    for col in diarrhea_cols:
        df[col] = df[col].replace({8: 1, 9: 1})
    if diarrhea_cols:
        print(f"Fixed: Diarrhea in {diarrhea_cols}")

    # 4. ARI: Combine infections (0, 1 -> 1) and No infection (2 -> 0)
    ari_mapping = {
        0: 1,  # Upper Respiratory -> Yes
        1: 1,  # Lower Respiratory -> Yes
        2: 0   # No Infection -> No
    }
    ari_cols = [c for c in ['Child1.ARI', 'ChildOther.ARI'] if c in df.columns]
    for col in ari_cols:
        df[col] = df[col].replace(ari_mapping)
    if ari_cols:
        print(f"Fixed: ARI in {ari_cols}")

    
    # 5. Immunisation: Reclassify 4 categories into 2
    # Based on data dictionary:
    # 1 (None) & 2 (Partial) -> 0 (Not Adequately Immunised)
    # 3 (All basic excl. Hep) & 4 (All basic) -> 1 (Immunised)
    imm_mapping = {
        1: 0, 
        2: 0, 
        3: 1, 
        4: 1  
    } 
    
    imm_cols = [c for c in ['Child1.Immunisation', 'ChildOther.Immunisation'] if c in df.columns]
    for col in imm_cols:
        df[col] = df[col].replace(imm_mapping)
        
    if imm_cols:
        print(f"Fixed: Immunisation in {imm_cols} (Mapped 1,2->0 and 3,4->1)")

    return df

if __name__ == "__main__":
    cleaned_df = run('variables.csv')