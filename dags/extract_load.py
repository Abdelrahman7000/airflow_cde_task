import requests
import gzip
import io
import pandas as pd
import logging 
from sqlalchemy import *

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Optional: raise an error for bad status

        compressed_file = io.BytesIO(response.content)
    
        with gzip.GzipFile(fileobj=compressed_file) as decompressed_file:
            # Read using whitespace separator and define column names
            df = pd.read_csv(
                decompressed_file,
                sep=r'\s+',
                header=None,
                names=['language', 'title', 'views', 'bytes'],
                engine='python'
            )

        # Display the DataFrame
        df= df[df['title'].isin(['Google','Microsoft','Amazon','Apple','Facebook'])]
        logging.info(f'Data fetched successfully with {len(df)} records.')
        return df[['title', 'views']]

    except Exception as e:
        logging.error(f'There is an error while fetching the data, {e}')


def load_data(df):
    # Connection string uses the service name 'postgres_db' as the host
    DB_HOST = 'airflow-task_39baa0-postgres-1'
    DB_PORT = 5432
    DB_NAME = 'staging_db'
    DB_USER = 'postgres'
    DB_PASS = 'postgres'

    try:
        engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')
        logging.info("Connecting to Postgres...")
        # Load the DataFrame into a table named 'page_views'
        df.to_sql('page_views', engine, if_exists='replace', index=False)
        logging.info("Data successfully loaded into 'page_views' table.")
    
    except Exception as e:
        logging.error(f'There is an error while loading the data, {e}')

if __name__ == "__main__":
    data=fetch_data('https://dumps.wikimedia.org/other/pageviews/2025/2025-10/pageviews-20251001-080000.gz')
    load_data(data)