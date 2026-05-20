resource "aws_sfn_state_machine" "sfn_a" {
  name     = "terraform-step-functions-test"
  role_arn = var.role_arn
  definition = jsonencode({
    Comment = "terraform sfn test"
    StartAt = "InvokeLambda"
    States = {
      InvokeLambda = {
        Type     = "Task"
        Resource = "arn:aws:states:::lambda:invoke"
        Parameters = {
          FunctionName = var.lambda_arn
          Payload = {
            message = "my first sfn with terraform"
          }
        }
        End = true
      }

    }
  })

}
