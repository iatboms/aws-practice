# 1.優先順位

IAM 権限の優先度:
`Explicit Deny >  Allow > Default Deny`
no matter what you are:

- Identity policy
- Resource policy
- SCP
- Permission Boundary

# 2. 四つのタイプ

| タイプ              | 適用対象          | 備考                             |
| ------------------- | ----------------- | -------------------------------- |
| Identity-based      | User/Role/Group   | よく出る                         |
| Resource-based      | S3/Lambda/MKS/SQS | クロスアカウント                 |
| Permission-boundary | Role/User         | 権限の範囲が拡大されることを防ぐ |
| SCP                 | Account/OU        | アカウントレベルの管理           |

## 2.1 Permission boundary

- 作り方は普通の権限と同様
- 権限を与えるものではなく、最大の許可できる権限範囲を定義する
- ベストプラクティスは「Allow」のみを記載する。「Deny」書くとアタッチされたポリシーに「Allow」してもアクセス不可
- 適用対象はUser/Roleのみ

### 2.1.1 追加方式１

```
aws iam create-policy --policy-name <...> --policy-document <...>

aws iam create-role --role-name <...> --assume-role-policy-document <...> --permissions-boundary <policy-arn>
```

### 2.1.2 追加方式２

```
aws put-role-permissions-boundary --role-name <...> --permissions-boundary <arn>
aws delete-role-permissions-boundary --role-name <...>

aws put-user-permissions-boundary --user-name <...> --permissions-boundary <arn>
aws delete-user-permissions-boundary --user-name <...>
```
