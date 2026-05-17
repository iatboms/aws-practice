# 1. 知识点

## 1.1 Remote State

### 我们已经尝试了module resource, env分开的好处
### 但是我们之前所做的所有练习都是在本地执行init,plan,apply动作，它并不适合多人合作

- 别人拿不到 state
- 容易丢
- 无法协作
- 无法 lock
- CI/CD 无法运行

---
### 我们需要共享我们terraform的state(terraform.tfstate文件)

### 企业里一般是: S3 Backend + DynamoDB Lock

经典结构:

```
Terraform State
↓
S3
```

```
Terraform Lock
↓
DynamoDB
```

### 状态共享很好理解，为什么需要lock呢

- 其实和git差不多，防止多人同时更新的


### 例子

- S3 Backend

```
terraform {
  backend "s3" {
    bucket         = "terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "ap-northeast-1"
    dynamodb_table = "terraform-lock"
  }
}


```

---
## 1.2 多环境的自动化

- 常见流程

```
git push
↓
terraform fmt
↓
terraform validate
↓
terraform plan
↓
review
↓
terraform apply
```

---
## 1.3 Provider Alias(很重要的)

### 多账户Terraform

```
provider "aws" = {
    alias = "management"
    profile = "management"
}
provider "aws" = {
    alias = "member"
    profile = "member"
}

resource "aws_s3_bucket" "log_bucket" {
  provider = aws.management
}

```

---
## 1.4 Data Source

### 查询已有资源

```
data "aws_caller_identity" "current" {}

data "aws_vpc"  "existing" {}

- 因为不是所有资源都是terraform创建的
```

---
## 1.5 Terraform Workspace

### 除了分env的另一种方法，实现同代码多状态的

```
terraform workspace new dev
terraform workspace new prd
```

---
# 2. Remote State

*Terraform backend 自己怎么创建 backend？*

---
## 2.1 手动创建backend资源(最常见)
**参考:Terraform\src\terraform_remote_state_8**

---
### backend block特殊点(超级重要)

```
backend "s3"
```

- 不能使用variable
- 不能使用interpolation
- 不能引用resource

---
## 2.2 单独bootstrap Terraform
*还没用过*

---
# 3. 实践中的知识点

---
## 3.1 dynamodb_table的lock机制好像已经deprecated了
**新版的是使用use_lockfile=true来S3 自身 lockfile**

```
    backend "s3" {
        bucket= "wx-test-terraform-bucket"
        key= "dev/terraform.tfstate"
        region="ap-northeast-1"
        dynamodb_table="terraform-lock-table"
        encrypt=true
    }
```

---
```
│ Warning: Deprecated Parameter
│ 
│ The parameter "dynamodb_table" is deprecated. Use parameter "use_lockfile" instead.
```

## 3.2 使用dynamodb table lock时，就算我destroy资源，表的记录仍然存在

![1779058323181](image/note/1779058323181.png)

---
## 3.3 我们的状态确实托管到了s3 backend，本地没有创建

![1779058372097](image/note/1779058372097.png)

---
![1779058383804](image/note/1779058383804.png)

## 3.4 试用 use_lockfile

---
### 发现直接terraform init不行
```
Initializing the backend...

╷
│ Error: Backend configuration changed
│ 
│ A change in the backend configuration has been detected, which may require migrating existing state.
│ 
│ If you wish to attempt automatic migration of the state, use "terraform init -migrate-state".
│ If you wish to store the current configuration with no changes to the state, use "terraform init -reconfigure".
```

---
### 添加--reconfigure 参数后重试,Successfully。

**之后plan , apply 都正常**

```
Initializing the backend...

Successfully configured the backend "s3"! Terraform will automatically
use this backend unless the backend configuration changes.

Initializing provider plugins found in the state...


Terraform has been successfully initialized!

You may now begin working with Terraform. Try running "terraform plan" to see
any changes that are required for your infrastructure. All Terraform commands
should now work.

If you ever set or change modules or backend configuration for Terraform,
rerun this command to reinitialize your working directory. If you forget, other
commands will detect it and remind you to do so if necessary.
```

---
## 3.5 最后，删除backend的s3 bucket和dynamodb lock table时会报错

```
aws_s3_bucket_versioning.s3versioning: Destroying... [id=wx-test-terraform-bucket]
aws_dynamodb_table.terraform_lock: Destroying... [id=terraform-lock-table]
aws_s3_bucket_versioning.s3versioning: Destruction complete after 1s
aws_s3_bucket.tfstate: Destroying... [id=wx-test-terraform-bucket]
aws_dynamodb_table.terraform_lock: Destruction complete after 7s
╷
│ Error: deleting S3 Bucket (wx-test-terraform-bucket): operation error S3: DeleteBucket, https response error StatusCode: 409, RequestID: RC20BDA4Q4ETSS9Z, HostID: y8K5FQwEcH/rMmoXo3UpohTsYsot/aaWQ6mw2ns3HilBx5ilSMde2tqDTbb4atkZsZ8gb5ew7rQ=, api error BucketNotEmpty: The bucket you tried to delete is not empty. You must delete all versions in the bucket.
```

---
### 这个时候必须清空版本控制桶的所有versions和delete markers

---
### 或者terrform配置bootstrap时给允许强制删除的配置

```
resource "aws_s3_bucket" "tfstate" {
  bucket = "wx-test-terraform-bucket"

  force_destroy = true
}
```