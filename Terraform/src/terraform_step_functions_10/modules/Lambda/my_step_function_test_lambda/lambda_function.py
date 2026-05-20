import json

def lambda_handler(event, context):
    print(f"event:{json.dumps(event, default=str)}")
    
    response = {
        "statusCode": 200,
        "body": json.dumps({
            "msg": "test for stepfunctions"
        })
    }