import boto3
from botocore.config import Config
import datetime
import os
from config.logging_config import setup_logger


logger=setup_logger("upload clean_Data")

BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL_FILE = os.path.join(BASE_DIR, "data", "gold", "weather", "daily_summary_data.parquet")
BUCKET_NAME="data-lake-practice"
ENDPOINT_URL="http://localhost:8333"

s3_client=boto3.client(
     "s3",
     endpoint_url=ENDPOINT_URL,
     aws_access_key_id="admin",
     aws_secret_access_key="secret",
     config=Config(signature_version="s3v4"),
     region_name="us-east-1"

)

dynamodb=boto3.resource(
     "dynamodb",
     endpoint_url="http://localhost:8000",
     aws_access_key_id="admin",
     aws_secret_access_key="secret",
     region_name="us-east-1"
)
metadata_table=dynamodb.Table("ingestion_metadata")
processing_date = datetime.date.today().isoformat()
OBJECT_KEY=f"gold/weather/processing_date={processing_date}/daily_summary_data.parquet"

try:
     if not os.path.isfile(LOCAL_FILE):
         raise FileNotFoundError(LOCAL_FILE)
     logger.info(" file upload started")
     s3_client.upload_file(
          LOCAL_FILE,BUCKET_NAME,OBJECT_KEY
     )
     
     logger.info("gold data uploaded successfully")
     logger.info("Bucket: %s", BUCKET_NAME)
     logger.info("Object key: %s", OBJECT_KEY)
     
     response=s3_client.head_object(
          Bucket=BUCKET_NAME,
          Key=OBJECT_KEY
     )
     logger.info("object verified successfully !")
     metadata={
          "object_key":OBJECT_KEY,
          "bucket_name":BUCKET_NAME,
          "created_at":datetime.datetime.now().isoformat(),
          "source":"Open-Meteo",
          "layer":"gold",
          "file_format":"PARQUET",
          "status":"SUCCESS",
          "processing_date": processing_date
     }
     metadata_table.put_item(
          Item=metadata
     )
     logger.info("gold metadata stored successfully in DynamoDB")
except Exception:
     logger.exception("file upload failed ")
     raise
     
     
