terraform {
  required_providers {
    aws = {
        source = "hashicorp/aws"
        version = "~> 5.0"
    }
  }
}

provider "aws" {
    profile = "default"
    region = "ap-northeast-1"
}

#lambda role
module "lambda-role" {
  source = "../../modules/IAM/Lambda_Role"
  
}

# stepfunctions role
module "sfn-role" {
  source = "../../modules/IAM/StepFunctions_Role"
  resource_arn= module.my-step-function-test-lambda.lambda_arn
}

# lambda function
module "my-step-function-test-lambda" {
  source = "../../modules/Lambda/my_step_function_test_lambda"
  lambda_role_arn = module.lambda-role.role_arn
  
}

# stepfunctions state
module "sfn-state" {
  source = "../../modules/StepFunctions/my_step_function_a"
  lambda_arn = module.my-step-function-test-lambda.lambda_arn
  role_arn= module.sfn-role.role_arn
}
