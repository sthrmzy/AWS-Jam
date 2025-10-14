# Fundo
A Acme Online , uma empresa de comércio eletrônico, está implementando uma solução automatizada para categorizar as imagens de seus produtos usando os serviços da AWS. Este sistema visa substituir o processo de categorização manual, que é demorado e propenso a inconsistências.

# Tarefa
Sua empresa de comércio eletrônico, Acme Online, configurou os componentes iniciais de um sistema automatizado de categorização de imagens de produtos usando os serviços da AWS. Os principais componentes desta solução incluem:

- Bucket do Amazon S3 (com prefixo "product-categorization") para armazenar todas as imagens de produtos
- Função do AWS Lambda chamada "product-categorization-function" projetada para processar e categorizar imagens
- Amazon Rekognition para classificação de imagens
- Amazon DynamoDB para armazenar os resultados da categorização

À medida que o cenário do e-commerce continua a evoluir, a Acme Online precisa garantir que nosso sistema automatizado de categorização de produtos seja capaz de lidar com a diversidade de imagens em nosso crescente catálogo. Algumas fotos de produtos podem exigir mais tempo de processamento do que outras, especialmente para nossos itens mais complexos.

Ao analisar o desempenho da função Lambda, considere avaliar as configurações atuais de tempo limite. Aumentar o tempo máximo de execução permitido para a função pode ajudar a garantir que ela processe completamente todas as imagens, mesmo as mais complexas, sem atingir o tempo limite prematuramente.The product team have advised to adjust the lambda timeout to it's maximum value.

Ao alinhar a janela operacional da nossa função Lambda com as necessidades do nosso portfólio de produtos, podemos aumentar a confiabilidade e a precisão do nosso processo de categorização automatizada. Isso, por sua vez, resultará em um banco de dados de produtos mais preciso e abrangente – uma vantagem crucial no competitivo mercado de e-commerce.

Lembre-se de que os recursos de nuvem oferecem a flexibilidade necessária para escalar nossas soluções à medida que nossos negócios crescem. Otimizar os parâmetros da função Lambda pode gerar eficiências operacionais significativas para a Acme Online.

## Serviços a utilizar
AWS Lambda

# Inventário
A função AWS Lambda nomeada product-categorization-functionjá foi criada.
Um bucket S3 com o prefixo "product-categorization" é configurado para receber imagens de produtos.

# Fluxo de trabalho:
- O usuário carrega a imagem no bucket do S3
- O bucket S3 deve acionar a função Lambda (mas isso não está acontecendo no momento)
- A função Lambda deve processar a imagem
- O Amazon Recogniton irá categorizar o item
- A tabela do DynamoDB será preenchida com novos itens junto com detalhes de categorização.

# Observação:
você tem permissões para modificar as configurações do bucket S3 e as configurações da função Lambda, mas não pode modificar o código da função Lambda ou as políticas do IAM.

# Começando
Revise a função existente do AWS Lambda chamada "product-categorization-function" e suas configurações. Analise os logs do CloudWatch associados à função Lambda para identificar a natureza dos erros que causam o encerramento prematuro.

# Validação
A tarefa será concluída automaticamente assim que você encontrar uma solução. Você pode conferir seu progresso clicando no Check my progressbotão na tela de detalhes do desafio.
