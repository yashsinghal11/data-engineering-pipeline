
from src.spark_session import daily_summary_df
import os
import pandas as pd

from config.logging_config import setup_logger

logger = setup_logger(__name__)

try:
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    GOLD_DIR = os.path.join(BASE_DIR, "data/gold/weather")
    os.makedirs(GOLD_DIR, exist_ok=True)

    PARQUET_FILE = os.path.join(
        GOLD_DIR,
        "daily_summary_data.parquet"
    )

    logger.info("Gold data saving started")

    # Convert Spark DataFrame into Pandas DataFrame
    pandas_df = daily_summary_df.toPandas()

    # Save Pandas DataFrame as Parquet
    pandas_df.to_parquet(
        PARQUET_FILE,
        index=False
    )

    logger.info("Parquet file saved successfully")
    logger.info("File path: %s", PARQUET_FILE)
    logger.info("Total records saved: %s", len(pandas_df))

except Exception:
    logger.exception("Failed to load data into gold layer")
    raise
