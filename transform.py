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
