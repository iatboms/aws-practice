import json
import os
import time
from decimal import Decimal
import boto3
from boto3.dynamodb.conditions import Key, Attr
from botocore.exceptions import ClientError
import logging

logger = None
dynamodb_client = None
dynamodb_resource = None


def init_logger():
    global logger
    level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logger = logging.getLogger()
    logger.setLevel(level)

    logging.getLogger("botocore").setLevel(logging.WARNING)
    logging.getLogger("boto3").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(level)
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)


class Orders:
    __TABLE_NAME = "Orders"

    def __init__(self):
        self.table = dynamodb_resource.Table(self.__TABLE_NAME)

    @staticmethod
    def create_table():
        client = boto3.client("dynamodb")

        try:
            table = client.create_table(
                TableName=Orders.__TABLE_NAME,
                KeySchema=[
                    {"AttributeName": "customer_id", "KeyType": "HASH"},
                    {"AttributeName": "order_id", "KeyType": "RANGE"},
                ],
                AttributeDefinitions=[
                    {"AttributeName": "customer_id", "AttributeType": "S"},
                    {"AttributeName": "order_id", "AttributeType": "S"},
                ],
                BillingMode="PAY_PER_REQUEST",
            )
            logger.info(f"Creating table {Orders.__TABLE_NAME}... ")

            table_waiter = client.get_waiter("table_exists")
            table_waiter.wait(TableName=Orders.__TABLE_NAME)
            logger.info(f"Table {Orders.__TABLE_NAME} created successfully.")
        except ClientError as e:
            if e.response["Error"]["Code"] == "ResourceInUseException":
                logger.info(f"Table {Orders.__TABLE_NAME} already exists.")
            else:
                logger.error(f"Error creating table: {e}")
                raise e 

    @staticmethod
    def delete_table():
        try:
            dynamodb_client.delete_table(TableName=Orders.__TABLE_NAME)
            logger.info(f"Deleting table {Orders.__TABLE_NAME}... ")
            waiter = dynamodb_client.get_waiter("table_not_exists")
            waiter.wait(TableName=Orders.__TABLE_NAME)
            logger.info(f"Table {Orders.__TABLE_NAME} deleted successfully.")
        except ClientError as e:
            if e.response["Error"]["Code"] == "ResourceNotFoundException":
                logger.info(f"Table {Orders.__TABLE_NAME} does not exist.")
            else:
                logger.error(f"Error deleting table: {e}")
                raise e

    def create_order(self, customer_id, order_id, amount, status, created_at):
        try:
            item = {
                "customer_id": customer_id,
                "order_id": order_id,
                "amount": Decimal(str(amount)),
                "status": status,
                "created_at": created_at,
            }
            self.table.put_item(
                Item=item,
                ConditionExpression=Attr("customer_id").not_exists()
                & Attr("order_id").not_exists(),
            )
            logger.info(
                f"Order {order_id} for customer {customer_id} created successfully."
            )
        except ClientError as e:
            if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
                logger.warning(
                    f"Order {order_id} for customer {customer_id} already exists."
                )
            else:
                logger.error(f"Error creating order: {e}")
                raise e

    def get_order(self, customer_id, order_id):
        try:
            key = {"customer_id": customer_id, "order_id": order_id}
            response = self.table.get_item(Key=key)
            logger.info(
                f"Order {order_id} for customer {customer_id} retrieved successfully."
            )
            return response.get("Item")
        except ClientError as e:
            logger.error(f"Error retrieving order: {e}")
            raise e

    def update_order_status(self, customer_id, order_id, new_status):
        try:
            key = {"customer_id": customer_id, "order_id": order_id}
            update_expression = "SET #s = :new_status"
            expression_attribute_names = {"#s": "status"}
            expression_attribute_values = {":new_status": new_status}
            self.table.update_item(
                Key=key,
                UpdateExpression=update_expression,
                ExpressionAttributeNames=expression_attribute_names,
                ExpressionAttributeValues=expression_attribute_values,
                ConditionExpression=Attr("customer_id").exists()
                & Attr("order_id").exists(),
            )
            logger.info(
                f"Order {order_id} for customer {customer_id} updated successfully."
            )
            order_item = self.get_order(customer_id, order_id)
            logger.info(f"Updated order: {json.dumps(order_item, default=str)}")
        except ClientError as e:
            if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
                logger.warning(
                    f"Order {order_id} for customer {customer_id} does not exist."
                )
            else:
                logger.error(f"Error updating order: {e}")
                raise e

    def delete_order(self, customer_id, order_id):
        try:
            key = {"customer_id": customer_id, "order_id": order_id}
            self.table.delete_item(
                Key=key,
                ConditionExpression="attribute_exists(customer_id) AND attribute_exists(order_id)",
            )
            logger.info(
                f"Order {order_id} for customer {customer_id} deleted successfully."
            )
        except ClientError as e:
            if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
                logger.warning(
                    f"Order {order_id} for customer {customer_id} does not exist."
                )
            else:
                logger.error(f"Error deleting order: {e}")
                raise e

    def query_orders_by_customer(self, customer_id):
        try:
            response = self.table.query(
                KeyConditionExpression=Key("customer_id").eq(customer_id)
            )
            logger.info(f"Orders for customer {customer_id} retrieved successfully.")
            return response.get("Items", [])
        except ClientError as e:
            logger.error(f"Error querying orders: {e}")
            raise e


def lambda_handler(event, context):
    if logger is None:
        init_logger()
    logger.info(f"Received event: {json.dumps(event, default=str)}")
    global dynamodb_client, dynamodb_resource
    if dynamodb_client is None:
        dynamodb_client = boto3.client("dynamodb")
    if dynamodb_resource is None:
        dynamodb_resource = boto3.resource("dynamodb")
    datas = None
    
    if event.get("action") == "create_table":
        Orders.create_table()
    if event.get("action") == "delete_table":
        Orders.delete_table()

    if event.get("action") == "create":
        orders = Orders()
        item = event.get(
            "item",
            {
                "customer_id": "cust123",
                "order_id": "order123",
                "amount": 99.99,
                "status": "NEW",
                "created_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            },
        )
        orders.create_order(
            customer_id=item["customer_id"],
            order_id=item["order_id"],
            amount=item["amount"],
            status=item["status"],
            created_at=item["created_at"],
        )
    if event.get("action") == "get":
        orders = Orders()
        order = orders.get_order(
            customer_id=event["customer_id"],
            order_id=event["order_id"],
        )
        logger.info(f"Retrieved order: {json.dumps(order, default=str)}")
    if event.get("action") == "update":
        orders = Orders()
        orders.update_order_status(
            customer_id=event["customer_id"],
            order_id=event["order_id"],
            new_status=event["new_status"],
        )
    if event.get("action") == "delete":
        orders = Orders()
        orders.delete_order(
            customer_id=event["customer_id"],
            order_id=event["order_id"],
        )
    if event.get("action") == "query":
        orders = Orders()
        datas = orders.query_orders_by_customer(
            customer_id=event["customer_id"],
        )
        logger.info(f"Queried orders: {json.dumps(datas, default=str)}")

    return {
        "statusCode": 200,
        "body": json.dumps(f"DynamoDB table {event.get('action')} successfully!"),
        "datas": datas,
    }
