# 1. sam local invoke

*目的として、ローカルでもLambdaを実行することが可能である*
*Dockerに依存しているため、DockerHubを先に起動してください*

---
## 1.1下記のEventでLambdaを呼び出す時、ローカルからシミュレーション可能

- S3 Event
- EventBridge Event
- SNS/SQS Event
- Others Event

---
## 1.2　使い方

```
sam build -t template.yml
sam local invoke FunctionLogicalId -e event.json
```
※ymlファイル名はデフォルトのtemplate.ymlの場合、-tのパラメータを省略可

---
## 1.3 サンプル

```
sam local invoke TestLambda -e .\event.json -t template1.yml
Invoking lambda_function.lambda_handler (python3.12)                                                                                                                          
Local image is up-to-date                                                                                                                                                     
Using local image: public.ecr.aws/lambda/python:3.12-rapid-x86_64.                                                                                                            
                                                                                                                                                                              
Mounting D:\my_study_repo\aws-practice\services\Lambda\src\1.usecase\sam_local_invoke\src as /var/task:ro,delegated, inside runtime container                                 
SAM_CONTAINER_ID: 0887509793b3d43a83cb01f0c222a4a1fcc6ea030528099e81dcbd1cae334e9e                                                                                            
START RequestId: dde82e69-ca28-4f85-9950-6ee09b11ec76 Version: $LATEST
Received event: {
  "name": "wang"
}
Response from lambda function: {
  "statusCode": 200,
  "body": "\"Hello from Lambda!\""
}
END RequestId: 76b7958a-2f98-4781-9af7-749edb8b162c
REPORT RequestId: 76b7958a-2f98-4781-9af7-749edb8b162c  Init Duration: 0.02 ms  Duration: 96.82 ms      Billed Duration: 97 ms  Memory Size: 128 MB     Max Memory Used: 128 MB
{"statusCode": 200, "body": "\"Hello from Lambda!\""}
```
---

# 2. sam local start-api

*目的として、ローカルでAPIGateway+Lambdaのシミュレーションが可能である*

---
## 2.1 API Gateway 触发 Lambdaのシミュレーション

```
HTTP 路由
GET/POST
path parameter
query string
request body
```

---
## 2.2 使い方

### 2.2.0.前提として、CloudFormationのtemplate.ymlにはLambdaにバインドするEventの定義がある

```#
Events:
  HelloApi:
    Type: Api
    Properties:
      Path: /hello
      Method: get
```

---
### 2.2.1.サーバーを立ち上げる

```
sam build
sam local start-api -t template.yml
```

- レスポンス

```
sam local start-api -t template1.yml
Mounting TestLambda at http://127.0.0.1:3000/hello [GET]                                                                                                                                           
You can now browse to the above endpoints to invoke your functions. You do not need to restart/reload SAM CLI while working on your functions, changes will be reflected instantly/automatically. If 
you used sam build before running local commands, you will need to re-run sam build for the changes to be picked up. You only need to restart SAM CLI if you update your AWS SAM template          
2026-05-09 00:31:46 WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:3000
2026-05-09 00:31:46 Press CTRL+C to quit
Invoking lambda_function.lambda_handler (python3.12)                                                                                                                                               
Local image is up-to-date                                                                                                                                                                          
Using local image: public.ecr.aws/lambda/python:3.12-rapid-x86_64.  
```

※ymlファイル名はデフォルトのtemplate.ymlの場合、-tのパラメータを省略可

---
### 2.2.2.サーバーにアクセス

```#
curl -X GET http://127.0.0.1:3000/hello \
-H "Content-Type: application/json" \
-d '{"name":"xixi"}'
```

- レスポンス

```
curl -X GET http://127.0.0.1:3000/hello \
-H "Content-Type: application/json" \
-d '{"name":"xixi"}'
"Hello from Lambda!"
```

---
### 2.2.3.サーバー側のログ

```
SAM_CONTAINER_ID: 93b3c98d2acdcab6ae694bca9e9e3b40abc8ca457543a1248ee8245bb8c00222                                                                                                                 
START RequestId: 964751e6-e86f-4fc8-966c-880be9c5440e Version: $LATEST
Received event: {
  "body": "{\"name\":\"xixi\"}",
  "headers": {
    "Accept": "*/*",
    "Content-Length": "15",
    "Content-Type": "application/json",
    "Host": "127.0.0.1:3000",
    "User-Agent": "curl/8.12.1",
    "X-Forwarded-Port": "3000",
    "X-Forwarded-Proto": "http"
  },
  "httpMethod": "GET",
  "isBase64Encoded": false,
  "multiValueHeaders": {
    "Accept": [
      "*/*"
    ],
    "Content-Length": [
      "15"
    ],
    "Content-Type": [
      "application/json"
    ],
    "Host": [
      "127.0.0.1:3000"
    ],
    "User-Agent": [
      "curl/8.12.1"
    ],
    "X-Forwarded-Port": [
      "3000"
    ],
    "X-Forwarded-Proto": [
      "http"
    ]
  },
  "multiValueQueryStringParameters": null,
  "path": "/hello",
  "pathParameters": null,
  "queryStringParameters": null,
  "requestContext": {
    "accountId": "123456789012",
    "apiId": "1234567890",
    "domainName": "127.0.0.1:3000",
    "extendedRequestId": null,
    "httpMethod": "GET",
    "identity": {
      "accountId": null,
      "apiKey": null,
      "caller": null,
      "cognitoAuthenticationProvider": null,
      "cognitoAuthenticationType": null,
      "cognitoIdentityPoolId": null,
      "sourceIp": "127.0.0.1",
      "user": null,
      "userAgent": "Custom User Agent String",
      "userArn": null
    },
    "path": "/hello",
    "protocol": "HTTP/1.1",
    "requestId": "b130548b-6d20-472c-95f9-ca09b86cf18d",
    "requestTime": "08/May/2026:15:31:45 +0000",
    "requestTimeEpoch": 1778254305990,
    "resourceId": "123456",
    "resourcePath": "/hello",
    "stage": "Prod"
  },
  "resource": "/hello",
  "stageVariables": null
}
Response from lambda function: {
  "statusCode": 200,
  "body": "\"Hello from Lambda!\""
}
END RequestId: 59368ea2-c310-4aad-8e53-92fb0dbed000
REPORT RequestId: 59368ea2-c310-4aad-8e53-92fb0dbed000  Init Duration: 0.02 ms  Duration: 31.06 ms      Billed Duration: 32 ms  Memory Size: 128 MB     Max Memory Used: 128 MB

No Content-Type given. Defaulting to 'application/json'.                                                                                                                                           
2026-05-09 00:35:06 127.0.0.1 - - [09/May/2026 00:35:06] "GET /hello HTTP/1.1" 200 -
```

