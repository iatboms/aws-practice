import json


def lambda_handler(event, context):

    response = {
        "statusCode": 200,
        "body": json.dumps("Hello from Lambda!")
    }

    print(f"event: {json.dumps(event, default= str)}")
    for record in event["Records"]:
        print(f"record: {json.dumps(record, default= str)}")

    return response
