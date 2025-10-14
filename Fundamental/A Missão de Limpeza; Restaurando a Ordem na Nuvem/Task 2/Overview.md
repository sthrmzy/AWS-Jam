### Fundo

Após a exclusão bem-sucedida da VPC emparelhada, Jordan é informado sobre um Grupo de Segurança que faz parte de outro ambiente de VPC de produção e não é mais necessário, portanto, precisa ser removido. Jordan recebeu as informações sobre o identificador do recurso e foi solicitado a excluir o Grupo de Segurança remanescente.

### Sua Tarefa

Como Jordan, sua tarefa é excluir o Grupo de Segurança remanescente. Ao executar a limpeza do Grupo de Segurança, você poderá encontrar um erro de dependência que precisará resolver e, eventualmente, prosseguir com a exclusão do Grupo de Segurança.

### Começando

1.  Acesse o **Console de Gerenciamento da AWS | VPC > Rede e segurança > Grupos de segurança**.
2.  Procure o Grupo de Segurança que foi identificado e marcado para exclusão. Consulte a seção **Inventário** para verificar o ID do recurso.
3.  Prossiga selecionando o Grupo de Segurança em questão e exclua-o.

---

### Inventário

* **Nuvem Privada Virtual da Amazon (Amazon VPC)**
    * Grupo de segurança chamado `Production-SG-Marked-for-deletion`, consulte a seção Propriedades de saída para obter o ID do recurso.
* **Interfaces de Rede**
* **Instância do Amazon EC2**

### Serviços que você deve usar

* **Nuvem Privada Virtual da Amazon (Amazon VPC)**
* **Nuvem de Computação Elástica da Amazon (Amazon EC2)**

### Validação de Tarefas

A tarefa será concluída automaticamente após você excluir o Grupo de Segurança em questão. Além disso, você pode verificar seu progresso clicando no botão "Verificar meu progresso" na tela de detalhes do desafio.