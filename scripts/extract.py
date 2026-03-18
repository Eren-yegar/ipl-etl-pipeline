import pandas as pd

def extract_data():
    print("Extracting data...")
    
    df = pd.read_csv("../data/matches.csv")
    
    print(f"✅ Data extracted successfully!")
    print(f"✅ Total records extracted: {len(df)}")
    print(f"✅ Columns: {list(df.columns)}")
    
    return df

if __name__ == "__main__":
    df = extract_data()
    print(df.head())