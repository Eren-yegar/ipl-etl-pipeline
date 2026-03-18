# IPL ETL Pipeline

An end-to-end ETL pipeline built with Python and SQL Server using IPL match data from 2008 to 2022.

## What it does
- Extracts IPL match data from a CSV dataset
- Transforms and cleans the data using Pandas
- Loads the cleaned data into a SQL Server database

## Tech Stack
- Python
- Pandas
- SQL Server
- SQLAlchemy
- PyODBC

## Project Structure
ETL_pipeline/
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md

## How to Run
1. Clone the repository
2. Create a virtual environment
   python -m venv venv
   venv\Scripts\activate
3. Install dependencies
   pip install -r requirements.txt
4. Add matches.csv to the data/ folder
5. Run the pipeline
   cd scripts
   python main.py

## Data Source
IPL Matches Dataset from Kaggle (2008-2021)