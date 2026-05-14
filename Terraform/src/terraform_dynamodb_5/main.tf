terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version= "~> 5.0"
        }
    }
}

provider "aws" {
    region = "ap-northeast-1"
    profile = "default"
}

# DynamoDB
resource "aws_dynamodb_table" "terraform_table" {
    name ="test-terraform-table"
    billing_mode = "PAY_PER_REQUEST"

    hash_key = "id"
    range_key = "date"
    attribute {
        name = "id"
        type = "S"
    }

    attribute {
        name = "date"
        type = "S"
    }

    tags = {
        Env = "test"
    }
}

# role
resource "aws_iam_role" "test-role" {
    name = "test-lambda-role-terraform"
    assume_role_policy = file("trust_policy.json")
}

# permissions policy
resource "aws_iam_role_policy_attachment" "lambda_basic" {
    role = aws_iam_role.test-role.name
    policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy" "lambda_dynamodb" {
    name = "test-terraform-lambda-dynamodb-policy"
    role = aws_iam_role.test-role.id
    policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Effect = "Allow"
                Action = [
                    "dynamodb:PutItem"
                ]
                Resource = aws_dynamodb_table.terraform_table.arn
            }
        ]
    })
}


# Lambda function
resource "aws_lambda_function" "test_lambda" {
    function_name = "test-terraform-lambda"
    role = aws_iam_role.test-role.arn
    handler = "lambda_function.lambda_handler"
    runtime = "python3.13"
    filename = "lambda.zip"
    source_code_hash = filebase64sha256("lambda.zip")

    environment {
        variables = {
            table_name = aws_dynamodb_table.terraform_table.name
        }
    }
}
