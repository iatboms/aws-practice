terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "~> 5.0"
        }
    }
}

provider "aws" {
    region = var.aws_region
}

resource "aws_s3_bucket" "my_bucket" {
    bucket = "wx-github-actions-try-terraform"
    tags = {
        Name = "my bucket"
        Environment = "Dev"
    }
}