terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "~> 5.0"
        }
    }
}

provider "aws" {
    region = "ap-northeast-1"
    profile = "default"
}

# sqs
resource "aws_sqs_queue" "sqs-resource" {
    name = "sqs_terraform"
}

resource "aws_iam_role" "lambda_role" {
    name = "terraform-lambda_role"
    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Effect = "Allow"
                Principal = {
                    Service = "lambda.amazonaws.com"
                }
                Action = "sts:AssumeRole"
            }
        ]
    })
}

resource "aws_iam_role_policy_attachment" "lambda_basic" {
  role = aws_iam_role.lambda_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy" "lambda-sqs-policy" {
    name = "lambda-sqs-inline-policy"
    role = aws_iam_role.lambda_role.id
    policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
            {
                Effect = "Allow"
                Action = [
                    "sqs:ReceiveMessage",
                    "sqs:DeleteMessage",
                    "sqs:GetQueueAttributes"
                ]
                Resource = aws_sqs_queue.sqs-resource.arn
            }
        ]
    })
}


resource "aws_lambda_function" "lambda-function" {
    function_name = "terraform-lambda-function"
    role = aws_iam_role.lambda_role.arn
    handler = "lambda_function.lambda_handler"
    runtime = "python3.13"
    filename = "lambda.zip"

    source_code_hash = filebase64sha256("lambda.zip")
}

resource "aws_lambda_event_source_mapping" "sqs-event-source-mapping" {
    event_source_arn = aws_sqs_queue.sqs-resource.arn
    function_name = aws_lambda_function.lambda-function.arn
    batch_size = 10
    enabled = true
}

output "sqs_queue_url" {
    value = aws_sqs_queue.sqs-resource.url
}
