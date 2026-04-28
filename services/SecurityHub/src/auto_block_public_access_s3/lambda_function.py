
import boto3
import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

stream_handler = logging.StreamHandler()
stream_fmt = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
stream_handler.setFormatter(stream_fmt)
stream_handler.setLevel(logging.INFO)
logger.addHandler(stream_handler)

def lambda_handler(event, context):
    logger.info(f"event:{json.dumps(event, default=str)}")
    
    findings = event.get("detail", {}).get("findings", [])
    s3_client = boto3.client('s3')
    for f in findings:
        resources = f.get("resources", [])
        
        for r in resources:
            if r.get("type") == "AWS::S3::Bucket":
                bucket_name = r.get("name") or r.get("uid")
                
                if not bucket_name:
                    continue
                
                logger.info(f"Remediating S3 bucket: {bucket_name}")
                
                try:
                    s3_client.put_public_access_block(
                        Bucket=bucket_name,
                        PublicAccessBlockConfiguration={
                            "BlockPublicAcls": True,
                            "IgnorePublicAcls": True,
                            "BlockPublicPolicy": True,
                            "RestrictPublicBuckets":True
                        }
                    )
                    logger.info(f"Successfully remediated S3 bucket: {bucket_name}")
                except Exception as e:
                    logger.error(f"Error remediating S3 bucket {bucket_name}: {str(e)}")
    return {
        'statusCode': 200,
        'body': json.dumps('Successfully remediated S3 buckets')
    }