
# 1.这个在我们模块化的时候很有用
*${path.module}*

---
## 其实就是解决模块里构建时的目录是相对于module目录

### 如果你构建apply时，执行不在module目录里的话，会报错

```
resource "aws_lambda_function" "my-test-lambda" {
  function_name = "wx-test-terraform-stempfunction"
  role= var.lambda_role_arn
  handler = "lambda_function.lambda_handler"
  filename = "lambda.zip"
  runtime = "python3.13"
  timeout = 10
  source_code_hash = base64sha256("lambda.zip")

}
```

---
```
 Error: reading ZIP file (lambda.zip): open lambda.zip: The system cannot find the file specified.
│ 
│   with module.my-step-function-test-lambda.aws_lambda_function.my-test-lambda,
│   on ..\..\modules\Lambda\my_step_function_test_lambda\main.tf line 1, in resource "aws_lambda_function" "my-test-lambda":
│    1: resource "aws_lambda_function" "my-test-lambda" {
│ 
```

---
### 解决办法，告诉它我们模块里的引用都是相对于module目录就行了。

- ${path.module}

```
resource "aws_lambda_function" "my-test-lambda" {
  function_name = "wx-test-terraform-stempfunction"
  role= var.lambda_role_arn
  handler = "lambda_function.lambda_handler"
  filename = "${path.module}/lambda.zip"
  runtime = "python3.13"
  timeout = 10
  source_code_hash = base64sha256("${path.module}/lambda.zip")

}
```

---
# 2. Terraform 3个重要path

---
## path.module

- 当前module目录（最常用）

---
## path.root

- root module目录

---
## path.cwd

- 当前shell工作目录