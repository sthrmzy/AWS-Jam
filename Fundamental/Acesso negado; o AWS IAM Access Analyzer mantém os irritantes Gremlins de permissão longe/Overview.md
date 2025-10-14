Era uma vez uma empresa chamada "Cloud Kingdom" que utilizava a Amazon Web Services (AWS) para hospedar seus aplicativos e serviços há vários anos. Eles tinham diretrizes rigorosas de que o acesso aos seus buckets S3 deveria ser feito apenas pela zona de confiança (ou seja, a conta AWS na qual o bucket foi criado). No entanto, à medida que a empresa crescia, eles começaram a observar acessos maliciosos aos seus buckets S3, o que representa um enorme risco à segurança.

Um dia, a equipe de segurança do Cloud Kingdom se deparou com o AWS IAM Access…

Eles rapidamente configuraram o IAM Access Analyzer e executaram uma varredura em todo o ambiente AWS. Os resultados foram surpreendentes: eles descobriram que tinham várias descobertas, incluindo acesso aos recursos de fora da zona de confiança (sua própria conta AWS).

Agora, como consultor de nuvem na "Cloud Kingdom", você deve identificar e corrigir rapidamente o problema relatado em um dos buckets S3, que está afetando muito sua postura geral de segurança.