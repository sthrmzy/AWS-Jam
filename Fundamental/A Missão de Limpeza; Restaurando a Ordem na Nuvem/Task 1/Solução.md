## 🧭 Etapa 1 — Identificar as VPCs

1.  Acesse o console **Amazon VPC → Suas VPCs**.
2.  Localize as duas VPCs:
    * `VPC-A-marked-for-deletion`
    * `VPC-B-marked-for-deletion`
3.  Anote os IDs das VPCs (por exemplo, `vpc-0a1234567890abcd1` e `vpc-0b1234567890abcd2`).

---

## ⚠️ Etapa 2 — Verificar dependências

Antes de excluir, verifique se há recursos que impedem a remoção:

### Sub-redes (Subnets)

* Vá em **Sub-redes** → filtre pelo ID da VPC.
* Exclua todas as sub-redes dessa VPC.

### Tabelas de rotas (Route Tables)

* Vá em **Tabelas de rotas** → filtre pela VPC.
* Exclua as tabelas de rotas personalizadas (não é possível excluir a principal até excluir a VPC).

### Grupos de segurança (Security Groups)

* Vá em **Grupos de segurança** → filtre pela VPC.
* Exclua todos os grupos de segurança criados pelo usuário (o *default* é excluído junto com a VPC).

### Gateways NAT

* Vá em **Gateways NAT** → exclua os NAT Gateways associados.

### Internet Gateway (IGW)

* Vá em **Gateways da Internet** → verifique o que está anexado à VPC.
* **Desanexe** o IGW da VPC antes de excluí-lo.

### Interfaces de rede (ENI)

* Vá em **Interfaces de rede** → filtre pela VPC.
* Se houver interfaces em uso, verifique qual recurso as está utilizando (por exemplo, um NAT Gateway ou instância EC2).
* Exclua os recursos dependentes e, depois, as ENIs.

### Conexão de Peering de VPC

* Vá em **Conexões de Peering de VPC**.
* Localize a conexão entre `VPC-A` e `VPC-B`.
* Exclua o peering.
* Aguarde o status mudar para `deleted` antes de prosseguir.

---

## 🧹 Etapa 3 — Excluir as VPCs

Após confirmar que:

* Nenhuma sub-rede,
* Nenhum gateway (NAT ou Internet),
* Nenhuma interface de rede,
* Nenhuma conexão de peering,
* Nenhum recurso dependente restante,

➡️ Vá em **Suas VPCs**, selecione:

* `VPC-A-marked-for-deletion`
* `VPC-B-marked-for-deletion`

e clique em **Ações → Excluir VPC**.

---

## ✅ Etapa 4 — Verificação

* Após excluir ambas as VPCs, volte à tela do desafio e clique em **“Verificar meu progresso”**.
* Se todas as dependências forem removidas corretamente, a validação será concluída automaticamente.