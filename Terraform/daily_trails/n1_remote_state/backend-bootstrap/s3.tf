terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"

    }
  }
}

provider "aws" {
  alias   = "management"
  profile = "default"
}

# s3 bucket for xxx.tfstate files
resource "aws_s3_bucket" "backend-bootstrap" {
  bucket = "wx-test-terraform-tfstate-bucket"
}

resource "aws_s3_bucket_versioning" "versioning" {
  bucket = aws_s3_bucket.backend-bootstrap.id
  versioning_configuration {
    status = "Enabled"
  }
}
