
variable role_name_prefix {
    description = "role name prefix"
    type = string
}

variable lambda_function_name {
    description = "lambda function name"
    type = string
}

variable lambda_handler {
    description = "lambda function handler"
    type = string
}

variable lambda_runtime {
    description = "lambda function runtime"
    type = string
}

variable lambda_timeout {
    description = "lambda function timeout"
    type = number
    default = 10
}

variable lambda_zip_file {
    description = "lambda function zip file"
    type = string
}

