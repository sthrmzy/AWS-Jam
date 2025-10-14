## Fundo:

Então... decidi tentar eu mesmo. Implantei minhas funções sem a biblioteca "tattooine-common" - como você deve ter imaginado, recebi o erro `Runtime.ImportModuleError`. Para sua referência, compactei `tattooine-common` e coloquei no bucket do S3.

O que preciso fazer para que minhas funções possam ser importadas da biblioteca?

## Sua tarefa:

Para corrigir o erro de importação ausente, as duas funções precisam acessar `tattoonie-common`, mas como?

### Começando:

Navegue até o serviço AWS Lambda no Console AWS. Veja se há algum recurso na seção `Recursos Adicionais` adequado para isso.

### Inventário:

-   **Localização da biblioteca:** `s3://aws-jam-challenge-resources-{REPLACE_ME_AWS_REGION}/lambda-layers-shared-code/task-one/layer-task-one.zip`
    -   *Lembre-se de substituir `{REPLACE_ME_AWS_REGION}` pelo valor real, por exemplo, us-east-1.*
-   **A biblioteca é compatível com:** `Architecture: x86_64`, `Runtime: nodejs.22x`

#### Funções

-   `LabStack-prewarm-{random_str}-ChallengeFunctionOne-{random_str}`
-   `LabStack-prewarm-{random_str}-ChallengeFunctionTwo-{random_str}`

### Serviços que você deve usar:

-   Funções Lambda