# 🔧 Passo a passo para corrigir o acesso do bucket JAM

### 1. Vá até o bucket JAM

-   **Console AWS** → **Amazon S3**
-   Localize o bucket indicado em `Output Properties` (bucket de desafio JAM).

---

### 2. Verifique a política do bucket

-   Dentro do bucket → aba **Permissions** (Permissões).
-   Veja a seção **Bucket Policy**.
-   Se houver algo parecido com a política abaixo, ela está excessivamente permissiva, permitindo acesso público total:

    ```json
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::nome-do-bucket/*"
    }
    ```

➡️ **Solução:**

A melhor prática é remover o acesso público (`"Principal": "*"`) e permitir o acesso apenas à sua própria conta AWS. Para isso, edite a política para que se pareça com o exemplo abaixo.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::SEU_ID_DE_CONTA_AQUI:root"
      },
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::nome-do-bucket/*"
    }
  ]
}