---
### 2.2.4.試験終わりましたら、サーバーを停止

```
ctrl+c
Terminate batch job (Y/N)? Y
```

---

# 3. sam local start-lambda

*目的として、ローカルでLambda Endpointを起動することができる*

---
## 3.1 簡単に説明すると、別の環境から当該Lambdaを呼び出すことができる

- AWS Lambda Invoke API

---

## 3.2 使い方

### 3.2.1. サーバーを起動する

```
sam build
sam local start-lambda -t template.yml
```

---
- サンプル

```
sam local start-lambda -t template1.yml
Starting the Local Lambda Service. You can now invoke your Lambda Functions defined in your template through the endpoint.                                                                         
2026-05-09 00:48:09 WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:3001
2026-05-09 00:48:09 Press CTRL+C to quit
```
※ymlファイル名はデフォルトのtemplate.ymlの場合、-tのパラメータを省略可

---
### 3.2.2.他のTerminalから当該Lambdaを呼び出す

```
aws lambda invoke \
--function-name TestLambda \
--endpoint-url http://127.0.0.1:3001 \
--payload '{"name":"jiuan"}' \
--cli-binary-format raw-in-base64-out \
response.json
```

---
- 这里我们只能传logicalId,而不是具体的FunctionName

![1778255635565](image/sam_local/1778255635565.png)

- 之后我们可以在response.json里看结果，或者看Server的日志
- response.json

```
{"statusCode": 200, "body": "\"Hello from Lambda!\""}
```

---
### 3.2.3.Server logs

```
SAM_CONTAINER_ID: 8f2f21297232ba8f4ad0ed94a84490d789e76b5d52ee1745cfc56fe7aa3630ba                                                                                                                 
START RequestId: 6b8470b7-dbfd-443d-9491-48b17475dc09 Version: $LATEST
Received event: {
  "name": "jiuan"
}
Response from lambda function: {
  "statusCode": 200,
  "body": "\"Hello from Lambda!\""
}
END RequestId: b0df0fd4-a681-4e9d-a008-e62b740a1817
REPORT RequestId: b0df0fd4-a681-4e9d-a008-e62b740a1817  Init Duration: 0.02 ms  Duration: 30.38 ms      Billed Duration: 31 ms  Memory Size: 128 MB     Max Memory Used: 128 MB

2026-05-09 00:53:11 127.0.0.1 - - [09/May/2026 00:53:11] "POST /2015-03-31/functions/TestLambda/invocations HTTP/1.1" 200 -
```

---

### 3.2.4. 試験終わりましたら、サーバーを停止

```
ctrl+c
Terminate batch job (Y/N)? Y
```

---
# 4. 他のAWS Serviceをローカルからアクセスしてみる

---
## 4.1 S3アクセス
- 参照ソース(services\Lambda\src\1.usecase\sam_local_access_s3)
- ymlの環境変数BUCKET_NAMEを自分のAWS環境に合わせて変更
- lambda_function.pyの変数key_nameもS3バケットにあるファイルに合わせて修正

---
## 4.2 sam local invokeを実行
```
PS D:\my_study_repo\aws-practice\services\Lambda\src\1.usecase\sam_local_access_s3> sam local invoke SamLocalAccessS3Lambda                             
Invoking lambda_function.lambda_handler (python3.13)                                                                                                                                
Local image is up-to-date                                                                                                                                                           
Using local image: public.ecr.aws/lambda/python:3.13-rapid-x86_64.                                                                                                                  
                                                                                                                                                                                    
Mounting D:\my_study_repo\aws-practice\services\Lambda\src\1.usecase\sam_local_access_s3\src as /var/task:ro,delegated, inside runtime container                                    
SAM_CONTAINER_ID: 6d57e1ead496023e95aeebd0949164467acc1cf1f7e8e145f50c5bf1b52ac727                                                                                                  
START RequestId: 2d9d67bd-8719-487d-b6da-8e31064dad0f Version: $LATEST
Received event: {}
body:[

{

        "user_name":"xixi",

        "age":18

},

{

        "user_name":"jiuan",

        "age":17

}

]
END RequestId: 655a21c2-9c7b-4e3a-966a-544d38a1ba68
REPORT RequestId: 655a21c2-9c7b-4e3a-966a-544d38a1ba68  Init Duration: 0.03 ms  Duration: 385.64 ms     Billed Duration: 386 ms Memory Size: 128 MB     Max Memory Used: 128 MB
{"statusCode": 200, "body": "\"s3 access success!\""}
```

