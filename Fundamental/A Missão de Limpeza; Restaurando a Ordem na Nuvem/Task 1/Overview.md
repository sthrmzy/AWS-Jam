### Fundo

Alex, um antigo colega, tinha vários requisitos de Amazon Virtual Private Cloud (Amazon VPC) com comunicação bidirecional habilitada via conexão de peering de VPC para seu projeto. Eles queriam manter a VPC, portanto, ao criar os recursos usando a pilha do CloudFormation, definiram a política de exclusão para **Retain** alguns dos recursos. Como haviam concluído o projeto, esqueceram de excluir os recursos retidos antes de deixarem a empresa. Esses recursos remanescentes, identificados como riscos de segurança e potenciais passivos de custo, resistiram aos esforços de limpeza automatizada devido a dependências complexas. Agora, Jordan foi encarregado de identificar e excluir manualmente esses recursos retidos, garantindo que a conta da AWS esteja segura e econômica novamente.

### Sua Tarefa

Como Jordan, sua tarefa é excluir a VPC emparelhada que Alex criou. Ao executar a limpeza da VPC, você poderá encontrar um erro de dependência que precisará resolver e, eventualmente, prosseguir com a exclusão da VPC.

### Começando

1.  Acesse o **Console de Gerenciamento da AWS | VPC > Suas VPCs**.
2.  Procure VPCs que foram identificadas e marcadas para exclusão. Consulte a seção **Inventário** para verificar seus IDs de recursos.
3.  Prossiga selecionando as VPCs em questão e exclua-as.

---

### Inventário

* **Nuvem Privada Virtual da Amazon (Amazon VPC)**
    * `VPC-A-marked-for-deletion` (consulte Propriedades de saída para ID).
    * `VPC-B-marked-for-deletion` (consulte Propriedades de saída para ID).
* **Gateway de Internet**
* **Interfaces de Rede**
* **Gateway NAT**
* **Conexão de peering de VPC**

### Serviços que você deve usar

* **Nuvem Privada Virtual da Amazon (Amazon VPC)**

### Validação de Tarefas

A tarefa será concluída automaticamente após você excluir os VPCs em questão. Além disso, você pode verificar seu progresso clicando no botão "Verificar meu progresso" na tela de detalhes do desafio.