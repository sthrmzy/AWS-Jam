# 🛒 Fundo

A **Acme Online**, uma empresa de comércio eletrônico, implementou uma solução automatizada para categorizar imagens de seus produtos usando os serviços da **AWS**.  
O sistema foi projetado para otimizar o processo de categorização de produtos, melhorando a eficiência e a consistência.

---

# 🎯 Tarefa

Sua empresa de comércio eletrônico, **Acme Online**, configurou um sistema automatizado de categorização de imagens de produtos usando os serviços da **AWS**.  
Os principais componentes desta solução incluem:

- Um **bucket Amazon S3** para armazenar todas as imagens de produtos  
- Uma **função do AWS Lambda** acionada quando novas imagens são carregadas no bucket do S3  
- **Amazon Rekognition** para classificação de imagens  
- **Amazon DynamoDB** para armazenar os resultados da categorização  

O sistema agora está acionando a função Lambda quando novos arquivos são carregados no S3.  
Você será solicitado a validar se o **Amazon Rekognition** criou uma categoria correta para o item mais recente carregado no bucket do **Amazon S3**.

---

# 🧾 Inventário

- A função **AWS Lambda** nomeada `product-categorization-function` já foi criada.  
- As notificações de eventos do bucket **S3** são configuradas para acionar a função Lambda.

---

# 🔄 Fluxo de Trabalho

1. O usuário carrega a imagem no bucket do **S3**  
2. O bucket **S3** deve acionar a função **Lambda** *(mas isso não está acontecendo no momento)*  
3. A função **Lambda** deve processar a imagem  
4. O **Amazon Rekognition** irá categorizar o item  
5. A tabela do **DynamoDB** será preenchida com novos itens junto com detalhes de categorização

---

# ⚙️ Observação

Você tem permissões para **visualizar e modificar a configuração da função Lambda** e **os eventos de teste**,  
mas **não pode modificar o código da função Lambda** ou as **políticas do IAM**.

---

# 🚀 Começando

1. Carregue uma nova imagem no bucket do **Amazon S3** começando com o prefixo `product-categorization`.  
2. Analise os **logs do CloudWatch**, selecionando o grupo de logs associado à função Lambda para **ERRORS/INFO**.  
3. Confirme se a categorização está conforme o esperado na tabela do **Amazon DynamoDB**.  
4. Insira o **item mais recente categorizado** pelo **Amazon Rekognition** no campo *"Digite a resposta aqui"* para validação.

---

# ✅ Validação

A tarefa será concluída automaticamente assim que você encontrar uma solução.  
Você pode conferir seu progresso clicando no **Check my progress** botão na tela de detalhes do desafio.
