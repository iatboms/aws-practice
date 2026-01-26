import boto3
import json
import logging
import os
import string
import random

logger = logging.getLogger()
logger.setLevel(logging.INFO)

secrets_client = boto3.client('secretsmanager')


def lambda_handler(event, context):
    arn = event['SecretId']
    token = event['ClientRequestToken']
    step = event['Step']

    logger.info(f"Rotation step: {step} for secret {arn}")

    if step == "createSecret":
        create_secret(arn, token)
    elif step == "setSecret":
        set_secret(arn, token)
    elif step == "testSecret":
        test_secret(arn, token)
    elif step == "finishSecret":
        finish_secret(arn, token)
    else:
        raise ValueError(f"Invalid step parameter: {step}")


def create_secret(arn, token):
    # Check if pending version already exists
    try:
        secrets_client.get_secret_value(
            SecretId=arn,
            VersionId=token,
            VersionStage="AWSPENDING"
        )
        logger.info("createSecret: AWSPENDING version already exists")
        return
    except secrets_client.exceptions.ResourceNotFoundException:
        pass

    # Generate a random new secret
    new_secret = ''.join(random.choices(string.ascii_letters + string.digits, k=32))

    secrets_client.put_secret_value(
        SecretId=arn,
        ClientRequestToken=token,
        SecretString=json.dumps({"value": new_secret}),
        VersionStages=["AWSPENDING"]
    )

    logger.info("createSecret: Successfully put AWSPENDING secret")


def set_secret(arn, token):
    # For non-database secrets, usually nothing to do here
    logger.info("setSecret: Nothing to set for generic secret")


def test_secret(arn, token):
    # Simple validation: just try to read the pending secret
    secrets_client.get_secret_value(
        SecretId=arn,
        VersionId=token,
        VersionStage="AWSPENDING"
    )

    logger.info("testSecret: Successfully retrieved AWSPENDING secret")


def finish_secret(arn, token):
    metadata = secrets_client.describe_secret(SecretId=arn)

    current_version = None
    for version, stages in metadata["VersionIdsToStages"].items():
        if "AWSCURRENT" in stages:
            current_version = version
            break

    # Promote pending to current
    secrets_client.update_secret_version_stage(
        SecretId=arn,
        VersionStage="AWSCURRENT",
        MoveToVersionId=token,
        RemoveFromVersionId=current_version
    )

    logger.info("finishSecret: Successfully promoted AWSPENDING to AWSCURRENT")
