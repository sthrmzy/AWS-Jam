## 🧭 Etapa 1 — Localizar o Grupo de Segurança

1.  Acesse o console **Amazon VPC → Rede e segurança → Grupos de segurança**.
2.  Na barra de pesquisa, digite:
    ```
    Production-SG-Marked-for-deletion
    ```
3.  Localize o ID (por exemplo, `sg-0abc123def456gh78`) — esse será o que você vai excluir.

---

## ⚠️ Etapa 2 — Identificar dependências

Se tentar excluir e aparecer um erro de dependência, siga estas verificações em ordem:

#### 🔹 1. Verifique se há Interfaces de Rede (ENIs) associadas

* Vá em **Interfaces de rede** no console da VPC.
* Filtre pelo ID do Grupo de Segurança (`sg-...`).
* Se aparecerem interfaces:
    * Verifique a coluna **"Tipo de recurso"** para descobrir o que está usando a interface (por exemplo, `EC2 Instance`, `Load Balancer`, `NAT Gateway` etc.).
    * Vá até o recurso correspondente e desassocie ou exclua a interface.

> 👉 **Exemplo:**
>
> Se for uma instância EC2, vá para o console **EC2 → Instâncias →** selecione a instância → guia **Segurança** → clique em **Editar grupos de segurança** → remova o grupo `Production-SG-Marked-for-deletion` e mantenha outro grupo (como o *default*).

#### 🔹 2. Verifique se há EC2s usando esse grupo

* Vá em **EC2 → Instâncias**.
* Use o filtro:
    ```
    group-id: sg-0abc123def456gh78
    ```
* Se houver alguma instância listada:
    * Pare a instância (se necessário).
    * Desassocie o grupo de segurança conforme explicado acima.
    * Tente excluir o grupo novamente.

#### 🔹 3. Verifique Load Balancers ou outros serviços

* Se não houver EC2s ou ENIs diretas:
    * Pode haver `Load Balancers (ALB/NLB)`, `RDS`, `ECS Services`, ou `Elastic Network Interfaces` de outros serviços usando o grupo.
    * Vá até **Interfaces de Rede** → identifique o **"Tipo de recurso"** de cada ENI ligada.
    * Vá ao serviço correspondente e remova o grupo da configuração de segurança.

---

## 🧹 Etapa 3 — Excluir o Grupo de Segurança

Após remover todas as associações:

1.  Volte a **VPC → Grupos de segurança**.
2.  Selecione `Production-SG-Marked-for-deletion`.
3.  Clique em **Ações → Excluir grupo de segurança → Confirmar**.

---

## ✅ Etapa 4 — Validação

* Volte para o console do desafio e clique em **“Verificar meu progresso”**.
* A validação será concluída automaticamente quando o grupo `Production-SG-Marked-for-deletion` for removido com sucesso.