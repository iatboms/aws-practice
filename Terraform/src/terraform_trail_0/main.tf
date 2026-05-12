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
    profile = "default"
}

data "aws_caller_identity" "current" {}

output "account_id" {
    value = data.aws_caller_identity.current.account_id
}

resource "aws_s3_bucket" "test_terraform_bucket" {
    bucket = "wx-test-terraform-bucket"
    tags = {
        Name = "test-tag"
        Environment = "test"
    }
}