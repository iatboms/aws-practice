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
