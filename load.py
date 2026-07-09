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
