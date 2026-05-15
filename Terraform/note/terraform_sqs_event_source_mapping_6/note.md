# 1. 这个创建还花了点时间

```
Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_iam_role.lambda_role: Creating...
aws_sqs_queue.sqs-resource: Creating...
aws_iam_role.lambda_role: Creation complete after 2s [id=terraform-lambda_role]
aws_iam_role_policy_attachment.lambda_basic: Creating...
aws_lambda_function.lambda-function: Creating...
aws_iam_role_policy_attachment.lambda_basic: Creation complete after 0s [id=terraform-lambda_role-20260515000301182000000001]
aws_sqs_queue.sqs-resource: Still creating... [00m10s elapsed]
aws_lambda_function.lambda-function: Still creating... [00m10s elapsed]
aws_sqs_queue.sqs-resource: Still creating... [00m20s elapsed]
aws_lambda_function.lambda-function: Still creating... [00m20s elapsed]
aws_lambda_function.lambda-function: Creation complete after 23s [id=terraform-lambda-function]
aws_sqs_queue.sqs-resource: Creation complete after 26s [id=https://sqs.ap-northeast-1.amazonaws.com/787120170515/sqs_terraform]
aws_iam_role_policy.lambda-sqs-policy: Creating...
aws_lambda_event_source_mapping.sqs-event-source-mapping: Creating...
aws_iam_role_policy.lambda-sqs-policy: Creation complete after 1s [id=terraform-lambda_role:lambda-sqs-inline-policy]
aws_lambda_event_source_mapping.sqs-event-source-mapping: Still creating... [00m10s elapsed]
aws_lambda_event_source_mapping.sqs-event-source-mapping: Still creating... [00m20s elapsed]
aws_lambda_event_source_mapping.sqs-event-source-mapping: Still creating... [00m30s elapsed]
aws_lambda_event_source_mapping.sqs-event-source-mapping: Creation complete after 32s [id=436819b1-7333-48c0-995d-a44dda67bb43]

Apply complete! Resources: 6 added, 0 changed, 0 destroyed.

Outputs:

sqs_queue_url = "https://sqs.ap-northeast-1.amazonaws.com/787120170515/sqs_terraform"
```

# 2. After create

## Send a message using AWS Cli

```
aws sqs send-message --queue-url https://sqs.ap-northeast-1.amazonaws.com/787120170515/sqs_terraform ^
More? --message-body "hello from my terraform"
{
    "MD5OfMessageBody": "eb310437a56ce2cfbc0ea2f16fcf0e94",
    "MessageId": "6f3ca735-9c99-4504-8c8a-98cf0e46c5cc"
}
```
