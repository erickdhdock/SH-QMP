import pandas as pd

def calculate_demographics(csv_file):
    # 1. Load the data
    df = pd.read_csv(csv_file)
    
    # 2. Define Class A and Class B based on Child1.Diarrhea
    # (Adjust column name if it uses the 'Child1.Diarrhoea' spelling)
    class_a = df[df['Child1.Diarrhea'] == 1]
    class_b = df[df['Child1.Diarrhea'] == 0]
    
    # 3. Create a helper function to calculate and print stats for a given group
    def print_stats(group_data, class_name):
        print(f"========================================")
        print(f" STATISTICS FOR {class_name}")
        print(f"========================================\n")
        
        # --- Helper for Numeric Variables ---
        def print_numeric(column):
            if column in group_data.columns:
                data = group_data[column].dropna() 
                if not data.empty:
                    print(f"--- {column} ---")
                    print(f"Range:      {data.min()} to {data.max()}")
                    print(f"Average:    {data.mean():.2f}")
                    print(f"Dispersion: {data.std():.2f} (Standard Deviation)\n")
                else:
                    print(f"--- {column} ---\nNo valid numeric data available.\n")
            else:
                 print(f"--- {column} ---\nColumn not found in dataset.\n")

        # --- Helper for Categorical Variables ---
        def print_categorical(column):
            if column in group_data.columns:
                print(f"--- {column} ---")
                counts = group_data[column].value_counts()
                pcts = group_data[column].value_counts(normalize=True) * 100
                
                for val in counts.index:
                    # 'val' keeps the raw integer or string exactly as it is in the CSV
                    count = counts[val]
                    pct = pcts[val]
                    print(f"{val}: {count} ({pct:.1f}%)")
                print("\n")
            else:
                 print(f"--- {column} ---\nColumn not found in dataset.\n")

        # ---------------------------------------------------------
        # GENERATE STATISTICS
        # ---------------------------------------------------------
        
        # Numeric Variables (Range, Average, Dispersion)
        numeric_vars = [
            'HH.Age', 
            'Child1.Age', 
            'Child.Number'
        ]
        
        for var in numeric_vars:
            print_numeric(var)

        # Categorical Variables (Counts, Percentages)
        # Note: Check these column names against your actual CSV headers! 
        # I guessed standard naming conventions for the new variables based on your prompt.
        categorical_vars = [
            'HH.Sex',
            'Child1.Sex',
            'HH.Marital.Status',
            'HH.Education',
            'Residence',
            'Water.Treatment',
            'Water.Source',
            'Safe.Sanitation',
            'Soap',
            'Household_Wealth'
        ]
        
        for var in categorical_vars:
            print_categorical(var)

    # 4. Run the calculations for both classes
    print_stats(class_a, "CLASS A (Child1.Diarrhea == 1)")
    print_stats(class_b, "CLASS B (Child1.Diarrhea == 0)")

# --- Run the script ---
if __name__ == "__main__":
    calculate_demographics('cleaned_data.csv')