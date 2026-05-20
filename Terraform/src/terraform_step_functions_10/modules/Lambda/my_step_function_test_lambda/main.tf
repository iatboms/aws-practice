resource "aws_lambda_function" "my-test-lambda" {
  function_name = "wx-test-terraform-stempfunction"
  role= var.lambda_role_arn
  handler = "lambda_function.lambda_handler"
  filename = "${path.module}/lambda.zip"
  runtime = "python3.13"
  timeout = 10
  source_code_hash = base64sha256("${path.module}/lambda.zip")

}