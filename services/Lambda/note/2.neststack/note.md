## 1.可以直接IMPORT父栈，并不需要父栈存在
```
aws cloudformation create-change-set `
  --stack-name wxtestnestStack `
  --change-set-name import-original-nested-stacks `
  --change-set-type IMPORT `
  --template-body file://import-parent-base.yml `
  --resources-to-import file://resources-to-import.json `
  --region ap-northeast-1 `
  --capabilities CAPABILITY_AUTO_EXPAND
```

## 2. 注意下resources-to-import.json里的LogicalResourceId是父栈import-parent-base.yml的资源名，而不是子template的资源名