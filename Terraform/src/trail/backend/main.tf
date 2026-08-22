 terraform {
   required_providers {
    aws = {
        source = "hashicorp/aws"
        version = "~> 6.0"
    }
   }
 }

 provider "aws" {
    alias = "stg"
    region = "ap-northeast-1"
    profile = "default"
 }

 resource "aws_s3_bucket" "tf-state-bucket" {
    provider = aws.stg
    bucket = "wx-test-terraform-stg-bucket"

 }

 resource "aws_s3_bucket_versioning" "s3versioning" {
    provider = aws.stg
    bucket = aws_s3_bucket.tf-state-bucket.id
    versioning_configuration {
        status = "Enabled"
    }
 }

 resource "aws_dynamodb_table" "terraform_lock_tbl" {
    provider = aws.stg
    name = "terraform-lock-tbl"
    billing_mode = "PAY_PER_REQUEST"
    hash_key = "LockID"
    attribute {
        name = "LockID"
        type = "S"
    }
 }