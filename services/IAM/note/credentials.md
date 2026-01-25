# how to get credentials

## 1. cognito identity

```
慣れているから、略...  
../Cognito/note/0.cognito_basic.jp.md 参照
```

## 2. assume role

### 2.1 二つの前提

```
# Roleはsts:assume-roleを実行するIdentityを信頼する

{
    "Version": "2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Principal": {
            "AWS": "arn:aws:iam::${AccountId}:user/CallerUser"
        },
        "Action": "sts:AssumeRole"
    }
}

# 実行するユーザーはsts:AssumeRoleのAllow policyを設定する
{
    "Version": "2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": "sts:AssumeRole",
	"Resource": "arn:aws:iam::${AccountId}:role/AssumedRole"
    }
}
```

### 2.2 実行

```
aws sts assume-role --role-arn <arn> --role-session-name <name>
```

```
aws sts assume-role --role-arn <arn> --role-session-name <name> --source-identity <id>    ※assumed-roleの信頼ポリシーにActionをAllowしないといけない
```
