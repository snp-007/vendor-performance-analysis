import pandas as pd
import os
from sqlalchemy import create_engine
import time

from logger_config import get_logger

logger = get_logger("ingestion_db", "ingestion_db.log")

engine = create_engine("sqlite:///inventory.db")


def ingest_db(df, table_name, engine):
    """
    This function ingests dataframe into database table
    """
    logger.info(f"Ingesting table: {table_name}")
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    logger.info(f"Successfully ingested {table_name}")


def load_raw_data():
    """
    This function loads CSVs into DataFrames and ingests them into SQLite.
    """
    start = time.time()

    for file in os.listdir("data"):
        if file.endswith(".csv"):
            logger.info(f"Reading {file}")

            df = pd.read_csv(os.path.join("data", file))

            ingest_db(df, file[:-4], engine)

    end = time.time()

    logger.info("----------- Ingestion Complete -----------")
    logger.info(f"Total time taken: {(end - start)/60:.2f} minutes")


if __name__ == "__main__":
    load_raw_data()