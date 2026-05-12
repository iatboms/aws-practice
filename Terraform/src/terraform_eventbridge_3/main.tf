terraform {
    required_providers {
        aws = {
            source= "hashicorp/aws",
            version= "~> 5.0"
        }
    }
}

provider "aws" {
    region = "ap-northeast-1"
}

# IAM Role
resource "aws_iam_role" "terraform_created_role" {
    name = "wx-test-role-terraform"

    assume_role_policy = file("./IAM/trust_policy.json")
}

# permissions policy attachment
resource "aws_iam_role_policy_attachment" "test_policy" {
    role = aws_iam_role.terraform_created_role.name
    policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Lambda Function
resource "aws_lambda_function" "test_lambda_resource" {
    function_name = "wx-test-lambda-terraform"
    role = aws_iam_role.terraform_created_role.arn
    handler = "lambda_function.lambda_handler"
    filename = "./Lambda/lambda.zip"
    runtime = "python3.13"
    memory_size = 128

    source_code_hash = filebase64sha256("./Lambda/lambda.zip")
}

# EventBridge Rule
resource "aws_cloudwatch_event_rule" "test_event_rule" {
    name = "wx-test-event-rule-terraform"
    schedule_expression = "rate(5 minutes)"
}

# EventBridge Target
resource "aws_cloudwatch_event_target" "test_event_target" {
    rule = aws_cloudwatch_event_rule.test_event_rule.name
    arn = aws_lambda_function.test_lambda_resource.arn
}

# Lambda Permission for EventBridge
resource "aws_lambda_permission" "allow_eventbridge" {
    statement_id = "AllowExecutionFromEventBridge"
    action = "lambda:InvokeFunction"
    function_name = aws_lambda_function.test_lambda_resource.function_name
    principal = "events.amazonaws.com"
    source_arn = aws_cloudwatch_event_rule.test_event_rule.arn
}