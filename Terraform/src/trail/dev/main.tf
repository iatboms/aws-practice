
terraform {
  # backend "s3" {
  #   bucket = "wx-test-terraform-stg-bucket"
  #   key = "stg/terraform.tfstate"
  #   region= "ap-northeast-1"
  #   # dynamodb_table = "terraform-lock-tbl"
  #   use_lockfile = true
  #   encrypt = true
  # }
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region  = var.aws_region
  profile = var.aws_profile
}

provider "aws" {
  alias = "sub"
  region = var.aws_region
  profile = "dev-sub"
  assume_role {
    role_arn = "arn:aws:iam::652197206348:role/sub-wx-terraform-role"
  }
}

# module "lambda1" {
#     providers = {
#       aws = aws
#     }
#     source = "../modules/module_a"
#     lambda_function_name = var.function_name1
#     lambda_handler = "lambda_function.lambda_handler"
#     lambda_runtime = "python3.13"
#     lambda_zip_file = "${path.module}/lambda.zip"
#     lambda_timeout = 15

#     role_name_prefix = var.function_name1
# }

module "lambda2" {
  providers = {
    aws = aws.sub
  }
    source = "../modules/module_a"
    lambda_function_name = var.function_name2
    lambda_handler = "lambda_function.lambda_handler"
    lambda_runtime = "python3.12"
    lambda_zip_file = "${path.module}/lambda.zip"
    lambda_timeout = 15
    role_name_prefix = var.function_name2
}