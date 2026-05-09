import json
import os

import boto3

def lambda_handler(event, context):
    print("Received event: " + json.dumps(event, indent=2))
    client = boto3.client("s3")
    
    bucket_name = os.environ.get("BUCKET_NAME")
    key_name = "demo.json"
    data = client.get_object(Bucket=bucket_name, Key=key_name)
    body = data["Body"].read().decode("utf-8")
    print(f"body:{body}")
    
    
    return {
        'statusCode': 200,
        'body': json.dumps('s3 access success!')
    }