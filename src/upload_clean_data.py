import os
import pandas as pd
from src.clean_data import clean_df
from config.logging_config import setup_logger
logger=setup_logger(__name__)
try:
     BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


     SILVER_DIR=os.path.join(BASE_DIR,"data/silver/weather")

     os.makedirs(SILVER_DIR ,exist_ok=True)


     PARQUET_FILE=os.path.join(SILVER_DIR,"weather_cleaned.parquet")
     logger.info("silveer data saving started ")
     clean_df.to_parquet(PARQUET_FILE,index=False)
     logger.info("parquet file saved successfully")
     logger.info("file path :%s",PARQUET_FILE)
     logger.info("total records saved : %s",len(clean_df))
except Exception:
     logger.exception("failed to save cleaned data in silver layer")
     raise
