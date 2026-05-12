from http import HTTPStatus
import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

logging.getLogger("botocore").setLevel(logging.WARNING)
logging.getLogger("boto3").setLevel(logging.WARNING)
logging.getLogger("requests").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)

stream_handler = logging.StreamHandler()
fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
stream_handler.setFormatter(fmt)
stream_handler.setLevel(logging.DEBUG)
logger.addHandler(stream_handler)


def lambda_handler(event, context):
    
    logging.debug("event: " + json.dumps(event, indent=4))
    
    response = {
        "statusCode": HTTPStatus.OK,
        "body": json.dumps({"message": "Terraform Lambda created successfully!"})
    }
    
    return response
    