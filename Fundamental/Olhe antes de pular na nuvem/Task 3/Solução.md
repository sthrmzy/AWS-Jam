## Solução

### Passo 1 — Assumir a função temporária de administrador
1. Console → IAM → Roles → `jam-aws-tmp-admin-role`  
2. Clique em **Assume Role** para adquirir permissões administrativas temporárias

### Passo 2 — Verificar política da chave
1. Console → KMS → Customer managed keys → `jam-data-encryption-key`  
2. Aba **Key Policy** → observe que seu usuário ou role original **não está listado** como principal administrativo

### Passo 3 — Corrigir política da chave
Adicione seu usuário/role original com permissão total (`kms:*`):

```json
{
  "Version": "2012-10-17",
  "Id": "key-default-1",
  "Statement": [
    {
      "Sid": "AllowRootAndAdmins",
      "Effect": "Allow",
      "Principal": {
        "AWS": [
          "arn:aws:iam::111122223333:root",
          "arn:aws:iam::111122223333:role/jam-aws-original-admin-role"
        ]
      },
      "Action": "kms:*",
      "Resource": "*"
    }
  ]
}
Substitua "jam-aws-original-admin-role" pelo ARN do seu usuário ou role original que deve ter controle administrativo.