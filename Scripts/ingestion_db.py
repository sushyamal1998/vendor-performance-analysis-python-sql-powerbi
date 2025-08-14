import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename = "logs/ingestion.log",
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    filemode = "a"
)
engine = create_engine('sqlite:///INVENTORY.DB')


def ingest_db(df,table_name,engine):
    """this function will ingest the dataframe into database table"""
    df.to_sql(table_name, con = engine, if_exists = "replace", index = False,chunksize=1000,method = "multi")

def load_raw_data():
    """this function will load the csv as dataframe and ingest into db"""
    start = time.time()
    for file in os.listdir("Data"):
        if file.endswith(".csv"):
            df = pd.read_csv("Data/"+file)
            logging.info(f"Ingestion {file} in db")
            ingest_db(df, file[:-4], engine)
    end = time.time()
    total_time = (end - start)/60
    logging.info("---------Ingestion complete------")
    logging.info(f"\nTotal time taken: {total_time} minutes")

if __name__=="__main__":
    load_raw_data()