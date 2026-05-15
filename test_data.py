import pandas as pd
import numpy as np
import re

print("Testing data loading...")

try:
    df = pd.read_csv("project data.csv")
    print(f"✓ CSV loaded: {df.shape}")
    print(f"  Columns: {list(df.columns)}")
    
    # Test the preprocessing
    df.columns = df.columns.str.strip()
    print(f"✓ Columns stripped: {len(df.columns)} columns")
    
    # Rename columns
    df = df.rename(columns={
        df.columns[0]: "Age",
        df.columns[1]: "Gender",
        df.columns[2]: "Annual_Income",
        df.columns[3]: "Current_Residence",
        df.columns[4]: "Student",
        df.columns[5]: "Stay_with_family",
        df.columns[6]: "Study_time",
        df.columns[7]: "Hobbies_time",
        df.columns[8]: "Personal_needs",
        df.columns[9]: "Family_time",
        df.columns[10]: "Partner_time",
        df.columns[11]: "Friends_time",
        df.columns[12]: "Health_affect_happiness",
        df.columns[13]: "Overall_Happiness"
    })
    print(f"✓ Columns renamed")
    
    # Test convert function
    def convert_to_midpoint(x):
        if pd.isna(x):
            return np.nan
        x = str(x).lower()
        for word in ["hours", "hour", "hrs", "hr"]:
            x = x.replace(word, "")
        x = x.strip()
        if x == "":
            return np.nan
        if "+" in x:
            try:
                return float(x.replace("+", "").strip())
            except ValueError:
                return np.nan
        if "-" in x:
            try:
                low, high = x.split("-")[0].strip(), x.split("-")[1].strip()
                return (float(low) + float(high)) / 2
            except:
                return np.nan
        try:
            return float(x)
        except:
            return np.nan
    
    time_cols = ["Study_time", "Hobbies_time", "Personal_needs",
                 "Family_time", "Partner_time", "Friends_time"]
    
    for col in time_cols:
        df[col] = df[col].apply(convert_to_midpoint)
    print(f"✓ Time columns converted")
    
    print("\n✓ All tests passed!")
    print(f"Data shape: {df.shape}")
    print(f"\nFirst row sample:")
    print(df.iloc[0])
    
except Exception as e:
    print(f"\n✗ ERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
