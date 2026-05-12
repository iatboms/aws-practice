
```
PS D:\my_study_repo\aws-practice\Terraform\1.lambda_and_IAM_role\src> terraform apply

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  + create

Terraform will perform the following actions:

  # aws_iam_role.test_role_resource will be created
  + resource "aws_iam_role" "test_role_resource" {
      + arn                   = (known after apply)
      + assume_role_policy    = jsonencode(
            {
              + Statement = [
                  + {
                      + Action    = "sts:AssumeRole"
                      + Effect    = "Allow"
                      + Principal = {
                          + Service = "lambda.amazonaws.com"
                        }
                      + Sid       = "test"
                    },
                ]
              + Version   = "2012-10-17"
            }
        )
      + create_date           = (known after apply)
      + force_detach_policies = false
      + id                    = (known after apply)
      + managed_policy_arns   = (known after apply)
      + max_session_duration  = 3600
      + name                  = "terraform_created_role"
      + name_prefix           = (known after apply)
      + path                  = "/"
      + tags_all              = (known after apply)
      + unique_id             = (known after apply)

      + inline_policy (known after apply)
    }

  # aws_iam_role_policy_attachment.test_policy will be created
  + resource "aws_iam_role_policy_attachment" "test_policy" {
      + id         = (known after apply)
      + policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
      + role       = "terraform_created_role"
    }

  # aws_lambda_function.test_lambda_resource will be created
  + resource "aws_lambda_function" "test_lambda_resource" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "lambda_function.zip"
      + function_name                  = "terraform_test_lambda"
      + handler                        = "lambda_function.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + reserved_concurrent_executions = -1
      + role                           = (known after apply)
      + runtime                        = "python3.13"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "C0DaGkiruH8jRY7TDMX6pzCXvcGFYpQYDiwE8GKytpM="
      + source_code_size               = (known after apply)
      + tags_all                       = (known after apply)
      + timeout                        = 3
      + version                        = (known after apply)

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

Plan: 3 to add, 0 to change, 0 to destroy.

Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_iam_role.test_role_resource: Creating...
aws_iam_role.test_role_resource: Creation complete after 2s [id=terraform_created_role]
aws_iam_role_policy_attachment.test_policy: Creating...
aws_lambda_function.test_lambda_resource: Creating...
aws_iam_role_policy_attachment.test_policy: Creation complete after 0s [id=terraform_created_role-20260512085954003900000001]
aws_lambda_function.test_lambda_resource: Still creating... [00m10s elapsed]
aws_lambda_function.test_lambda_resource: Creation complete after 14s [id=terraform_test_lambda]

Apply complete! Resources: 3 added, 0 changed, 0 destroyed.
```