# Configuração do Target Group para Alta Disponibilidade

## Passo a Passo

1. **Abra o console EC2 → Target Groups**  
   Localize o grupo-alvo associado ao seu ALB.

2. **Clique em “Targets” (Destinos)**  
   - Veja se suas instâncias EC2 aparecem listadas.  
   - Verifique o status: deve estar **“healthy”**.

3. **Se estiver “unhealthy” ou vazio**:  
   - Clique em **“Edit targets” → “Add to registered”** e adicione suas duas instâncias EC2.  
   - Confirme se a porta coincide com a porta onde o app web está rodando (geralmente **80**).

4. **Cheque o Health Check**  
   - Vá até a aba **Health checks** no grupo-alvo.  
   - Confirme:
     - **Protocol:** HTTP  
     - **Port:** 80  
     - **Path:** `/` (ou o endpoint principal da aplicação)  
   - Se sua aplicação responde em outro caminho (ex: `/index.html`), ajuste o path.

5. **Verifique o Security Group**  
   - O Security Group das instâncias EC2 deve permitir tráfego de entrada na porta **80** vindo do security group do ALB (não de “Anywhere”).

---

## ✅ Resultado esperado
Assim que as instâncias ficarem **“healthy”**, o erro **503** desaparecerá e você verá a página do site sendo carregada via o DNS do ALB — completando a validação automática da tarefa.
