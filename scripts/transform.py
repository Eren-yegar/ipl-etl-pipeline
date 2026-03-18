import pandas as pd

def transform_data(df):
    print("\nTransforming data...")
    
    # 1. Drop rows where winner is missing (no result matches)
    df = df.dropna(subset=['winner'])
    print(f"Removed no-result matches. Records remaining: {len(df)}")
    
    # 2. Fill missing values
    df['city'] = df['city'].fillna('Unknown')
    df['method'] = df['method'].fillna('Normal')
    print("Filled missing values")
    
    # 3. Extract year from date
    df['year'] = pd.to_datetime(df['date']).dt.year
    print("Extracted year from date")
    
    # 4. Add toss advantage column (did toss winner win the match?)
    df['toss_match_winner'] = df['toss_winner'] == df['winner']
    print("Added toss advantage column")
    
    # 5. Keep only relevant columns
    df = df[['id', 'season', 'year', 'city', 'date', 'team1', 'team2',
             'toss_winner', 'toss_decision', 'toss_match_winner',
             'winner', 'result', 'result_margin', 'player_of_match',
             'venue', 'method']]
    print("Selected relevant columns")
    
    # 6. Rename columns for clarity
    df = df.rename(columns={
        'id': 'match_id',
        'result_margin': 'win_margin',
        'player_of_match': 'best_player'
    })
    print("Renamed columns")

    print(f"\nTransformation complete! Final records: {len(df)}")
    print(f"Final columns: {list(df.columns)}")
    
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/matches.csv")
    transformed_df = transform_data(df)
    print(transformed_df.head())