import pandas as pd
import os
import psycopg2
from datetime import datetime
from config.logging_config import setup_logger

logger=setup_logger(__name__)
BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path=os.path.join(BASE_DIR,"data","gold","weather","daily_summary_data.parquet")
data=pd.read_parquet(path)

logger.info("gold data loaded successfully")
logger.info(f"total records:{len(data)}")
logger.info(f"columns: {data.columns.tolist()}")
print(data.head())
print(data.shape)

def get_db_connection():
     try:
          connection = psycopg2.connect(
          host="localhost",
          database="weather_warehouse",
          user="postgres",
          password="cronlabs@A",
          port=5432
          )

          logger.info("PostgreSQL connection established")
          return connection

     except Exception as e:
          logger.error(f"Database connection failed: {e}")
          raise
     
def load_date_dimension(connection, data):
     cursor = connection.cursor()
     try:
          dates=pd.to_datetime(data["date"])
          date_records=[
               (
                    date.date(),
                    date.day,
                    date.month,
                    date.strftime("%B"),
                    date.quarter,
                    date.year,
                    date.strftime("%A")
               )
               for date in dates
          ]
          query="""
          INSERT INTO dim_date
          (date_key,day,month,month_name,quarter,year,day_of_week)
          VALUES(%s,%s,%s,%s,%s,%s,%s)
          ON CONFLICT (date_key) DO NOTHING;
          """
          cursor.executemany(query,date_records)
          connection.commit()
          logger.info(f"DATE dimension loaded: {len(date_records)} records")
     except Exception:
          connection.rollback()
          logger.exception("failed to load date dimension")
          raise
     finally:
          cursor.close()
          
          
def load_weather_fact(connection,data):
     cursor=connection.cursor()
     try:
          weather_records=[
               (
                    pd.to_datetime(row.date).date(),
                    float(row.average_temperature),
                    float(row.min_temperature),
                    float(row.max_temperature),
                    float(row.total_precipitation)
               )
               for row in data.itertuples(index=False)
          ]
          query="""INSERT INTO fact_weather_daily
               (date_key, average_temperature, min_temperature,
               max_temperature, total_precipitation)
               VALUES (%s, %s, %s, %s, %s)
               ON CONFLICT (date_key) DO UPDATE SET
               average_temperature = EXCLUDED.average_temperature,
               min_temperature = EXCLUDED.min_temperature,
               max_temperature = EXCLUDED.max_temperature,
               total_precipitation = EXCLUDED.total_precipitation"""
                
          cursor.executemany(query,weather_records)
          connection.commit()
          logger.info(f"weather fact loaded: {len(weather_records)} records")
     except Exception:
          connection.rollback()
          logger.exception("Failed to load weather fact")
          raise
     finally:
          cursor.close()
     
if __name__ == "__main__":
     conn = get_db_connection()
     try:
          load_date_dimension(conn,data)
          load_weather_fact(conn,data)
     finally:
          conn.close()
     