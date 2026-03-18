import pyodbc
import pandas as pd
from sqlalchemy import create_engine

def load_data(df):
    print("\nLoading data into SQL Server...")
    
    # Connection string using Windows Authentication
    conn_str = (
        "mssql+pyodbc://jarvis/ipl_etl"
        "?driver=ODBC+Driver+17+for+SQL+Server"
        "&trusted_connection=yes"
    )
    
    # Create engine
    engine = create_engine(conn_str)
    
    # Load dataframe into SQL Server table
    df.to_sql(
        name='ipl_matches',
        con=engine,
        if_exists='replace',  # replace table if already exists
        index=False
    )
    
    print(f"✅ Data loaded successfully!")
    print(f"✅ Table 'ipl_matches' created in 'ipl_etl' database")
    print(f"✅ Total records loaded: {len(df)}")

if __name__ == "__main__":
    df = pd.read_csv("../data/matches.csv")
    load_data(df)