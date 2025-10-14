## Fundo

Você deve começar a procurar por acesso excessivamente permissivo ou políticas configuradas incorretamente que possam permitir acesso não autorizado ao bucket de desafio `JAM`. O `IAM Access Analyzer` é uma ferramenta poderosa para identificar e solucionar vulnerabilidades de segurança em seu ambiente `AWS`. Ao analisar políticas de recursos, listas de controle de acesso (ACLs) e outras configurações de permissões, o `IAM Access Analyzer` pode ajudar a identificar potenciais riscos de segurança e garantir que seus recursos estejam devidamente protegidos. Especificamente para o bucket de desafio `JAM`, o `IAM Access Analyzer` pode auxiliar na detecção e solução de quaisquer configurações incorretas ou políticas de acesso excessivamente permissivas que possam estar deixando o bucket vulnerável a acessos não autorizados.

## Sua tarefa

Sua tarefa é analisar as descobertas ativas no `IAM Access Analyzer`, que lista os buckets `S3` do desafio `JAM` como o recurso e identificar o `Finding ID`.

### Começando

Aguarde a conclusão do processo de criação do Analisador e inspecione as descobertas ativas para o bucket de desafio `JAM`. Examine as descobertas ativas que listam o bucket `S3` de desafio `JAM` como o recurso.

> **Observação:** certifique-se de ter feito login na região correta da `AWS` em que este desafio está sendo implementado. Você pode encontrar a região do desafio em `Output Properties` -> `JamRegion`.

### Inventário

O `AWS IAM Access Analyzer` já foi criado para você. Você pode encontrar o bucket `S3` do desafio `JAM` na seção `Output Properties`.

### Serviços que você deve usar

-   AWS IAM
-   Analisador de Acesso IAM
-   Amazon S3

### Validação de Tarefas

A tarefa será concluída quando você inserir a resposta correta `Finding ID` (listada no intervalo de desafios do `JAM`) no campo de resposta. Por exemplo: um exemplo `Finding ID` ficaria assim:

9d1bbab7-cfbe-41fe-8fb3-1a4818b2f273

> **Observação:** você não precisa corrigir nenhuma descoberta nesta tarefa. 