import json

def lambda_handler(event, context):
    print(f"event:{json.dumps(event, default=str)}")
    
    return {
        "statusCode": 200
    }