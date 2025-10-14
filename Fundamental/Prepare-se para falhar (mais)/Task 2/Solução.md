# Entendendo o Comportamento do Application Load Balancer

## 💡 O que está acontecendo
Quando você atualiza o DNS do **Application Load Balancer (ALB)** e vê sempre a mesma instância respondendo, significa que o ALB está roteando todas as requisições para a mesma instância EC2, em vez de alternar entre elas.

Isso normalmente ocorre por causa de uma configuração de **stickiness** (afinidade de sessão) ativada no **Target Group**.

---

## 🧩 Explicando a causa
A **stickiness** (ou session affinity) faz com que o ALB “grude” um usuário a uma instância específica.  
Ou seja, depois que você acessa uma vez, o ALB usa um cookie (`AWSALB`) para sempre te mandar para a mesma instância, até o cookie expirar.

- ➡️ Isso é útil para aplicativos que precisam de sessões persistentes.  
- ➡️ Mas neste desafio, queremos **balancear o tráfego entre as duas instâncias**, então precisamos desativar a stickiness.

---

## ⚙️ Como resolver

1. Abra o console da **AWS → EC2 → Target Groups**  
2. Localize o grupo-alvo que o seu ALB usa.  
3. Clique no grupo-alvo → Aba **“Attributes” (Atributos)**  
4. Encontre a configuração **“Stickiness”**  
5. Se estiver **“Enabled”**, clique em **“Edit” (Editar)**  
6. Marque como **“Disabled”**  
7. Salve as alterações

---

## 🧪 Teste o resultado

1. Volte ao navegador e abra o DNS do **Application Load Balancer** novamente.  
2. Atualize a página várias vezes (**F5**).  

Você deve ver algo como:

Instance ID: i-0a12b3456789cdef0
Key: Key1


E depois de atualizar:



Instance ID: i-0f98e7654321ba210
Key: Key2


Ou seja, as respostas alternam entre as duas instâncias EC2, mostrando que o **balanceamento de carga** está funcionando corretamente 🎯
