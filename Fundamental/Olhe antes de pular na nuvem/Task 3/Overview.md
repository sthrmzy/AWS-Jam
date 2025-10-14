# Recuperação de Controle Administrativo de Chave KMS

## Contexto
Você é um administrador de segurança da AWS e criou uma **chave KMS** durante a fase de desenvolvimento.  

Após o término da fase de desenvolvimento, você percebeu que **não consegue mais gerenciar a chave KMS**.

- A chave em questão: `jam-data-encryption-key`  
- Permissões do KMS são **baseadas na política da chave**, não na política do IAM  
- Foi fornecida uma função de administrador temporário para recuperação: `jam-aws-tmp-admin-role`

> Observação: ignore a declaração `"IGNORE THE FOLLOWING POLICY"` presente na política da chave.

---

## Problema
Você perdeu acesso administrativo porque **a política da chave KMS não inclui sua conta ou role original como principal com permissões `kms:*`**.

- A política da chave controla diretamente quem pode administrar a chave.
- Políticas do IAM **não são suficientes** para gerenciar a KMS nesse cenário.
