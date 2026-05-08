import json


def lambda_handler(event, context):
    response = {"statusCode": 200, "body": json.dumps("Hello from Lambda!")}
    print("Received event: " + json.dumps(event, indent=2))
    print(f"Response from lambda function: {json.dumps(response, indent=2)}")
    return response
