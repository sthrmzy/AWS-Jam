# ✅ Solução Passo a Passo

## 1️⃣ Abra o bucket S3
- No console da AWS, vá para **S3 → Buckets**.  
- Encontre o bucket cujo nome começa com `product-categorization`.  
- Clique nele.

## 2️⃣ Vá até a aba "Properties"
- Role até a seção **“Event notifications”** (Notificações de evento).  
- Veja se há algum evento configurado — provavelmente não há nenhum.

## 3️⃣ Crie uma nova notificação de evento
1. Clique em **`Create event notification`**.  
2. Dê um nome, por exemplo: `InvokeLambdaOnUpload`.  
3. Em **Event types**, selecione:  
   - ✅ `All object create events` (todos os eventos de criação de objetos).  
4. Em **Destination**, selecione:  
   - `Lambda function`.  
5. No menu suspenso, escolha:  
   - `product-categorization-function`.
