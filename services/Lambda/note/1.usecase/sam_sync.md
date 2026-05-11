# 1.sam sync [--watch]

---
## 1.1 ローカルのリソースの変更を高速にCloud上に同期させる

---
### コマンド
```
sam sync [--watch] --stack-name <your stack name> -t template.yml
```

---
### 仕組み
- 対象のStackに新しいAWS::CloudFormation::Stackを追加する

![1778482211051](image/sam_sync/1778482211051.png)

---
- 追加されているStackに依頼のLambda Layerが定義している

![1778482266974](image/sam_sync/1778482266974.png)

---
- このLayerを通じて、ローカルからクラウド上に同期できること

---
## 1.2 実行

---
### 一回目の実行
```
PS D:\my_study_repo\aws-practice\services\DynamoDB\src\1.CRUD_lambda> sam sync --stack-name test-dynamodb-crud-lambda

The SAM CLI will use the AWS Lambda, Amazon API Gateway, and AWS StepFunctions APIs to upload your code without 
performing a CloudFormation deployment. This will cause drift in your CloudFormation stack. 
**The sync command should only be used against a development stack**.

Confirm that you are synchronizing a development stack.

Enter Y to proceed with the command, or enter N to cancel:
 [Y/n]: Y
Building codeuri: D:\my_study_repo\aws-practice\services\DynamoDB\src\1.CRUD_lambda\src runtime: python3.11 architecture: x86_64     
functions: TestDynamoDBCRUDLambda                                                                                                    
requirements.txt file not found. Continuing the build without dependencies.                                                          
 Running PythonPipBuilder:CopySource                                                                                                 

Build Succeeded

Successfully packaged artifacts and wrote output template to file C:\Users\wangx\AppData\Local\Temp\tmplhuzu3n9.
Execute the following command to deploy the packaged template
sam deploy --template-file C:\Users\wangx\AppData\Local\Temp\tmplhuzu3n9 --stack-name <YOUR STACK NAME>


        Deploying with following values
        ===============================
        Stack name                   : test-dynamodb-crud-lambda
        Region                       : ap-northeast-1
        Disable rollback             : False
        Deployment s3 bucket         : aws-sam-cli-managed-default-samclisourcebucket-f2hmid8pro9f
        Capabilities                 : ["CAPABILITY_NAMED_IAM", "CAPABILITY_AUTO_EXPAND"]
        Parameter overrides          : {}
        Signing Profiles             : null

Initiating deployment
=====================


2026-05-11 15:35:35 - Waiting for stack create/update to complete

CloudFormation events from stack operations (refresh every 0.5 seconds)
---------------------------------------------------------------------------------------------------------------------------------
ResourceStatus                   ResourceType                     LogicalResourceId                ResourceStatusReason           
---------------------------------------------------------------------------------------------------------------------------------
UPDATE_IN_PROGRESS               AWS::CloudFormation::Stack       test-dynamodb-crud-lambda        User Initiated                 
UPDATE_IN_PROGRESS               AWS::CloudFormation::Stack       test-dynamodb-crud-lambda        Transformation succeeded       
CREATE_IN_PROGRESS               AWS::CloudFormation::Stack       AwsSamAutoDependencyLayerNeste   -                              
                                                                  dStack                                                          
CREATE_IN_PROGRESS               AWS::CloudFormation::Stack       AwsSamAutoDependencyLayerNeste   Resource creation Initiated    
                                                                  dStack                                                          
CREATE_COMPLETE                  AWS::CloudFormation::Stack       AwsSamAutoDependencyLayerNeste   -                              
                                                                  dStack                                                          
UPDATE_IN_PROGRESS               AWS::Lambda::Function            TestDynamoDBCRUDLambda           -                              
UPDATE_COMPLETE                  AWS::Lambda::Function            TestDynamoDBCRUDLambda           -                              
UPDATE_COMPLETE_CLEANUP_IN_PRO   AWS::CloudFormation::Stack       test-dynamodb-crud-lambda        -                              
GRESS                                                                                                                             
UPDATE_COMPLETE                  AWS::CloudFormation::Stack       test-dynamodb-crud-lambda        -                              
---------------------------------------------------------------------------------------------------------------------------------

                                                                                                                                     
Stack update succeeded. Sync infra completed.
```

---
### 二回目以降

```
PS D:\my_study_repo\aws-practice\services\DynamoDB\src\1.CRUD_lambda> sam sync --stack-name test-dynamodb-crud-lambda
                                                                                                                                                    
The SAM CLI will use the AWS Lambda, Amazon API Gateway, and AWS StepFunctions APIs to upload your code without                                     
performing a CloudFormation deployment. This will cause drift in your CloudFormation stack.                                                         
**The sync command should only be used against a development stack**.                                                                               
                                                                                                                                                    
Building codeuri: D:\my_study_repo\aws-practice\services\DynamoDB\src\1.CRUD_lambda\src runtime: python3.11 architecture: x86_64 functions:         
TestDynamoDBCRUDLambda                                                                                                                              
requirements.txt file not found. Continuing the build without dependencies.                                                                         
 Running PythonPipBuilder:CopySource                                                                                                                

Build Succeeded

Successfully packaged artifacts and wrote output template to file C:\Users\wangx\AppData\Local\Temp\tmp5hg4iv16.
Execute the following command to deploy the packaged template
sam deploy --template-file C:\Users\wangx\AppData\Local\Temp\tmp5hg4iv16 --stack-name <YOUR STACK NAME>

Template haven't been changed since last deployment, skipping infra sync...                                                                         
Queuing up code sync for the resources that require an update                                                                                       
Syncing Lambda Function TestDynamoDBCRUDLambda...                                                                                                   
11/May/2026:16:12:50: Finished syncing Lambda Function TestDynamoDBCRUDLambda.                                                                      
Syncing Layer TestDynamoDBCRUDLambdae09505abDepLayer...                                                                                             
SyncFlow [Layer TestDynamoDBCRUDLambdae09505abDepLayer]: Skipping resource update as the content didn't change                                      
11/May/2026:16:12:50: Finished syncing Layer TestDynamoDBCRUDLambdae09505abDepLayer. 
```

---
## 1.3 Lambdaを再確認すると、既に同期されている

## 1.4 最後、試験完了したら、作成したCloudformation Stackを削除