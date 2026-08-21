# 1.Knownage

---

## 1.1 terraform apply的log

```
Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value: yes

aws_apigatewayv2_integration.terraform_api_gateway_integration: Creating...
aws_apigatewayv2_integration.terraform_api_gateway_integration: Creation complete after 1s [id=9qa31ha]
aws_apigatewayv2_route.terraform_api_gateway_route: Creating...
aws_apigatewayv2_route.terraform_api_gateway_route: Creation complete after 0s [id=7vqnlq4]

Apply complete! Resources: 2 added, 0 changed, 0 destroyed.

Outputs:

api_gateway_url = "https://hm9pkr72e1.execute-api.ap-northeast-1.amazonaws.com"
execution_arn = "arn:aws:execute-api:ap-northeast-1:787120170515:hm9pkr72e1"
invoke_arn = "arn:aws:apigateway:ap-northeast-1:lambda:path/2015-03-31/functions/arn:aws:lambda:ap-northeast-1:787120170515:function:terraform_test_lambda_function/invocations"
lambda_arn = "arn:aws:lambda:ap-northeast-1:787120170515:function:terraform_test_lambda_function"
PS D:\my_study_repo\aws-practice\Terraform\src\terraform_apigateway_lambda_4>
```

---

## 1.2 重点关心下

---

### Apigateway的execution_arn

---

### Lambda的invoke_arn ，确实和Lambda的正常arn不一样

---

## 1.3 搭建速度很快，执行完后可以通过api_gateway_url/hello 直接访问我们创建的Lambda

```
event:
{
    "version": "2.0",
    "routeKey": "GET /hello",
    "rawPath": "/hello",
    "rawQueryString": "",
    "headers": {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "content-length": "0",
        "host": "hm9pkr72e1.execute-api.ap-northeast-1.amazonaws.com",
        "priority": "u=0, i",
        "sec-ch-ua": "\"Chromium\";v=\"148\", \"Google Chrome\";v=\"148\", \"Not/A)Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "none",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
        "x-amzn-trace-id": "Root=1-6a048aea-08f07f3240b812f306bdac28",
        "x-forwarded-for": "110.173.243.159",
        "x-forwarded-port": "443",
        "x-forwarded-proto": "https"
    },
    "requestContext": {
        "accountId": "787120170515",
        "apiId": "hm9pkr72e1",
        "domainName": "hm9pkr72e1.execute-api.ap-northeast-1.amazonaws.com",
        "domainPrefix": "hm9pkr72e1",
        "http": {
            "method": "GET",
            "path": "/hello",
            "protocol": "HTTP/1.1",
            "sourceIp": "110.173.243.159",
            "userAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
        },
        "requestId": "dTqkph9etjMEMGA=",
        "routeKey": "GET /hello",
        "stage": "$default",
        "time": "13/May/2026:14:30:02 +0000",
        "timeEpoch": 1778682602141
    },
    "isBase64Encoded": false
}
```

## 1.4 for_each

**我们还可以用for_each来一次想创建多个integration和route**
```
locals {
    routes = [
        {
            "route_key" = "POST /test"
            "lambda" = aws_lambda_function.tf_lambda_function
        }
    ]
}
resource "aws_apigatewayv2_integration" "tf_api_gateway_integration" {
    for_each = { for route in local.routes : route.route_key => route }
    api_id = aws_apigatewayv2_api.tf_api_gateway.id
    integration_type = "AWS_PROXY"
    integration_uri = each.value.lambda.arn
    integration_method = "POST"
    payload_format_version = "2.0"
}

resource "aws_apigatewayv2_route" "tf_api_gateway_route" {
    for_each = { for route in local.routes : route.route_key => route }
    api_id = aws_apigatewayv2_api.tf_api_gateway.id
    route_key = each.value.route_key
    target = "integrations/${aws_apigatewayv2_integration.tf_api_gateway_integration[each.key].id}"
}
```

---

# 2. terraform destroy
