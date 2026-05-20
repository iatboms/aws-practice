resource "aws_iam_role" "stepfunctions-role" {
  name = "wx-terraform-stepfunction-role"
  assume_role_policy = jsonencode({
    Version="2012-10-17"
    Statement= [
        {
            Effect = "Allow"
            Principal = {
                Service = "states.amazonaws.com"
            }
            Action = "sts:AssumeRole"
        }
    ]
  })
}

resource "aws_iam_role_policy" "stepfunctions-role-inline-policy" {
  role = aws_iam_role.stepfunctions-role.name
  policy = jsonencode({
    Version="2012-10-17"
    Statement=[
        {
            Effect="Allow"
            Action=[
                "lambda:InvokeFunction"
            ]
            Resource=var.resource_arn
        }
    ]
  })
}