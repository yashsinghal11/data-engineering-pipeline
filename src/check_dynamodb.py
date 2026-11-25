import boto3

dynamodb = boto3.client(
    "dynamodb",
    endpoint_url="http://localhost:8000",
    aws_access_key_id="admin",
    aws_secret_access_key="secret",
    region_name="us-east-1"
)

# Create table
response = dynamodb.create_table(
    TableName="ingestion_metadata",
    KeySchema=[
        {
            "AttributeName": "object_key",
            "KeyType": "HASH"
        }
    ],
    AttributeDefinitions=[
        {
            "AttributeName": "object_key",
            "AttributeType": "S"
        }
    ],
    BillingMode="PAY_PER_REQUEST"
)

# Wait until table is active
waiter = dynamodb.get_waiter("table_exists")
waiter.wait(TableName="ingestion_metadata")

print("Tables:", dynamodb.list_tables()["TableNames"])