# Correção de Lambda VPC - MyFunction

## Contexto
Você é um engenheiro de aplicação e está desenvolvendo uma função AWS Lambda.  
O código do aplicativo está completo e configurado para rodar dentro de uma VPC porque precisa:

- Acessar um recurso na Internet (`http://example.com`)  
- Acessar um servidor web hospedado em uma instância EC2 em uma **sub-rede privada**

A VPC, sub-redes e recursos relacionados (tabelas de rotas, gateways, etc.) já foram criados pela equipe de infraestrutura com a configuração padrão:

- 2 Sub-redes públicas  
- 2 Sub-redes privadas

---

## Problema
Ao executar a função `MyFunction`:

- A execução completa com sucesso, mas os logs do CloudWatch indicam erros de conectividade.
- Problema identificado: a função Lambda foi associada a **sub-redes públicas**, mas **não recebe IP público**.  
  - Lambda em sub-rede pública sem IP público **não consegue acessar a Internet**.

---

## Restrições
Não é permitido alterar:

- ENI (Elastic Network Interface)  
- Sub-redes na configuração da VPC  
- Tabelas de rotas  
- Gateway de Internet  
- Gateway NAT  
- Código do aplicativo

---

