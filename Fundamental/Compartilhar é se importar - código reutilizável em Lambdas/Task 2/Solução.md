# 🔧 Passo a passo no Console AWS

### 1. Encontrar a camada existente

-   Vá até o **Console AWS Lambda**.
-   No menu lateral, clique em **Layers** (Camadas).
-   Localize a camada que você criou antes (`tattooine-common`).
-   Clique no nome da camada.

> 👉 Você verá que as camadas funcionam com versões (cada upload cria uma nova versão numerada).

---

### 2. Criar a nova versão

-   Dentro da camada, clique no botão **"Create version"** (Criar versão).
-   Em `Upload a .zip file`, escolha **Amazon S3 location** e insira:
    ```
    s3://aws-jam-challenge-resources/{sua_região}/lambda-layers-shared-code/task-two/layer-task-two.zip
    ```
    *(substitua `{sua_região}` pelo real, ex: us-east-1).*
-   Em **Compatible runtimes**, selecione `Node.js 18.x` e `Node.js 22.x`.
-   Em **Architecture**, escolha `x86_64`.
-   Clique em **Create**.
-   Isso criará uma nova versão da camada, sem apagar a antiga.

---

### 3. Anexar a nova versão a apenas uma função

-   Vá até a função que você quer testar, por exemplo:
    -   `LabStack-prewarm-...-ChallengeFunctionOne-...`
-   Na página da função, vá para a aba **Code**.
-   Role para baixo até a seção **Layers** (Camadas) e clique em **Edit** (Editar).
-   Na lista de camadas, clique no menu suspenso de versão da camada `tattooine-common` e selecione a versão mais recente (Versão 2).
-   Clique em **Save** (Salvar).
-   Agora só essa função estará rodando com a nova versão, enquanto a outra continua na versão antiga.

---

### 4. Testar

-   Execute um **Test** na função para garantir que ela consegue importar a nova biblioteca sem erro.

> 👉 **Resumindo:**
>
> -   Crie uma nova versão da camada no console.
> -   Aplique somente em uma função para testar.
> -   Se funcionar bem, você pode atualizar a outra também.