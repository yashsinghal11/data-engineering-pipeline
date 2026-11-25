import boto3
from botocore.client import Config

s3_client = boto3.client(
    "s3",
    endpoint_url="http://localhost:8333",
    aws_access_key_id="admin",
    aws_secret_access_key="secret",
    region_name="us-east-1",
    config=Config(signature_version="s3v4")
)

BUCKET_NAME = "data-lake-practice"

response = s3_client.list_objects_v2(
    Bucket=BUCKET_NAME
)

for obj in response.get("Contents", []):
    print(
        obj["Key"],
        obj["Size"],
        obj["LastModified"]
    )