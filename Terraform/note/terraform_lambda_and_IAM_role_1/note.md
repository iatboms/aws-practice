
# 1. 我们创建了Lambda, IAM Role, 还有不知道为什么permission_attachment也是个资源


```
PS D:\my_study_repo\aws-practice\Terraform\1.lambda_and_IAM_role\src> terraform apply

...

Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_iam_role.test_role_resource: Creating...
aws_iam_role.test_role_resource: Creation complete after 2s [id=terraform_created_role]
aws_iam_role_policy_attachment.test_policy: Creating...
aws_lambda_function.test_lambda_resource: Creating...
aws_iam_role_policy_attachment.test_policy: Creation complete after 0s [id=terraform_created_role-20260512085954003900000001]
aws_lambda_function.test_lambda_resource: Still creating... [00m10s elapsed]
aws_lambda_function.test_lambda_resource: Creation complete after 14s [id=terraform_test_lambda]

Apply complete! Resources: 3 added, 0 changed, 0 destroyed.
```

# 2. 知识点

---
## 2.1 Terraform 自动dependency

---
## 2.2 需要用到json的时候，使用jsonencode()

- IAM Policy
- EventBridge Pattern
- Step Function

```
# IAM Role
resource "aws_iam_role" "test_role_resource" {
    name = "terraform_created_role"

    assume_role_policy = jsonencode({
        "Version": "2012-10-17",
        "Statement": [
            {
                "Action": "sts:AssumeRole",
                "Principal": {
                    "Service": "lambda.amazonaws.com"
                },
                "Effect": "Allow",
                "Sid": "test"
            }
        ]
    })
}
```

---
## 2.3 source_code_hash

```
source_code_hash = filebase64sha256("lambda.zip")
```

*告诉Terraform代码变了*

---
### 如果没有它:
- Terraform 有时检测不到zip更新
- Lambda开发几乎必写