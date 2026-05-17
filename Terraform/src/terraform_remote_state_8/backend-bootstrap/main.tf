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
}

# s3 bucket for terraform state
resource "aws_s3_bucket" "tfstate" {
    bucket="wx-test-terraform-bucket"
}

# s3 Versioning
resource "aws_s3_bucket_versioning" "s3versioning" {
    bucket = aws_s3_bucket.tfstate.id
    versioning_configuration {
        status = "Enabled"
    }
}

# DynamoDB Table for Lock
resource "aws_dynamodb_table" "terraform_lock" {
    name = "terraform-lock-table"
    billing_mode = "PAY_PER_REQUEST"
    hash_key = "LockID"
    attribute {
        name= "LockID"
        type="S"
    }
}
