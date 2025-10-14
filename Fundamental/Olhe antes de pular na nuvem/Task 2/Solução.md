# Solução

## Passo 1 — Identificar recursos

Console AWS → CloudFormation → Stack do projeto

- Verifique Outputs:

- BucketName → nome do bucket S3

LambdaRoleName → nome da função IAM

## Passo 2 — Editar política da função IAM

- Console AWS → IAM → Roles → LambdaRoleName

Localize a Inline Policy ou política gerenciada atribuída

Edite a política JSON para corrigir o Resource:

{
  "Effect": "Allow",
  "Action": [
    "s3:GetObject",
    "s3:PutObject"
  ],
  "Resource": "arn:aws:s3:::my-app-crud-bucket/*"
}

## Passo 3 — Testar a Lambda

- Console Lambda → função → Test

Verifique CloudWatch Logs para confirmar que agora a função consegue ler/gravar objetos no bucket S3.