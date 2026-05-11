# 1.复习下DynamoDB 的CRUD

---

## 1.1 Create Table

```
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
```

- 在创建表的时候，KeySechma只能定义Partition Key,Sort Key
- AttributeDefinitions只能定义包含Partition Key,Sort Key, Index的键

---

## 1.2 Delete Table

```
dynamodb_client.delete_table(TableName=Orders.__TABLE_NAME)
```

---

## 1.3 Put Item

```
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
```

---

## 1.4 Get Item

```
key = {"customer_id": customer_id, "order_id": order_id}
response = self.table.get_item(Key=key)
```

---
## 1.5 Update Item

```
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
```

---
## 1.6 Delete Item

```
key = {"customer_id": customer_id, "order_id": order_id}
self.table.delete_item(
    Key=key,
    ConditionExpression="attribute_exists(customer_id) AND attribute_exists(order_id)",
)
```

---
## 1.7 Query Item

```
response = self.table.query(
    KeyConditionExpression=Key("customer_id").eq(customer_id)
)
```

## 1.8 Scan

- 这个会扫描全表，尽量别用