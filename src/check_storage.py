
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

# Check available buckets
response = s3_client.list_buckets()

print("Available Buckets:")
for bucket in response["Buckets"]:
    print(bucket["Name"])

# Check objects inside our bucket
objects_response = s3_client.list_objects_v2(
    Bucket="data-lake-practice"
)

print("\nObjects inside bucket:")

for obj in objects_response.get("Contents", []):
    print(obj["Key"])
