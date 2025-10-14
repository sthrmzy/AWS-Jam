## Fundo

Agora que você encontrou um acesso excessivamente permissivo que poderia permitir acesso não autorizado ao bucket do desafio `Jam`, você precisa resolver essas políticas de acesso excessivamente permissivas que podem estar deixando o bucket aberto a acesso não autorizado.

## Sua tarefa

Sua tarefa é garantir que não haja descobertas ativas no `IAM Access Analyzer` que lista os buckets `S3` do desafio `JAM` como o recurso.

### Começando

Acesse o bucket de desafios `Jam` no console do `S3` e tente resolver o acesso excessivamente permissivo, conforme mencionado nas descobertas do `IAM Access Analyzer`.

### Inventário

O `AWS IAM Access Analyzer` já foi criado para você. Você pode encontrar o bucket `S3` do desafio `Jam` na seção `Output Properties`.

### Serviços que você deve usar

-   AWS IAM
-   Analisador de Acesso IAM
-   Amazon S3

### Validação de Tarefas

Para confirmar uma alteração feita para resolver a descoberta, talvez seja necessário verificar novamente o recurso relatado na descoberta usando o link `Verificar novamente` na página de detalhes `Descobertas` do `IAM Access Analyzer`.

A tarefa será concluída automaticamente assim que você corrigir o acesso excessivamente permissivo no bloco Desafio e a nova verificação mostrar o status de sucesso. Você também pode validar seu progresso selecionando o botão `Check my progress`.