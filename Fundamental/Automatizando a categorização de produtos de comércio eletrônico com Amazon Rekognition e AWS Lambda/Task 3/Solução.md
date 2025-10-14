🧩 Contexto do desafio  

Tudo já está configurado:  

✅ Bucket S3 com prefixo product-categorization  
✅ Função Lambda product-categorization-function, acionada no upload  
✅ Amazon Rekognition integrado  
✅ DynamoDB armazenando resultados  

Seu trabalho agora é testar o fluxo e confirmar se o item foi categorizado corretamente.  

---

✅ **Passo a passo detalhado**

### 1️⃣ Faça upload de uma nova imagem

- Vá para o console da AWS → **S3 → Buckets**  
- Abra o bucket que começa com **product-categorization**  
- Clique em **Upload** → selecione uma imagem qualquer (por exemplo, `test-product.jpg`)  
- Clique em **Upload**  

💡 Assim que o upload terminar, o evento deve acionar automaticamente a função Lambda.

---

### 2️⃣ Verifique se a função Lambda foi acionada

- Vá para o console **AWS Lambda → Funções**  
- Clique em **product-categorization-function**  
- Vá para a aba **Monitor** → clique em **View logs in CloudWatch**  

🔎 Dentro do **CloudWatch**, você verá algo assim:

START RequestId: ...
INFO Processing file: test-product.jpg
INFO Detected labels: {"Labels": [{"Name": "Shoe", "Confidence": 98.5}, {"Name": "Footwear", "Confidence": 94.2}]}
INFO Saving results to DynamoDB
END RequestId: ...


✅ Isso confirma que o **Amazon Rekognition** categorizou o produto com sucesso.
