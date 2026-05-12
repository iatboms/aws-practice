terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws",
            version = "~> 5.0"
        }
    }
}

provider "aws" {
    region = "ap-northeast-1"
}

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

# Permissions for Role
resource "aws_iam_role_policy_attachment" "test_policy" {
    role = aws_iam_role.test_role_resource.name
    policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Lambda Function
resource "aws_lambda_function" "test_lambda_resource" {
    function_name = "terraform_test_lambda"
    role = aws_iam_role.test_role_resource.arn
    handler = "lambda_function.lambda_handler"
    filename = "lambda_function.zip"
    runtime = "python3.13"
    memory_size = 128

    source_code_hash = filebase64sha256("lambda_function.zip")
}