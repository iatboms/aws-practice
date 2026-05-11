# 1. 试用

---
## 1.1 install

### 没啥好说的，去官网下载对应的安装包就行，然后添加到PATH

---
## 1.2 Create a S3 bucet

*代码参考.\aws-practice\Terraform\0.trail\src\main.tf*

---

### main.tf 

```
terraform {
    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "~> 5.0"
        }
    }
}

provider "aws" {
    region = "ap-northeast-1"
}

resource "aws_s3_bucket" "test_terraform_bucket" {
    bucket = "wx-test-terraform-bucket"
}
```

---
### 初始化命令terraform init

作用
- 下载provider
- 初始化state

```
PS D:\my_study_repo\aws-practice\Terraform\0.trail\src> terraform init
Initializing provider plugins found in the configuration...
- Finding hashicorp/aws versions matching "~> 5.0"...
- Installing hashicorp/aws v5.100.0...
- Installed hashicorp/aws v5.100.0 (signed by HashiCorp)

Initializing the backend...


Terraform has created a lock file .terraform.lock.hcl to record the provider
selections it made above. Include this file in your version control repository
so that Terraform can guarantee to make the same selections by default when
you run "terraform init" in the future.

Terraform has been successfully initialized!

You may now begin working with Terraform. Try running "terraform plan" to see
any changes that are required for your infrastructure. All Terraform commands
should now work.

If you ever set or change modules or backend configuration for Terraform,
rerun this command to reinitialize your working directory. If you forget, other
commands will detect it and remind you to do so if necessary.
```

### 查看计划terraform plan

- 有个 yes的确认

```
PS D:\my_study_repo\aws-practice\Terraform\0.trail\src> terraform plan

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  + create

Terraform will perform the following actions:

  # aws_s3_bucket.test_terraform_bucket will be created
  + resource "aws_s3_bucket" "test_terraform_bucket" {
      + acceleration_status         = (known after apply)
      + acl                         = (known after apply)
      + arn                         = (known after apply)
      + bucket                      = "wx-test-terraform-bucket"
      + bucket_domain_name          = (known after apply)
      + bucket_prefix               = (known after apply)
      + bucket_regional_domain_name = (known after apply)
      + force_destroy               = false
      + hosted_zone_id              = (known after apply)
      + id                          = (known after apply)
      + object_lock_enabled         = (known after apply)
      + policy                      = (known after apply)
      + region                      = (known after apply)
      + request_payer               = (known after apply)
      + tags_all                    = (known after apply)
      + website_domain              = (known after apply)
      + website_endpoint            = (known after apply)

      + cors_rule (known after apply)

      + grant (known after apply)

      + lifecycle_rule (known after apply)

      + logging (known after apply)

      + object_lock_configuration (known after apply)

      + replication_configuration (known after apply)

      + server_side_encryption_configuration (known after apply)

      + versioning (known after apply)

      + website (known after apply)
    }

Plan: 1 to add, 0 to change, 0 to destroy.

───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

Note: You didn't use the -out option to save this plan, so Terraform can't guarantee to take exactly these actions if you run "terraform apply" now.
```

---
### 应用计划terraform apply
```
PS D:\my_study_repo\aws-practice\Terraform\0.trail\src> terraform apply

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  + create

Terraform will perform the following actions:

  # aws_s3_bucket.test_terraform_bucket will be created
  + resource "aws_s3_bucket" "test_terraform_bucket" {
      + acceleration_status         = (known after apply)
      + acl                         = (known after apply)
      + arn                         = (known after apply)
      + bucket                      = "wx-test-terraform-bucket"
      + bucket_domain_name          = (known after apply)
      + bucket_prefix               = (known after apply)
      + bucket_regional_domain_name = (known after apply)
      + force_destroy               = false
      + hosted_zone_id              = (known after apply)
      + id                          = (known after apply)
      + object_lock_enabled         = (known after apply)
      + policy                      = (known after apply)
      + region                      = (known after apply)
      + request_payer               = (known after apply)
      + tags_all                    = (known after apply)
      + website_domain              = (known after apply)
      + website_endpoint            = (known after apply)

      + cors_rule (known after apply)

      + grant (known after apply)

      + lifecycle_rule (known after apply)

      + logging (known after apply)

      + object_lock_configuration (known after apply)

      + replication_configuration (known after apply)

      + server_side_encryption_configuration (known after apply)

      + versioning (known after apply)

      + website (known after apply)
    }

Plan: 1 to add, 0 to change, 0 to destroy.

Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_s3_bucket.test_terraform_bucket: Creating...
aws_s3_bucket.test_terraform_bucket: Creation complete after 1s [id=wx-test-terraform-bucket]

Apply complete! Resources: 1 added, 0 changed, 0 destroyed.
```
---
### 摧毁计划terraform destroy

```
PS D:\my_study_repo\aws-practice\Terraform\0.trail\src> terraform destroy  
aws_s3_bucket.test_terraform_bucket: Refreshing state... [id=wx-test-terraform-bucket]

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  - destroy

Terraform will perform the following actions:

  # aws_s3_bucket.test_terraform_bucket will be destroyed
  - resource "aws_s3_bucket" "test_terraform_bucket" {
      - arn                         = "arn:aws:s3:::wx-test-terraform-bucket" -> null
      - bucket                      = "wx-test-terraform-bucket" -> null
      - bucket_domain_name          = "wx-test-terraform-bucket.s3.amazonaws.com" -> null
      - bucket_regional_domain_name = "wx-test-terraform-bucket.s3.ap-northeast-1.amazonaws.com" -> null
      - force_destroy               = false -> null
      - hosted_zone_id              = "Z2M4EHUR26P7ZW" -> null
      - id                          = "wx-test-terraform-bucket" -> null
      - object_lock_enabled         = false -> null
      - region                      = "ap-northeast-1" -> null
      - request_payer               = "BucketOwner" -> null
      - tags                        = {} -> null
      - tags_all                    = {} -> null
        # (3 unchanged attributes hidden)

      - grant {
          - id          = "58f90c58ab47d719c5538f4a142c2ca9b298bdf2d07c8a4c6e8c3ce5c75d7321" -> null
          - permissions = [
              - "FULL_CONTROL",
            ] -> null
          - type        = "CanonicalUser" -> null
            # (1 unchanged attribute hidden)
        }

      - server_side_encryption_configuration {
          - rule {
              - bucket_key_enabled = false -> null

              - apply_server_side_encryption_by_default {
                  - sse_algorithm     = "AES256" -> null
                    # (1 unchanged attribute hidden)
                }
            }
        }

      - versioning {
          - enabled    = false -> null
          - mfa_delete = false -> null
        }
    }

Plan: 0 to add, 0 to change, 1 to destroy.

Do you really want to destroy all resources?
  Terraform will destroy all your managed infrastructure, as shown above.
  There is no undo. Only 'yes' will be accepted to confirm.

  Enter a value: yes

aws_s3_bucket.test_terraform_bucket: Destroying... [id=wx-test-terraform-bucket]
aws_s3_bucket.test_terraform_bucket: Destruction complete after 1s

Destroy complete! Resources: 1 destroyed.
```

---
# 2. Memo

- 整体上其实感觉配置起来和Cloudformation Template差不多感觉
- 在它创建了S3桶的时候，我确认了并没有任何Stack的产生，

- 我在CloudTrail找到了对应的CreateBucket Event

- 它的"userAgent"是:"[APN/1.0 HashiCorp/1.0 Terraform/1.15.2 (+https://www.terraform.io) terraform-provider-aws/5.100.0..."

![1778508499045](image/trail/1778508499045.png)