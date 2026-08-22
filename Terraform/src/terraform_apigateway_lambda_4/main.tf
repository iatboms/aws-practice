terraform {
    required_providers {
        aws = {
            source="hashicorp/aws"
            version="~> 5.0"
        }
    }
}

provider "aws" {
    region = "ap-northeast-1"
    profile = "default"
}

# IAM Role
resource "aws_iam_role" "terraform_lambda_role" {
    name = "terraform_test_lambda_role"
    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Action = "sts:AssumeRole"
                Effect = "Allow"
                Principal = {
                    Service = "lambda.amazonaws.com"
                }
            }
        ]
    })
}

# IAM Policy Attachment
resource "aws_iam_role_policy_attachment" "terraform_lambda_policy_attachment" {
    role = aws_iam_role.terraform_lambda_role.name
    policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Lambda Function
resource "aws_lambda_function" "terraform_lambda_function" {
    function_name = "terraform_test_lambda_function"
    role = aws_iam_role.terraform_lambda_role.arn
    handler = "lambda_function.lambda_handler"
    runtime = "python3.13"
    filename = "lambda.zip"
    source_code_hash = filebase64sha256("lambda.zip")
    environment {
        variables = {
            do_flg = "true"
        }
    }
}

# API Gateway REST API
resource "aws_apigatewayv2_api" "terraform_api_gateway" {
    name = "terraform_test_api_gateway"
    protocol_type = "HTTP"
}

# API Gateway Integration
resource "aws_apigatewayv2_integration" "terraform_api_gateway_integration" {
    api_id = aws_apigatewayv2_api.terraform_api_gateway.id
    integration_type = "AWS_PROXY"
    integration_uri = aws_lambda_function.terraform_lambda_function.invoke_arn
    integration_method = "POST"
    payload_format_version = "2.0"
}

# API Gateway Route
resource "aws_apigatewayv2_route" "terraform_api_gateway_route" {
    api_id = aws_apigatewayv2_api.terraform_api_gateway.id
    route_key = "GET /hello"
    target = "integrations/${aws_apigatewayv2_integration.terraform_api_gateway_integration.id}"
}
 
# API Gateway Stage
resource "aws_apigatewayv2_stage" "terraform_stg" {
    api_id = aws_apigatewayv2_api.terraform_api_gateway.id
    name = "$default"
    auto_deploy = true
}

# lambda Permissions
resource "aws_lambda_permission" "terraform_lambda_permission" {
    statement_id = "AllowAPIGatewayInvoke"
    action = "lambda:InvokeFunction"
    function_name = aws_lambda_function.terraform_lambda_function.function_name
    principal = "apigateway.amazonaws.com"

    source_arn = "${aws_apigatewayv2_api.terraform_api_gateway.execution_arn}/*/*"
}

# Output API Gateway URL
output "api_gateway_url" {
    value = aws_apigatewayv2_api.terraform_api_gateway.api_endpoint
}

output "execution_arn" {
    value = aws_apigatewayv2_api.terraform_api_gateway.execution_arn
}

output "invoke_arn" {
    value = aws_lambda_function.terraform_lambda_function.invoke_arn
}
output "lambda_arn" {
    value = aws_lambda_function.terraform_lambda_function.arn
}
