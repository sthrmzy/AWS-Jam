# Desafio: Balanceamento de Carga para AWSome Shop

## Fundo
Agora que a alta disponibilidade foi entregue, John percebeu que a configuração atual retorna a mesma instância EC2 quando uma solicitação é enviada ao **Application Load Balancer**.

## Sua tarefa
Faça uma alteração na configuração para permitir que o tráfego seja roteado para **ambas as instâncias do EC2**.

## Começando
Abra o nome DNS do **Application Load Balancer** em um navegador da web.  

**Pergunta:** O que acontece quando você atualiza a janela do navegador várias vezes? Qual configuração do **Application Load Balancer** ou do **grupo de destino** pode causar isso?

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
Abra seu navegador. Navegue até o DNS do balanceador de carga. Atualize o navegador algumas vezes.  

Você deverá ver as informações de ambas as instâncias do EC2 no grupo de destino exibidas alternadamente.  

Copie os valores de **Key1** e **Key2** exibidos nas páginas da web. Cole esses valores na caixa de texto de resposta na parte superior da página do desafio.  

**Observação:** não coloque espaços entre os valores das chaves. Eles devem ser colados no formato **Key1Key2**.
