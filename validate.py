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
