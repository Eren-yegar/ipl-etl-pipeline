from extract import extract_data
from transform import transform_data
from load import load_data

def main():
    print("=" * 50)
    print("   IPL ETL PIPELINE STARTING...")
    print("=" * 50)
    
    # Step 1 - Extract
    raw_df = extract_data()
    if raw_df is None:
        print("Pipeline failed at Extract stage")
        return
    
    # Step 2 - Transform
    transformed_df = transform_data(raw_df)
    if transformed_df is None:
        print("Pipeline failed at Transform stage")
        return
    
    # Step 3 - Load
    load_data(transformed_df)
    
    print("\n" + "=" * 50)
    print("ETL PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 50)

if __name__ == "__main__":
    main()