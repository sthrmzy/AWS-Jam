## Fundo:

Obrigado por fazer minhas funções funcionarem!

Há uma nova versão do `tattoinne common`, eu a carreguei no S3.

Gostaria de testar em uma função primeiro (qualquer uma das duas serviria). Você poderia me mostrar como fazer isso?

## Sua tarefa:

Lembra que na tarefa anterior você especificou a versão da camada ao conectá-la às funções? Gostaria de saber como criar uma nova versão.

### Começando:

Vamos encontrar a camada que você acabou de criar. Deve haver um botão em algum lugar.

### Inventário:

-   **Localização da biblioteca:** `s3://aws-jam-challenge-resources-{REPLACE_ME_AWS_REGION}/lambda-layers-shared-code/task-two/layer-task-two.zip`
    -   *Lembre-se de substituir `{REPLACE_ME_AWS_REGION}` pelo valor real, por exemplo, us-east-1.*

-   **A biblioteca é compatível com:** `Architecture: x86_64`, `Runtime: nodejs.22x`

-   **Funções:**
    -   `LabStack-prewarm-{random_str}-ChallengeFunctionOne-{random_str}`
    -   `LabStack-prewarm-{random_str}-ChallengeFunctionTwo-{random_str}`

-   **A biblioteca também é compatível com:** `Architecture: x86_64`, `Runtime: nodejs.18x`

### Serviços que você deve usar:

-   Funções e camadas Lambda