import json
import os

import boto3


def download_s3_file(bucket_name, key_name, download_path):
    """Download a file from S3 to the local filesystem."""
    client = boto3.client("s3")
    client.download_file(bucket_name, key_name, download_path)
    return download_path


def lambda_handler(event, context):
    print("Received event: " + json.dumps(event, indent=2))

    bucket_name = os.environ.get("BUCKET_NAME")
    key_name = event.get("key_name", "demo.json")
    local_path = os.path.join("/tmp", os.path.basename(key_name))

    download_s3_file(bucket_name, key_name, local_path)
    print(f"Downloaded s3://{bucket_name}/{key_name} to {local_path}")

    with open(local_path, "r", encoding="utf-8") as f:
        body = f.read()

    print(f"body:{body}")

    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 's3 download success!',
            'bucket': bucket_name,
            'key': key_name,
            'local_path': local_path,
            'content_preview': body[:1024]
        })
    }
