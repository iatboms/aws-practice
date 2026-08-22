# これまで既にAWSによく使用されるリソースを試した

# この節はTerraform リソースのモジュール化を試す

*ソースの参照：Terraform\src\terraform_modules_7*

---

# 1. Variables

*本质是输入接口定义*

## 目的是把基础设施 给函数化

- 定义module资源的时候，不写成固定值，而是引用变量

```
resource "aws_lambda_function" "lambda_function" {
    function_name = var.function_name
    role = aws_iam_role.lambda_role.arn
    handler = var.handler
    runtime = var.runtime
    filename = var.zip_file
    memory_size = var.memory_size
    timeout = var.timeout
}
```

---

## 传入的方式

- terraform.tfvars
- CLI
- 环境变量
- CI/CD

### 优先级

```
CLI -var
↓
terraform.tfvars
↓
环境变量 TF_VAR_xxx
↓
variable default
```

---

## Important

- dev.variables.tf和module.variables.tf里的变量定义是可以不同的
- dev.main.tf创建module资源的实体的时候，传值的变量名是module.variables.tf里定义的。值是dev.variables.tf定义的
- 真正的值最上层应该是terraform.tfvars

```
所以完整链路是：
terraform.tfvars
↓
dev/variables.tf
↓
dev/main.tf
↓
module.variables.tf
↓
module.main.tf
```

---

# 2. Modules

## 就是相当于使用了var的函数

## 我们在使用时，可以创建多个module来使用同一个resource template

```
module "lambda1" {
    source = "../modules/lambda"
    function_name = var.function_name1
    zip_file = "../modules/lambda/lambda.zip"
    handler = "lambda_function.lambda_handler"
    timeout = 10
    runtime = "python3.13"
    memory_size = 128
}

module "lambda2" {
    source = "../modules/lambda"
    function_name = var.function_name2
    zip_file = "../modules/lambda/lambda.zip"
    handler = "lambda_function.lambda_handler"
    timeout = 15
    runtime = "python3.13"
    memory_size = 128
}
```

---

## 2.1 统一标准

```
例如：
所有 Lambda：
- 必须 X-Ray
- 必须 logging
- 必须 tags
- 必须 alarm

只要改 module：
全公司统一。
```

---

# 3. outputs

## 把 Terraform 内部资源暴露出去

output "lambda_name" {
    value = aws_lambda_function.lambda_function.function_name
}

---

# 3. Env配置

## 没啥好说的，就是stg/prd/test的分离

---

## STG

```
module "lambda" {
  function_name = "dev-api"
}
```

---

## PRD

```
module "lambda" {
  function_name = "prod-api"
}
```

--

# 3. 我们可以用同一个模板创建了多个资源，这就是模块化使用variabes的好处

```
Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

module.lambda1.aws_iam_role.lambda_role: Creating...
module.lambda2.aws_iam_role.lambda_role: Creating...
module.lambda2.aws_iam_role.lambda_role: Creation complete after 1s [id=terraform-test-lambda2_role]
module.lambda2.aws_iam_role_policy_attachment.lambda_policy_attachment: Creating...
module.lambda2.aws_lambda_function.lambda_function: Creating...
module.lambda1.aws_iam_role.lambda_role: Creation complete after 1s [id=terraform-test-lambda1_role]
module.lambda1.aws_iam_role_policy_attachment.lambda_policy_attachment: Creating...
module.lambda1.aws_lambda_function.lambda_function: Creating...
module.lambda2.aws_iam_role_policy_attachment.lambda_policy_attachment: Creation complete after 1s [id=terraform-test-lambda2_role-20260516035142675500000001]
module.lambda1.aws_iam_role_policy_attachment.lambda_policy_attachment: Creation complete after 1s [id=terraform-test-lambda1_role-20260516035142716100000002]
module.lambda2.aws_lambda_function.lambda_function: Still creating... [00m10s elapsed]
module.lambda1.aws_lambda_function.lambda_function: Still creating... [00m10s elapsed]
module.lambda2.aws_lambda_function.lambda_function: Creation complete after 15s [id=terraform-test-lambda2]
module.lambda1.aws_lambda_function.lambda_function: Still creating... [00m20s elapsed]
module.lambda1.aws_lambda_function.lambda_function: Creation complete after 21s [id=terraform-test-lambda1]

Apply complete! Resources: 6 added, 0 changed, 0 destroyed.

Outputs:

lambda1_arn = "arn:aws:lambda:ap-northeast-1:787120170515:function:terraform-test-lambda1"
lambda1_name = "terraform-test-lambda1"
lambda2_lambda_arn = "arn:aws:lambda:ap-northeast-1:787120170515:function:terraform-test-lambda2"
lambda2_name = "terraform-test-lambda2"
```

## 3.1 注意事项，Module的output.tf的输出是不会在我们环境apply的时候输出的

### 需要添加dev/outputs.tf,来引用我们想要创建的module资源

```
output "lambda1_arn" {
    value = module.lambda1.lambda_arn
}

output "lambda1_name" {
    value = module.lambda1.lambda_name
}


output "lambda2_lambda_arn" {
    value = module.lambda2.lambda_arn
}

output "lambda2_name" {
    value = module.lambda2.lambda_name
}
```
