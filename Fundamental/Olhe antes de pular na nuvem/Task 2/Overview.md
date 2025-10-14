# Diagnóstico e Correção de Permissões S3 para Lambda

## Contexto
Você participou de um projeto de modernização de aplicativos.  
Como arquiteto de infraestrutura, você criou:

- Um **bucket S3** para armazenamento CRUD  
- Uma **função IAM** para a função Lambda usar, com base no design CRUD  

Após implantar o modelo do CloudFormation, a equipe reportou que:

- A função Lambda **não consegue ler ou gravar objetos** no bucket S3, mesmo estando na mesma conta.

---

## Problema

O problema está relacionado à **permissão da função IAM atribuída à Lambda**:

- Muitas vezes, ao criar a política para Lambda, o `Resource` é definido apenas como o **bucket**:
```json
"Resource": "arn:aws:s3:::my-app-crud-bucket"
