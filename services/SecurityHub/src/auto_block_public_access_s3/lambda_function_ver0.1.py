import boto3
import json


def lambda_handler(event, context):
    print(f"event:{json.dumps(event, default=str)}")
    
    s3 = boto3.client("s3")
    security_hub  = boto3.client("securityhub")
    
    region = event.get("region")
    account = event.get("account")
    findings = event.get("detail", {}).get("findings", [])
    print(f"Processing findings for account:{account}, region:{region}")

    for f in findings:
        resources = f.get("resources", [])

        for r in resources:
            if r.get("type") == "AWS::S3::Bucket":
                bucket_name = r.get("name") or r.get("uid")

                if not bucket_name:
                    continue
                
                print(f"Remediating s3 bucket:{bucket_name}")

                try:
                    s3.put_public_access_block(
                        Bucket=bucket_name,
                        PublicAccessBlockConfiguration={
                            "BlockPublicAcls": True,
                            "IgnorePublicAcls": True,
                            "BlockPublicPolicy": True,
                            "RestrictPublicBuckets":True
                        }
                    )
                    print(f"Successfully remediated s3 bucket {bucket_name}")
                except Exception as e:
                    print(f"Error remediating s3 bucket {bucket_name}")
        
        try:
            finding_id = f.get("finding_info", {}).get("uid")
            product_arn = f.get("metadata", {}).get("product",{}).get("uid")
            product_arn = product_arn.replace("v2", "")
            print(f"Finding id:{finding_id}, product arn:{product_arn}")

            if not finding_id:
                print("Missing finding_id or product_arn for finding")
            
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
            print(f"Successfully resolved finding: {finding_id}")
        except Exception as e:
            print(f"Error resolving finding {finding_id}: {str(e)}")
    
    return {
        "statusCode": 200,
        "body": json.dumps("Successfully remediated S3 buckets")
    }