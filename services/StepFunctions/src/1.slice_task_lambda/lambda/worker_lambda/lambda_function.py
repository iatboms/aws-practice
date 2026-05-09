import json
import logging

logger = None


def init_logger():
    global logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    stream_handler = logging.StreamHandler()
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    stream_handler.setFormatter(formatter)
    stream_handler.setLevel(logging.INFO)
    logger.addHandler(stream_handler)


def lambda_handler(event, context):
    if logger is None:
        init_logger()
        
    response = {
        "statusCode": 200,
        "body": json.dumps(
            {"message": "Worker Lambda received the event successfully"}
        ),
    }
    
    
    logger.info(f"Received event: {json.dumps(event)}")

    return response
