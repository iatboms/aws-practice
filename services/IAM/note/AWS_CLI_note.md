# 1. create Role / create Policy / attach policy

```
aws iam create-role \
--role-name wx_authenticated_role \
--assume-role-policy-document file://trust-policy-1.json 

aws iam create-policy \
--policy-name wx_authenticated_policy \
--policy-document file://permission-policy-1.json

aws iam attach-role-policy \
--role-name wx_authenticated_role \
--policy-arn arn:aws:iam::787120170515:policy/wx_authenticated_policy
```

# 2. permissions boundary

```
aws iam create-role \
--role-name <...> \
--assume-role-policy-document file://trust-policy-3.json \
--permissions-boundary arn:aws:iam::${AWS::AccountId}:policy/BoundaryPolicy
```


# 3.access another account's S3 bucket without assume role

这个时候,我们就需要基于S3桶的Reource Policy来许可我们的账户执行操作
当然主账号的user/role也必须有相应的S3权限

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::XXXXX:user/your-user"
            },
            "Action": "s3:*",
            "Resource": "arn:aws:s3:::sub-bucket"
        }
    ]
}
```
然后我们就可以跨账号访问了