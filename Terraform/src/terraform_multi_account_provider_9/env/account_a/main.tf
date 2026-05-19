terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# management account
provider "aws" {
  region  = "ap-northeast-1"
  alias   = "management"
  profile = "default"
}

# member account a
provider "aws" {
  region  = "ap-northeast-1"
  alias   = "member"
  profile = "default"

  assume_role {
    role_arn = var.account_a_role_arn
  }
}

# iam
resource "aws_iam_role" "test-manage-role" {
  name = "test-assume-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Service = "lambda.amazonaws.com"
      }
      Action = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy" "management-inline-role-policy" {
  role = aws_iam_role.test-manage-role.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "lambda:*",
          "logs:*"
        ]
        Resource = "*"
      }
    ]
  })
}

# management account lambda
resource "aws_lambda_function" "terraform_management_function" {
  provider         = aws.management
  function_name    = "terraform_management_lambda"
  role             = aws_iam_role.test-manage-role.arn
  handler          = "lambda_function.lambda_handler"
  runtime          = "python3.13"
  timeout          = 3
  filename         = "lambda.zip"
  source_code_hash = base64sha256("lambda.zip")
}

# member account lambda
resource "aws_lambda_function" "terraform_member_a_function" {
  provider         = aws.member
  function_name    = "terraform_member_a_lambda"
  role             = var.account_a_role_arn
  handler          = "lambda_function.lambda_handler"
  runtime          = "python3.13"
  timeout          = 3
  filename         = "lambda.zip"
  source_code_hash = base64sha256("lambda.zip")
}
