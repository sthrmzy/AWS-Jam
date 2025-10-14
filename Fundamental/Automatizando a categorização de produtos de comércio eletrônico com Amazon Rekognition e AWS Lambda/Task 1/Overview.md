Fundo  
A Acme Online , uma empresa de comércio eletrônico, está implementando uma solução automatizada para categorizar as imagens de seus produtos usando os serviços da AWS. Este sistema visa substituir o processo de categorização manual, que é demorado e propenso a inconsistências.  

Tarefa  
Sua empresa de comércio eletrônico, Acme Online, configurou os componentes iniciais de um sistema automatizado de categorização de imagens de produtos usando os serviços da AWS. Os principais componentes desta solução incluem:  

- Bucket do Amazon S3 (com prefixo "product-categorization") para armazenar todas as imagens de produtos  
- Função do AWS Lambda chamada "product-categorization-function" projetada para processar e categorizar imagens  
- Amazon Rekognition para classificação de imagens  
- Amazon DynamoDB para armazenar os resultados da categorização  

No entanto, o sistema não está funcionando conforme o esperado. Os usuários estão enviando arquivos para o bucket do Amazon S3, mas a função do AWS Lambda não está sendo acionada automaticamente. Como engenheiro, você precisa garantir que, quando os arquivos forem enviados para o S3, a função do Lambda seja acionada automaticamente para processar essas imagens.  

Serviços a utilizar  
- Amazon S3  
- AWS Lambda  

Inventário  
- A função AWS Lambda nomeada product-categorization-function já foi criada.  
- Um bucket S3 com o prefixo "product-categorization" é configurado para receber imagens de produtos.  

Fluxo de trabalho:  
1. O usuário carrega a imagem no bucket do S3  
2. O bucket S3 deve acionar a função Lambda (mas isso não está acontecendo no momento)  
3. A função Lambda deve processar a imagem  
4. O Amazon Recogniton irá categorizar o item  
5. A tabela do DynamoDB será preenchida com novos itens junto com detalhes de categorização.  

Observação: você tem permissões para modificar as configurações do bucket S3 e as configurações da função Lambda, mas não pode modificar o código da função Lambda ou as políticas do IAM.  

Começando  
Revise a configuração e as definições existentes S3 bucket (com o prefixo "categorização-do-produto") Lambda function.  
Identifique por que o Lambda function não está sendo acionado quando new files são carregados para o S3.  
Implemente uma solução para garantir que a função Lambda seja acionada automaticamente pelos uploads do S3.  
Teste a solução atualizada carregando novas imagens de produtos para o S3 bucket e verificando se o Lambda function é acionado.  

Validação  
A tarefa será concluída automaticamente assim que você encontrar uma solução. Você pode conferir seu progresso clicando no **Check my progress** botão na tela de detalhes do desafio.  
