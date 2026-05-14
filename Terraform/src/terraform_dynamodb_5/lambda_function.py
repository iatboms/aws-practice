import json
import boto3
import os
from uuid import uuid4

table = None


def lambda_handler(event, context):

    global table
    if table is None:
        dynamodb = boto3.resource("dynamodb")
        table = dynamodb.Table(os.environ["table_name"])

    table.put_item(Item={"id": str(uuid4()),
                         "date": "2026-05-14",
                         "name": "xixi",
                         "age": 18})


response = {"statusCode": 200, "body": json.dumps(
    "Item inserted successfully!")}
