terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "~> 5.0"
        }
    }
}

provider "aws" {
    region = var.region
}


module "lambda1" {
    source = "../modules/lambda"
    function_name = var.function_name1
    zip_file = "../modules/lambda/lambda.zip"
    handler = "lambda_function.lambda_handler"
    timeout = 10
    runtime = "python3.13"
    memory_size = 128
}

module "lambda2" {
    source = "../modules/lambda"
    function_name = var.function_name2
    zip_file = "../modules/lambda/lambda.zip"
    handler = "lambda_function.lambda_handler"
    timeout = 15
    runtime = "python3.13"
    memory_size = 128
}
