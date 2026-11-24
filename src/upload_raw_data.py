import boto3
from botocore.client import Config
import datetime
import os
from config.logging_config import setup_logger


logger=setup_logger("upload_raw_data")

BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


LOCAL_FILE=os.path.join(BASE_DIR,"data","ingestion_data.json")
BUCKET_NAME="data-lake-practice"
ENDPOINT_URL="http://localhost:8333"
INGESTION_DATE=datetime.datetime.now().strftime("%Y-%m-%d")

OBJECT_KEY=f"bronze/weather/ingestion_date={INGESTION_DATE}/ingestion_data.json"

s3_client=boto3.client(
     "s3",
     endpoint_url=ENDPOINT_URL,
     aws_access_key_id="admin",
     aws_secret_access_key="secret",
     region_name="us-east-1",
     config=Config(signature_version="s3v4")
)


def upload_raw_data():
     try:
          if not os.path.exists(LOCAL_FILE):
               logger.error("FILE NOT FOUND: %s",LOCAL_FILE)
               raise FileNotFoundError(LOCAL_FILE)
          logger.info("UPLOAD started ")
          s3_client.upload_file(LOCAL_FILE,BUCKET_NAME,OBJECT_KEY)
          logger.info("raw data uploaded successfully to s3://%s/%s",
                      BUCKET_NAME,OBJECT_KEY)
     except Exception:
          logger.exception("BRONZE data upload Fialed")
          raise

if __name__=="__main__":
     upload_raw_data()
