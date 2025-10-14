Saudações, especialistas em AWS.
Sou um construtor da Tattooine. Preciso de seus conselhos.
Tenho duas funções Lambda (com certeza terei mais no futuro). Daimyo Fett passou por aqui e me mostrou uma biblioteca de utilitários tattooine-common.
Ela é desenvolvida e mantida coletivamente pelo Worker's District. Embora seja pequena agora, tenho certeza de que crescerá e terá mais recursos no futuro.

Anteriormente, eu o empacotava com ambas as minhas funções e o implementava sempre que implementava as funções.
Funciona, mas não acho...

1. não precisa ser implantado toda vez que eu implanto funções, para que minhas implantações sejam mais rápidas
2. não ocuparia uma quantidade cada vez maior de armazenamento de código à medida que o número de funções crescesse
3. minhas funções ainda podem especificar individualmente qual versão usar
Qual seria sua recomendação?