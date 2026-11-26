import boto3
import pandas as pd

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:8333",
    aws_access_key_id="admin",
    aws_secret_access_key="secret"
)

bucket = "data-lake-practice"
layer = "gold"


response = s3.list_objects_v2(
    Bucket=bucket,
    Prefix=f"{layer}/"
)

for obj in response.get("Contents", []):
    print(obj["Key"])


key = "gold/weather/processing_date=2026-11-25/daily_summary_data.parquet"

s3.download_file(bucket, key, "daily_summary_data.parquet")

df = pd.read_parquet("daily_summary_data.parquet")

print(df.head())