# 1.好用还是好用的，但也有麻烦的点

## 1.1 比如我们必须明文指定lambda的基于资源的政策,创建了一个aws_lambda_permission的资源

- 这个aws cloudformation是有优化的，我们并不需要明文指定，它会自动给我们加

## 1.2 目前我们见过的terraform resource

### aws里常见的resource都是加了个aws_的前缀
- aws_iam_role
- aws_lambda_function
- aws_cloudwatch_event_rule
- aws_cloudwatch_event_target
- aws_s3_bucket

---
### 但是有些aws底层优化的东西，terraform没法自动定义，也需要作为资源来定义
- aws_iam_role_policy-attachment
- aws_lambda_permission

---

# 2.它的部署速度非常快，而且正常trigger了

![1778626664968](image/note/1778626664968.png)

# 3.测试完别忘了删除resource

```
terraform destroy

...
aws_iam_role_policy_attachment.test_policy: Destroying... [id=wx-test-role-terraform-20260512225049932300000001]
aws_lambda_permission.allow_eventbridge: Destroying... [id=AllowExecutionFromEventBridge]
aws_cloudwatch_event_target.test_event_target: Destroying... [id=wx-test-event-rule-terraform-terraform-20260512225220884200000001]
aws_cloudwatch_event_target.test_event_target: Destruction complete after 0s
aws_lambda_permission.allow_eventbridge: Destruction complete after 0s
aws_cloudwatch_event_rule.test_event_rule: Destroying... [id=wx-test-event-rule-terraform]
aws_lambda_function.test_lambda_resource: Destroying... [id=wx-test-lambda-terraform]
aws_cloudwatch_event_rule.test_event_rule: Destruction complete after 0s
aws_lambda_function.test_lambda_resource: Destruction complete after 1s
aws_iam_role_policy_attachment.test_policy: Destruction complete after 1s
aws_iam_role.terraform_created_role: Destroying... [id=wx-test-role-terraform]
aws_iam_role.terraform_created_role: Destruction complete after 1s
```