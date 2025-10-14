# 🔎 Passo a passo no Console da AWS

### 1. Confirme a região certa

-   Vá em `Output Properties` → `JamRegion` e anote a região do desafio.
-   No canto superior direito do console da AWS, altere para essa região.

---

### 2. Abra o IAM Access Analyzer

-   No console da AWS, procure por `IAM Access Analyzer`.
-   Clique nele para abrir.

---

### 3. Selecione o Analisador já criado

-   O desafio já criou um Analisador para você.
-   Clique no nome dele para ver as descobertas ativas.

---

### 4. Localize as descobertas do bucket JAM

-   Vá para a aba **Findings** (Descobertas).
-   Procure pelas descobertas que listam o bucket `S3` de desafio `JAM` como o recurso.
    -   *(Você vai ver algo do tipo: `arn:aws:s3:::<nome-do-bucket-jam>`).*

---

### 5. Copie o Finding ID

-   Clique na descoberta para ver seus detalhes.
-   Na página de detalhes, procure o campo **Finding ID**.
-   Ele terá o formato UUID, por exemplo:
    ```
    9d1bbab7-cfbe-41fe-8fb3-1a4818b2f273
    ```

---

### ✅ O que você deve responder

No campo de resposta da tarefa, insira exatamente o **Finding ID** que aparece para o bucket `JAM`.