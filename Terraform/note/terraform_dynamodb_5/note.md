# 1. terraform apply 是能够检测到lambda代码的更新的

```
PS D:\my_study_repo\aws-practice\Terraform\src\terraform_dynamodb_5> terraform apply
aws_iam_role.test-role: Refreshing state... [id=test-lambda-role-terraform]
aws_dynamodb_table.terraform_table: Refreshing state... [id=test-terraform-table]
aws_iam_role_policy_attachment.lambda_basic: Refreshing state... [id=test-lambda-role-terraform-20260514123322270800000001]
aws_iam_role_policy.lambda_dynamodb: Refreshing state... [id=test-lambda-role-terraform:test-terraform-lambda-dynamodb-policy]
aws_lambda_function.test_lambda: Refreshing state... [id=test-terraform-lambda]

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  ~ update in-place

Terraform will perform the following actions:

  # aws_lambda_function.test_lambda will be updated in-place
  ~ resource "aws_lambda_function" "test_lambda" {
        id                             = "test-terraform-lambda"
      ~ last_modified                  = "2026-05-14T12:33:30.127+0000" -> (known after apply)
      ~ source_code_hash               = "Tf3jFXz4BjtnKZPS0BnDxs2VsLMYTMXnfjgj3GPiWb0=" -> "yckcgklH8UeVmBW6rooxF3mg+jEYJxWtKopvAvoVs/8="
        tags                           = {}
        # (27 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_lambda_function.test_lambda: Modifying... [id=test-terraform-lambda]
aws_lambda_function.test_lambda: Modifications complete after 6s [id=test-terraform-lambda]

Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
```

---
# 2.测试了一下，如果你在policy内部有引用terraform resource的arn之类动态属性的话，不能单独放一个json文件来简化

- 没有动态资源倒是可以随意json外置配置文件的形式

```
  # aws_iam_role_policy.lambda_dynamodb will be updated in-place
  ~ resource "aws_iam_role_policy" "lambda_dynamodb" {
        id          = "test-lambda-role-terraform:test-terraform-lambda-dynamodb-policy"
        name        = "test-terraform-lambda-dynamodb-policy"
      ~ policy      = jsonencode(
          ~ {
              ~ Statement = [
                  ~ {
                      ~ Resource = "arn:aws:dynamodb:ap-northeast-1:787120170515:table/test-terraform-table" -> "${aws_dynamodb_table.terraform_table.arn}"
                        # (2 unchanged attributes hidden)
                    },
                ]
                # (1 unchanged attribute hidden)
            }
        )
        # (2 unchanged attributes hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.
```
