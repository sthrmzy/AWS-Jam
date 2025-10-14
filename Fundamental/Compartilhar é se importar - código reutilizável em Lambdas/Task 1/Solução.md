# 🔧 Como corrigir

### Ir até o console do Lambda

1.  No AWS Console, procure por **Lambda**.
2.  No menu lateral, clique em **Layers** (Camadas).

---

### Criar a camada (Layer) com a biblioteca

1.  Clique em **Create layer** (Criar camada).
2.  **Nomeie como:** `tattooine-common`.
3.  Em `Upload a .zip file`, escolha **Amazon S3 location** e insira:
    ```
    s3://aws-jam-challenge-resources-{sua_região}/lambda-layers-shared-code/task-one/layer-task-one.zip
    ```
    > 🔄 **Substitua** `{sua_região}` pelo valor real (ex: `us-east-1`).

4.  Em **Compatible runtimes**, selecione `Node.js 22.x`.
5.  Em **Architecture**, escolha `x86_64`.
6.  Clique em **Create**.

---

### Associar a camada às funções

1.  Vá até cada função:
    -   `LabStack-prewarm-...-ChallengeFunctionOne-...`
    -   `LabStack-prewarm-...-ChallengeFunctionTwo-...`
2.  No menu lateral da função, clique em **Code**.
3.  Role para baixo até a seção **Layers** (Camadas).
4.  Clique em **Add a layer** (Adicionar camada).
5.  Escolha **Custom layers** (Camadas personalizadas).
6.  Selecione a camada `tattooine-common` que você criou na lista.
7.  Escolha a **versão** (provavelmente será a versão 1).
8.  Clique em **Add**.
9.  **Repita** o processo para a segunda função.

---

### Testar

Agora, ambas as funções terão acesso ao código dentro de `tattooine-common`.

Teste novamente a execução e o erro de importação deve desaparecer ✅.