
import boto3
import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)
logging.getLogger('botocore').setLevel(logging.WARNING)
logging.getLogger('boto3').setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("requests").setLevel(logging.WARNING)
logging.getLogger("s3transfer").setLevel(logging.WARNING)

stream_handler = logging.StreamHandler()
stream_fmt = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
stream_handler.setFormatter(stream_fmt)
stream_handler.setLevel(logging.INFO)
logger.addHandler(stream_handler)

def lambda_handler(event, context):
    logger.info(f"event:{json.dumps(event, default=str)}")
    
    findings = event.get("detail", {}).get("findings", [])
    s3_client = boto3.client('s3')
    security_hub = boto3.client("securityhub")
    
    region = event.get("region")
    account = event.get("account")
    logger.info(f"Processing findings for account: {account}, region: {region}")
    for f in findings:
        resources = f.get("resources", [])
        # Apply the public access block configuration to the S3 bucket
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
        
        # resolve the finding in Security Hub
        try:
            finding_id = f.get("finding_info", {}).get("uid")
            product_arn = f.get("metadata", {}).get("product", {}).get("uid")
            # Security Hub CSPM的旧版ProductARN不包含v2
            product_arn = product_arn.replace("v2","")
            logger.info(f"Finding ID: {finding_id}, Product ARN: {product_arn}")
            
            if not finding_id:
                logger.warning(f"Missing finding_id or product_arn for finding: {json.dumps(f)}")
                continue

            security_hub.batch_update_findings(
                FindingIdentifiers=[
                    {
                        "Id": finding_id,
                        "ProductArn": product_arn
                    }
                ],
                Workflow={
                    "Status": "RESOLVED"
                }
            )
            logger.info(f"Successfully resolved finding: {finding_id}")
        except Exception as e:
            logger.error(f"Error resolving finding {finding_id}: {str(e)}")
    return {
        'statusCode': 200,
        'body': json.dumps('Successfully remediated S3 buckets')
    }