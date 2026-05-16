variable "function_name" {
    type = string
}

variable "zip_file" {
    type = string
}

variable "handler" {
    type = string
}

variable "runtime" {
    type = string
}

variable "memory_size" {
    type = number
}

variable "timeout" {
    type = number
    default = 3
}
