import boto3
dynamodb=boto3.resource(
     "dynamodb",
     endpoint_url="http://localhost:8000",
     aws_access_key_id="admin",
     aws_secret_access_key="secret",
     region_name="us-east-1"
)


client=dynamodb.meta.client
response=client.list_tables()

print("Available Tables :",response["TableNames"])