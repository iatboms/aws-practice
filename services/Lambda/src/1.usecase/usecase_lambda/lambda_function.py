import datetime
import json
import os
import boto3
import urllib
from logger import logger
# 最简单的用例
# 顺便复习下cloudformation的自动部署
class DateEncoder(json.JSONEncoder):
    def default(self, o):
        if self.isinstance(o, datetime.datetime):
            return o.strftime("%Y-%m-%d %H:%M:%S")
        return super().default(o)

def lambda_handler(event, context):
    logger.debug(f"event:{json.dumps(event, cls=DateEncoder)}")
    
    region = os.environ.get("AWS_REGION")
    log_group = urllib.parse.quote(context.log_group_name, safe="")
    log_stream = urllib.parse.quote(context.log_stream_name, safe="")
    log_url = f"https://{region}.console.aws.amazon.com/cloudwatch/home?region={region}#logEventViewer:group={log_group};stream={log_stream}"
    logger.info(f"CloudWatch Log URL: {log_url}")
    
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Hello from Lambda!",
            "log_url": log_url,
        }),
    }