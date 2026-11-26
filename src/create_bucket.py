import boto3
from botocore.exceptions import ClientError

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:8333",
    aws_access_key_id="admin",
    aws_secret_access_key="secret",
    region_name="us-east-1"
)

bucket_name = "data-lake-practice"

try:
    s3.head_bucket(Bucket=bucket_name)
    print("Bucket already exists")

except ClientError as e:
    error_code = e.response["Error"]["Code"]

    if error_code in ["404", "NoSuchBucket"]:
        s3.create_bucket(Bucket=bucket_name)
        print("Bucket created successfully")

    else:
        raise