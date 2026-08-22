# Multi Account Provider(跨账户Terraform)

# 1. 知识点

## 1.1 provider alias(超重要)

### 定义aws配置的别名
```
provider "aws" {
    alias= "member"
    ...
}
```

---
### 是为了创建资源的时候注入，其实也就是为了指定账户
```
# member account lambda
resource "aws_lambda_function" "terraform_member_a_function" {
  provider         = aws.member
  ...
}
```

---
## 1.2 AssumeRole

---
### 1.2.1 我们要在member账户提供一个信任management账户的role

- Trust Policy
- 这里信任lambda service是不必要的，我只是懒得在member账户再创建一个role来做lambda的role了才用的同一个账户

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Principal": {
                "Service": "lambda.amazonaws.com",
                "AWS": "arn:aws:iam::787120170515:root"
            },
            "Action": "sts:AssumeRole"
        }
    ]
}
```

---
- Permissions Policy
```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Allow",
            "Action": [
                "logs:*",
                "lambda:*"
            ],
            "Resource": "*"
        },
        {
            "Sid": "VisualEditor1",
            "Effect": "Allow",
            "Action": [
                "iam:PassRole"
            ],
            "Resource": [
                "arn:aws:iam::652197206348:role/sub-wx-terraform-role"
            ]
        }
    ]
}
```
---
### 1.2.2 如果你的父role或者user没有管理权限什么的，你需要提供sts:AssumeRole的Permission
```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Action": [
                "sts:AssumeRole"
            ],
            "Resource": [
                "arn:aws:iam::652197206348:role/sub-wx-terraform-role"
            ]
        }
    ]
}
```

---
### 我们配置member的aws配置的时候，是通过带入member账户的role来实现的

```
# member account a
provider "aws" {
  region  = "ap-northeast-1"
  alias   = "member"
  profile = "default"

  assume_role {
    role_arn = var.account_a_role_arn
  }
}
```

---
## 1.3 resource provider

### 创建的时候，指定资源的账户credentials
```
# member account lambda
resource "aws_lambda_function" "terraform_member_a_function" {
  provider         = aws.member
  ...
}
```

---
# 2. 测试

---
## 2.1 测试的代码
*参照:Terraform\src\terraform_multi_account_provider_9\env\account_a*

---
## 2.2 我们在member账户里是通过我们代入的role来操作resource的

---
### 所有如果你要给lambda之类的资源绑定role，就一定要有针对被绑定resource role的iam:PassRole权限了

```
│ Error: creating Lambda Function (terraform_member_a_lambda): operation error Lambda: CreateFunction, https response error StatusCode: 403, RequestID: f15b1cbe-02b4-4a03-8bea-7f69a2740f07, api error AccessDeniedException: User: arn:aws:sts::652197206348:assumed-role/sub-wx-terraform-role/aws-go-sdk-1779172652847531800 is not authorized to perform: iam:PassRole on resource: arn:aws:iam::652197206348:role/sub-wx-terraform-role because no identity-based policy allows the iam:PassRole action
```