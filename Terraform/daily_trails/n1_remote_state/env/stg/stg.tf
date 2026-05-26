terraform {
    
    backend "s3" {
      bucket = "wx-test-terraform-tfstate-bucket"
      key = "stg/terraform_stg.tfstate"
      region = "ap-northeast-1"
      encrypt = true
      use_lockfile = true
    }

    required_providers {
        aws= {
            source = "hashicorp/aws"
            version = "~> 5.0"
        }
    }
}

provider "aws" {
    alias = "stg"
    profile = "default"
}

module "lambda_role" {
  source = "../../modules/iam"
}

module "test-lambda" {
    source = "../../modules/lambda"
    role_arn = module.lambda_role.lambda_role_arn
}