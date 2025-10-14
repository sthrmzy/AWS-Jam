# Desafio: Alta Disponibilidade para AWSome Shop

## Fundo
John, Gerente de Operações de TI da AWSome Shop, encarregou você de fornecer alta disponibilidade para o site da loja, que atualmente é executado em uma instância EC2. John entende que executar o site em uma única instância EC2 é arriscado, pois não oferece resiliência em caso de falha da instância.

## Sua tarefa
John encarregou você de fornecer alta disponibilidade para o site.

## Começando
Na página do serviço **Amazon EC2**, localize o endereço DNS do **Application Load Balancer** e abra-o em um navegador da web.  

**Pergunta:** Qual mensagem de erro você vê? O que isso significa?

## Inventário
Os seguintes já foram provisionados no ambiente:

- Um balanceador de carga de aplicativo  
- Ouvinte  
- Grupo-alvo  
- Duas instâncias EC2; elas contêm o aplicativo web.

## Serviços que você deve usar
- Balanceador de carga de aplicativo  
- Grupo-alvo

## Validação de Tarefas
A tarefa será concluída automaticamente assim que o **Application Load Balancer** for configurado corretamente.

## Mensagem de erro observada
503 Service Temporarily Unavailable