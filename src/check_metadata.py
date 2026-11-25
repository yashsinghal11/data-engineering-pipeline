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
        "object_key": "bronze/weather/ingestion_date=2026-11-25/ingestion_data.json"
 
    }
)

response2 = table.get_item(
    Key={
        "object_key": "silver/weather/processing_date=2026-11-25/weather_cleaned.parquet"
    }
)

response3 = table.get_item(
    Key={
        "object_key": "gold/weather/processing_date=2026-11-25/daily_summary_data.parquet"
    }
)
print(response.get("Item"))
print(response2.get("Item"))
print(response3.get("Item"))