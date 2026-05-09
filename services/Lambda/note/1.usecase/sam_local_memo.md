# 0.总结下sam local

# 1.sam local的本质，是在本地模拟Lambda的执行或者提供本地的lambda endpoint

# 2.所以如果我们的lambda中有调用其他的如S3，DynamoDB，SQS的服务的话，是会访问真实的AWS云上的资源的

# 3.它是通过SAM命令实现的，也就是带入了我们本地配置的AWS Profile来执行，并不能检验云上的Role是否具备lambda所需的所有权限

# 4.sam local本身几乎不会产生成本，但是你的lambda 代码可能产生成本

