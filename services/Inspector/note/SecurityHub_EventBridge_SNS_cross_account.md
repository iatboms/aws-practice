# 主题是Security Finding导入了inspector的Finding后

# 我们可以执行EventBridge Rule响应触发event，然后把消息发送到跨账户的SNS Topic

# 之后SNS Topic会发送邮件给我们这样一个流程

# 0.说明

- 主要是为了说明跨账户访问时SNS的Access Policy和调用方EventBridge Rule的Role的权限设定
- 略过了被访问SNS Topic的创建，调用方EventBridge Rule的创建

---

# 1. SNS Topic的Policy需要允许我们发送账号的EventBridge关联的Role来执行sns:publish

---

- Access Policy里添加内容

```
{
  "Version": "2008-10-17",
  "Id": "__default_policy_ID",
  "Statement": [
    ...,
    {
      "Sid": "AllowEventBridgeCrossAccountPublish",
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::787120170515:role/service-role/Amazon_EventBridge_Invoke_Sns_1025642569"
      },
      "Action": "sns:Publish",
      "Resource": "arn:aws:sns:ap-northeast-1:652197206348:wx-test-inspector"
    }
  ]
}
```

---

# 2.发送账号的EventBridge关联的Role的权限

## Permissions Policy

- 允许针对跨账户的SNS Topic的sns:Publish

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "sns:Publish"
            ],
            "Resource": [
                "arn:aws:sns:ap-northeast-1:652197206348:wx-test-inspector"
            ]
        }
    ]
}
```

---

## Trust Policy

- 允许我们的EventBridgez在调用方是我们指定的SourceArn的时候，代入Role

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "events.amazonaws.com"
            },
            "Action": "sts:AssumeRole",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "787120170515",
                    "aws:SourceArn": "arn:aws:events:ap-northeast-1:787120170515:rule/wx-test-inspector-cross-account"
                }
            }
        }
    ]
}
```

---

# 3.EventBrdige Rule 的Event Mode

- 这个是针对Security Hub CSPM，也就是旧版SecurityHub的Event
- 如果你想测试新版的Security Hub的话，请使用"detail-type":"Findings Imported V2"，然后后边"detail"的结构也要变

```
{
  "source": ["aws.securityhub"],
  "detail-type": ["Security Hub Findings - Imported"],
  "detail": {
    "findings": {
      "ProductArn": [{
        "suffix": "/inspector"
      }],
      "Severity": {
        "Label": ["HIGH", "CRITICAL"]
      }
    }
  }
}
```

---

# 4.之后你只要随意在Inspector产生Findings就行

## 4.1 但是，这个Event Mode不太行，产生的"HIGH"和"CRITICAL"的Finding太多了

![1778396228505](image/SecurityHub_EventBridge_SNS_cross_account/1778396228505.png)


## 4.2 下次要限制的更少点
