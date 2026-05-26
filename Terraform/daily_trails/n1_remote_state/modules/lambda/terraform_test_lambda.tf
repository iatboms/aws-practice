resource "aws_lambda_function" "terraform-test-lambda" {
  function_name = "terraform-wx-test-lambda"
  role = var.role_arn
  handler = "lambda_function.lambda_handler"
  filename = "${path.module}/terraform_test_lambda/lambda.zip"
  timeout = 15
  runtime = "python3.13"
  environment {
    variables = {
      name= "test"
      age = 18
    }
  }
}