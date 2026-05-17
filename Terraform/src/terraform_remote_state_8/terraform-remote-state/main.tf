terraform {
    backend "s3" {
        bucket= "wx-test-terraform-bucket"
        key= "dev/terraform.tfstate"
        region="ap-northeast-1"
        # dynamodb_table="terraform-lock-table"
        use_lockfile=true
        encrypt=true
    }
    required_providers {
      aws = {
        source="hashicorp/aws"
        version="~> 5.0"
      }
    }
    
}

provider "aws" {
    region="ap-northeast-1"
}

resource "aws_s3_bucket" "stg-bucket" {
    bucket = "wx-test-terraform-stg-bucket"
}