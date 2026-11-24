import boto3

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:8000",
    aws_access_key_id="admin",
    aws_secret_access_key="secret",
    region_name="us-east-1"
)
table = dynamodb.Table("ingestion_metadata")

response = table.get_item(
    Key={
        "object_key": "bronze/weather/ingestion_date=2026-11-24/ingestion_data.json"
    }
)

print(response.get("Item"))
