import json
import logging
import boto3

logger = None
s3 = None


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


def get_data_from_s3_object(bucket_name, key):
    obj = s3.get_object(Bucket=bucket_name, Key=key)
    data = obj["Body"].read().decode("utf-8")

    return data


def lambda_handler(event, context):
    response = {
        "statusCode": 200,
        "body": {},
    }
    global s3
    if logger is None:
        init_logger()
    if s3 is None:
        s3 = boto3.client("s3")

    logger.info(f"Received event: {json.dumps(event)}")

    bucket_name = event.get("bucket_name", "wx-backet")
    key = event.get("key", "demo.json")

    data = get_data_from_s3_object(bucket_name=bucket_name, key=key)
    json_data = json.loads(data)
    logger.info(f"Data from S3 object: {json.dumps(json_data)}")
    step = 3
    jobs = []
    for i in range(0, len(json_data), step):
        slice_list = json_data[i : i + step]
        logger.info(f"Processing slice({i}:{i + step}): {json.dumps(slice_list)}")
        jobs.append(
            {"no": f"{i}:{i+ step}", 
             "waiting": i / step * 10, 
             "data": slice_list
             })
    response["body"] = json.dumps({"jobs": jobs})
    logger.info(f"Response: {json.dumps(response)}")
    return response
