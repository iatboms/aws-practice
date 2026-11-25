# Difference between cloudformation yml and sam yml

## 关于header

```
AWSTemplateFormatVersion: '2010-09-09'
Description: Lambda Function Example
```

- 除了上述共同的以外，sam的模板会多一个Transform

```
Transform: AWS::Serverless-2016-10-31
```

## 关于Lambda资源

```
# this is cloudformation template
Type: AWS::Lambda::Function
Code:
    S3Bucket: !Ref CodeBucket
    S3Key: !Ref CodeKey

# this is sam template
Type: AWS::Serverless::Function
CodeUri: <relative path>
```

## 关于Deploy(还是sam好一些)

```
aws cloudformation deploy --stack-name <...> \
--template-file usecase.yml
--capabilities CAPABILITY_NAMED_IAM

# 也可以详细配置，或者按提示配置
aws sam deploy --guided -t usecase.yml
```
