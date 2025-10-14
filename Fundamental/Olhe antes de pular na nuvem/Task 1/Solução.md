## Solução
### Passo 1 — Identificar sub-redes privadas

1. Console AWS → VPC → Subnets  
2. Verifique a **Route Table** associada a cada subnet.  
3. Sub-redes privadas têm rota para **NAT Gateway**.  
4. Anote os IDs das duas sub-redes privadas.

### Passo 2 — Editar configuração da Lambda

1. Console AWS → Lambda → `MyFunction` → **Configuration → VPC**  
2. Clique em **Edit VPC Configuration**  
3. **Desmarque** as sub-redes públicas:  
   - PublicSubnet1  
   - PublicSubnet2  
4. **Selecione** as sub-redes privadas:  
   - PrivateSubnet1  
   - PrivateSubnet2  
5. Salve as alterações

> Observação: o Lambda criará ENIs nas sub-redes privadas automaticamente.

### Passo 3 — Verificar Security Group

- Certifique-se de que o **Security Group da Lambda** permite saída (`Outbound`) para a Internet (0.0.0.0/0).  
- Certifique-se de que o **Security Group da EC2** permite entrada (`Inbound`) do SG da Lambda na porta do serviço (HTTP/HTTPS).

---

## Passo 4 — Testar a função

1. Console Lambda → `MyFunction` → **Test**  
2. Console CloudWatch → Logs → verifique se os erros de conexão desapareceram  
3. A função agora deve conseguir:
   - Acessar `http://example.com`  
   - Conectar à instância EC2 na subnet privada

---

## Explicação Técnica

- **Lambda em subnet pública**: não recebe IP público → sem acesso direto à Internet  
- **Lambda em subnet privada com NAT Gateway**: consegue acessar Internet e recursos internos  
- Mudança de sub-redes no Lambda é suficiente para corrigir o problema sem alterar infraestrutura existente

---

## Referência
[AWS Documentation: Conectando funções Lambda à sua VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html)
