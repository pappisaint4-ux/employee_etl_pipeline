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
