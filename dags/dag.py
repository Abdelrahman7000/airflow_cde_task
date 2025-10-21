import time

from datetime import datetime, timedelta
from airflow.decorators import dag, task
from extract_load import fetch_data, load_data


default_args = {
    'owner' : 'Abdelrahman'
}

@dag(dag_id='Extract_Load',
     description = 'Download the data and load it into a database',
     default_args = default_args,
     start_date = datetime(2025, 10, 7),
     schedule = '@once',
     tags = ['xcom', 'python', 'taskflow_api'])
def passing_data_with_taskflow_api():

    # Download the data
    @task
    def get_data():
        return fetch_data('https://dumps.wikimedia.org/other/pageviews/2025/2025-10/pageviews-20251001-000000.gz')

    # Load the data into the database
    @task
    def load_to_db(df):
        load_data(df)
    
    # Set the task dependencies
    load_to_db(get_data())

# Instantiate the DAG
dag = passing_data_with_taskflow_api()


