import pandas as pd
from sqlalchemy import create_engine, text
from datetime import datetime
from dotenv import load_dotenv
import logging
import sys
import os

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('sample.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

load_dotenv()

def ingest():
    logger.info("INGESTING RAW DATA...")
    try:
        df = pd.read_csv("employees_messy_dataset.csv")
        logger.info(f"Raw data ingested. File contains {df.shape[0]} rows and {df.shape[1]} columns")
        return df
    
    except FileNotFoundError:
        logger.error("File not found!")
        raise

    except Exception as e:
        logger.error(f"Data ingestion failed: {e}")
        raise

def transform(df):
    logger.info("DATA TRANSFORMATION STARTED...")
    try:
        df["name"] = df["name"].fillna("unknown")
        df["name"] = df["name"].str.strip().str.title()
        df["department"] = df["department"].str.upper()
        df["age"] = df["age"].astype(str).str.replace("twenty eight", "28")
        df["age"] = pd.to_numeric(df["age"], errors="coerce")
        df["city"] = df["city"].str.title()
        df["start_date"] = df["start_date"].astype(str).str.replace("/", "-", regex=False)
        df["start_date"] = pd.to_datetime(df["start_date"], errors="coerce")
        df["salary"] = df["salary"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False)
        df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

        average_age = df["age"].median()
        df["age"] = df["age"].fillna(average_age)
        df["salary"] = df["salary"].fillna( df.groupby("department")["salary"].transform("mean"))
        df["city"] = df["city"].fillna("Unknown")

        df = df.drop_duplicates(subset=["name", "department", "age", "salary", "city", "start_date"]).reset_index(drop=True)
        df.columns = df.columns.str.lower()
        return df

    except Exception as e:
        logger.error(f"Transformation failed: {e}")
        raise

def validate_dataframe(df, stage_name):
    logger.info("VALIDATING DATAFRAME...")
    if df.shape[0] == 0:
        raise ValueError("No rows to load!")
    
    negative_value = (df["salary"] < 0).sum()
    if negative_value > 0:
        raise ValueError(f"Salary column has {negative_value} negative values")
    
    critical_columns = ["name", "department", "age", "city", "salary"]
    for col in critical_columns:
        null_count = df[col].isnull().sum()
        if null_count > 0:
            raise ValueError(f"{col} columns have {null_count} nulls")
        
    if df.shape[0] < 10:
        logger.warning(f"File has only {df.shape[0]} rows- abnormally low")

    logger.info("DataFrame Validation complete!")
    return df

def validate(df):
    logger.info("VALIDATING CLEANED DATA...")
    try:
        validate_dataframe(df, "cleaned_data")
        return df
    
    except ValueError as e:
        logger.error(f"{e}")
        raise

    except Exception as e:
        logger.error(f"Data validation failed: {e}")
        raise


def load(df):
    logger.info("LOADING INTO POSTGRESQL...")
    try:
        engine = create_engine(f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")

        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        logger.info("Connected to PostgreSQL successfully")

        df.to_sql('employees', con=engine, if_exists='replace', index=False)
        logger.info(f"Loaded {df.shape[0]} rows into employees table")

        with engine.connect() as conn:
            db_count = conn.execute(text("SELECT COUNT(*) FROM employees")).fetchone()[0]

        if db_count != df.shape[0]:
            raise ValueError(f"LOAD MISMATCH: Sent {df.shape[0]} rows but database has {db_count}!")

        logger.info(f"Rows in database: {db_count}")

    except Exception as e:
        logger.error(f"Load failed: {e}")
        raise

def run_pipeline():
    start_time = datetime.now()
    logger.info("=" * 55)
    logger.info(f"PIPELINE STARTED at {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 55)

    try:
        df = ingest()
        df = transform(df)
        df = validate(df)
        load(df)

        end_time = datetime.now()
        duration = (end_time - start_time).seconds
        logger.info("=" * 55)
        logger.info(f"PIPELINE COMPLETE in {duration}s")
        logger.info("=" * 55)

    except Exception as e:
        logger.error("=" * 55)
        logger.error(f"PIPELINE FAILED: {e}")
        logger.error("=" * 55)
        sys.exit(1)  

if __name__ == "__main__":
    run_pipeline()
