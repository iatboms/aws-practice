import json

def lambda_handler(event, context):
    response = {
        "statusCode": 200,
        "body": json.dumps({"message": "Terraform Lambda created successfully!"})
    }
    print(f"event:{json.dumps(event, indent=4)}")
    
    
    return response