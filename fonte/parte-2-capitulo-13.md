---
titulo: Casos especiais
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 13
arquivo: capitulo-13.html
anterior: capitulo-12.html|Quando a informação é da ligação
proximo: capitulo-14.html|Do texto ao diagrama
---

Com as quatro peças do MER (entidade, atributo, relacionamento e cardinalidade), mais o atributo de relacionamento e a entidade associativa, você já consegue desenhar a grande maioria dos bancos de dados do mundo. Este capítulo traz **dois casos especiais** que aparecem com frequência e costumam assustar no primeiro encontro. Não precisa: os dois usam peças que você já conhece, só que arrumadas de um jeito diferente.

::: {.fala .dado}
"Casos especiais" parece nome de capítulo difícil.
:::

::: {.fala .integra}
"Especial" quer dizer que acontece menos. Não que é mais difícil. Respire.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **4 palavras novas**: autorrelacionamento, papel, especialização e generalização. E vai reencontrar a palavra **herança**, que você conhece da vida, num sentido bem parecido.
:::

## 13.1 Quando a entidade se liga com ela mesma

A coordenação da Vira-Página teve uma ideia para trazer mais gente: **"indique um amigo"**. Todo leitor pode indicar outras pessoas para se cadastrar. Quem indica três amigos ganha um marcador de página exclusivo.

Para isso, o banco precisa guardar **quem indicou quem**. Mas repare: quem indica é um **leitor**. Quem é indicado também é um **leitor**. A ligação é entre **Leitor e Leitor**.

Não precisa criar duas entidades ("Leitor que indica" e "Leitor indicado"). A Ana, que indicou o Pedro, também pode ter sido indicada pela Carla. Ela é uma só, com uma ficha só. O que muda é o **papel** que ela faz em cada indicação.

::: {.caixa .palavra}
**📖 Palavra nova: autorrelacionamento**

**Autorrelacionamento** é um relacionamento que liga **uma entidade com ela mesma**. "Auto" quer dizer "a si mesmo", como em autorretrato.

No desenho, as **duas linhas** do losango voltam para o **mesmo retângulo**.

Na Vira-Página: **Leitor indica Leitor**.
:::

![O retângulo Leitor tem duas linhas que saem dele e chegam ao mesmo losango indica, uma por cima e outra por baixo. Na linha de cima está escrito quem indicou (0,1); na de baixo, indicado (0,n)](imagens/p2-autorrelacionamento.png){width=95%}

### Os papéis: quem é quem na ligação

Num autorrelacionamento, o desenho precisa dizer **qual linha é qual**. Senão, ninguém sabe se a Ana indicou o Pedro ou se o Pedro indicou a Ana. Para isso, cada linha ganha um nome: o **papel**.

::: {.caixa .palavra}
**📖 Palavra nova: papel**

**Papel** é o nome que diz **como** uma ocorrência participa de uma ligação. É como um crachá numa festa: a mesma pessoa pode estar com o crachá de "anfitriã" numa festa e de "convidada" em outra.

Na Vira-Página: na ligação **indica**, um leitor faz o papel de **quem indicou** e o outro, o papel de **indicado**.
:::

### A cardinalidade, com as quatro perguntas

A cardinalidade funciona igual, só que agora cada par fica **na linha do papel que está sendo contado**:

- **Pergunta 1** (a partir de um leitor indicado): ele pode ter chegado sem indicação de ninguém? Sim, a maioria chega sozinha → **0**.
- **Pergunta 2**: ele pode ter sido indicado por mais de um leitor? A coordenação decidiu que não: conta só a primeira indicação → **1**. Par **(0,1)**, na linha de **quem indicou**.
- **Pergunta 3** (a partir de um leitor que indica): ele pode não ter indicado ninguém? Sim → **0**.
- **Pergunta 4**: pode ter indicado vários? Sim, quanto mais, melhor (o marcador!) → **n**. Par **(0,n)**, na linha de **indicado**.

Leitura em voz alta: "Cada leitor foi indicado por **nenhum ou um** leitor. Cada leitor indicou **de zero a muitos** leitores."

::: {.fala .losangelo}
Uma entidade que se liga com ela mesma! Eu já fiz casamento de todo tipo, mas este é o mais econômico: um retângulo só para os dois noivos.
:::

### Outros autorrelacionamentos do dia a dia

| **Entidade** | **Ligação** | **Papéis** |
| --- | --- | --- |
| Funcionário | supervisiona | supervisor e supervisionado |
| Pessoa | é mãe de | mãe e filho |
| Disciplina | é pré-requisito de | a que vem antes e a que vem depois |
| Time | joga contra | mandante e visitante |

## 13.2 Quando várias entidades têm muito em comum

A Vira-Página começou a receber **revistas** de doação. Revista é diferente de livro: tem **número da edição** e não tem um autor só. Mas revista também é parecida com livro: tem **código** da etiqueta, tem **título**, fica na estante, pode ser emprestada.

Se você criar duas entidades separadas, Livro e Revista, vai repetir as mesmas bolinhas (código, título) nas duas, e vai precisar de dois losangos de empréstimo (Leitor pega emprestado Livro, Leitor pega emprestado Revista). Se você juntar tudo numa entidade só, a ficha do livro vai ter um campo "número da edição" sempre vazio, e a da revista, um campo "autor" sempre vazio.

Existe um caminho do meio, muito elegante: uma entidade **geral**, com o que todos têm em comum, e entidades **específicas**, com o que só cada um tem.

![Um retângulo Item do acervo, com as bolinhas código (preta) e título, está no alto. Abaixo dele, um triângulo com a legenda é um tipo de liga Item do acervo a dois retângulos: Livro, com a bolinha autor, e Revista, com a bolinha edição](imagens/p2-especializacao.png){width=95%}

Leia de cima para baixo: **Livro é um tipo de Item do acervo**. **Revista é um tipo de Item do acervo**. O triângulo é a peça nova do desenho, e o seu significado está na própria legenda: **"é um tipo de"**.

(No desenho, para simplificar, o autor aparece como um atributo de Livro. No croqui completo da Vira-Página, você já sabe, desde o capítulo 10, que Autor é uma entidade, ligada a Livro por uma ligação muitos para muitos.)

::: {.caixa .palavra}
**📖 Palavra nova: especialização**

**Especialização** é dividir uma entidade geral em **tipos mais específicos**, cada um com os seus atributos próprios. Desenho: um **triângulo** ligando a entidade geral às específicas.

Na Vira-Página: **Item do acervo** se especializa em **Livro** e **Revista**.
:::

::: {.caixa .palavra}
**📖 Palavra nova: generalização**

**Generalização** é o caminho contrário: juntar entidades parecidas numa entidade geral, com o que elas têm em comum. O desenho é **o mesmo triângulo**.

Especializar é olhar de cima para baixo ("que tipos de item existem?"). Generalizar é olhar de baixo para cima ("o que livro e revista têm em comum?"). Por isso, muitos livros falam das duas juntas: **generalização/especialização**.
:::

### A herança

Agora vem a parte mais bonita. A entidade Livro, no desenho, só tem a bolinha **autor**. Mas um livro tem código e título, não tem? Tem: ele **herda** esses atributos de Item do acervo.

É como herança de família: você não precisa comprar de novo a mesa que veio da sua avó. Ela já é sua. Livro não precisa de bolinhas de código e título: elas já são dele, porque ele **é um tipo de** Item do acervo.

::: {.caixa .guarde}
**💡 Guarde isto: a herança**

Tudo o que está na entidade geral **vale para todas as específicas**: os atributos, a chave e também as ligações.

- Livro **tem** código, título e autor.
- Revista **tem** código, título e edição.
- E o melhor: se você ligar **Leitor pega emprestado Item do acervo**, livros e revistas podem ser emprestados com **um losango só**.
:::

::: {.fala .integra}
Um losango de empréstimo para tudo o que está na estante. Isso, sim, é organização.
:::

::: {.fala .losangelo}
Uma cerimônia coletiva! Todos os itens do acervo, de uma vez! Economia de bolo!
:::

### Duas perguntas sobre a especialização

Quando desenhar uma especialização, duas perguntas ajudam a deixar a regra clara. Heuser e o brModelo permitem anotar as respostas no desenho:

**Pergunta 1: todo item precisa ser de algum tipo?** Se todo item do acervo for, obrigatoriamente, livro ou revista, a especialização é **total**. Se puder existir um item que não é nenhum dos dois (um mapa, um jogo de tabuleiro), ela é **parcial**.

**Pergunta 2: um item pode ser de dois tipos ao mesmo tempo?** Se não puder (um item é livro **ou** revista, nunca os dois), a especialização é **exclusiva**. Se puder (pense em Pessoa, que pode ser, ao mesmo tempo, Leitor e Voluntário), ela é **compartilhada**.

Na Vira-Página: a especialização de Item do acervo é **parcial** (a biblioteca também guarda alguns jogos) e **exclusiva** (nada é livro e revista ao mesmo tempo).

### Quando vale a pena especializar

Especializar dá trabalho, então só vale a pena quando os tipos têm **atributos próprios** ou **ligações próprias**. Se a única diferença entre livro e revista fosse a palavra "livro" ou "revista", bastaria um atributo **tipo** em Item do acervo. As aulas de projeto de banco de dados da UFPE trazem esse critério: atributo ou especialização? Se o tipo traz informações e ligações próprias, especialize; se não, use um atributo.

## 13.3 Para os curiosos: a entidade que depende de outra

::: {.caixa .guarde}
**💡 Uma curiosidade, sem cobrança**

Alguns livros falam de **entidade fraca**: uma entidade que **só existe por causa de outra** e que, sozinha, não tem uma chave própria. Exemplo clássico: os **dependentes** de um funcionário num plano de saúde. O dependente "Joãozinho" só faz sentido ligado ao funcionário; dois funcionários diferentes podem ter, cada um, um dependente chamado Joãozinho. Ele é identificado pelo **funcionário** mais o **nome**.

Na notação de Heuser e do brModelo, isso aparece como um **identificador externo**: parte da chave vem da entidade da qual ela depende. Você não vai precisar disso na Vira-Página, mas, se encontrar a expressão por aí, já sabe do que se trata.
:::

## 13.4 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: criar duas entidades iguais**

"Leitor que indica" e "Leitor indicado" como dois retângulos. É a mesma pessoa, com a mesma ficha: duplicar cria **redundância** (capítulo 3). Uma entidade só, com o autorrelacionamento.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: autorrelacionamento sem papéis**

As duas linhas saindo do mesmo retângulo, sem nome. Ninguém sabe quem indicou quem. Num autorrelacionamento, os **papéis são obrigatórios**.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: repetir os atributos herdados**

Desenhar código e título em Item do acervo **e de novo** em Livro e em Revista. Herança quer dizer que não precisa: o que está em cima vale para baixo. Repetir confunde e pode gerar **inconsistência** (e se alguém mudar um e esquecer o outro?).
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: especializar sem motivo**

Criar Livro Infantil, Livro Adulto e Livro Juvenil como especializações, sem que nenhum deles tenha atributo ou ligação própria. Isso é um atributo **faixa etária** em Livro, e não três retângulos novos.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 5: especialização é relacionamento**

O triângulo não é um losango. O losango diz que duas coisas **diferentes** se ligam ("Leitor pega emprestado Livro"). O triângulo diz que uma coisa **é um tipo da outra** ("Livro é um Item do acervo"). Teste com a frase: se a frase "**X é um tipo de Y**" fizer sentido, é especialização. Se precisar de um verbo de ação, é relacionamento.
:::

## 13.5 Exercícios

### Exercício 1 (resolvido: só acompanhe)

> "Numa empresa, cada **funcionário** pode ter um supervisor, que também é funcionário. Um supervisor pode supervisionar vários funcionários. O diretor não tem supervisor."

- **Entidade:** Funcionário (uma só).
- **Autorrelacionamento:** Funcionário **supervisiona** Funcionário.
- **Papéis:** supervisor e supervisionado.
- **Quatro perguntas:** um funcionário pode não ter supervisor? Sim (o diretor) → 0. Pode ter mais de um? Não → 1. **(0,1)** na linha de **supervisor**. Um funcionário pode não supervisionar ninguém? Sim → 0. Vários? Sim → n. **(0,n)** na linha de **supervisionado**.
- **Leitura:** "Cada funcionário tem nenhum ou um supervisor. Cada funcionário supervisiona de zero a muitos funcionários."

### Exercício 2 (meio resolvido: complete)

> "Num curso, algumas disciplinas exigem que o aluno já tenha feito outras antes. Uma disciplina pode exigir várias anteriores, e pode ser exigida por várias seguintes. Há disciplinas que não exigem nenhuma, e disciplinas que não são exigidas por nenhuma."

- **Entidade:** ________
- **Autorrelacionamento:** Disciplina ________ Disciplina.
- **Papéis:** ________ e ________.
- **Cardinalidade:** (____,____) e (____,____).
- **Tipo da ligação:** ________.

### Exercício 3 (sozinho: especialização)

> "Uma clínica veterinária guarda, de cada **animal**, um código, o nome e a data de nascimento. Para os **cães**, guarda também o porte (pequeno, médio ou grande). Para os **gatos**, se ele sai de casa ou não. A clínica só atende cães e gatos."

a) Qual é a entidade geral? Quais são as específicas?

b) Que atributos ficam em cada uma?

c) A especialização é total ou parcial? Exclusiva ou compartilhada?

d) Desenhe o croqui.

e) Se a clínica quiser registrar as **consultas**, com quem a entidade Veterinário se liga: com Animal, com Cão ou com Gato? Por quê?

### Exercício 4 (autorrelacionamento ou não?)

Diga se cada caso é um autorrelacionamento. Se for, escreva os papéis.

a) Pessoa **é casada com** Pessoa.

b) Leitor **pega emprestado** Livro.

c) Cidade **faz fronteira com** Cidade.

d) Usuário **segue** Usuário (numa rede social).

### Exercício 5 (especializar ou usar um atributo?)

Para cada caso, diga se vale a pena especializar ou se basta um atributo **tipo**:

a) Funcionários **CLT** (com carteira assinada, salário e férias) e **terceirizados** (com a empresa terceirizada e o número do contrato).

b) Produtos de cor **azul**, **verde** e **vermelha** numa loja de camisetas.

c) Veículos de uma frota: **carros** (com número de portas) e **caminhões** (com capacidade de carga e número de eixos).

## 13.6 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare como o diretor, "que não tem supervisor", gerou o **zero** do mínimo. Uma única exceção no texto muda o número.

**Exercício 2:** entidade: **Disciplina**. Autorrelacionamento: Disciplina **é pré-requisito de** Disciplina. Papéis: **pré-requisito** (a que vem antes) e **seguinte** (a que vem depois). Cardinalidade: **(0,n)** e **(0,n)**: uma disciplina pode não exigir nenhuma ou exigir várias, e pode não ser exigida por nenhuma ou ser exigida por várias. Tipo: **muitos para muitos** (N:N), com a entidade ligada a ela mesma.

**Exercício 3:** a) Geral: **Animal**. Específicas: **Cão** e **Gato**. b) Animal: código (chave), nome, data de nascimento. Cão: porte. Gato: sai de casa. c) **Total**: a clínica só atende cães e gatos, então todo animal é um dos dois. **Exclusiva**: nenhum animal é cão e gato ao mesmo tempo. d) Retângulo **Animal** no alto, com as três bolinhas; triângulo com a legenda **é um tipo de**; retângulos **Cão** (bolinha porte) e **Gato** (bolinha sai de casa). e) Com **Animal**: veterinário atende cães e gatos. Ligando com a entidade geral, um losango só resolve, e Cão e Gato herdam a ligação.

**Exercício 4:** a) **Sim**: papéis **cônjuge** e **cônjuge**. É um caso curioso, em que os dois papéis têm o mesmo nome, porque a ligação é igual dos dois lados. b) **Não**: são duas entidades diferentes. c) **Sim**: papéis **cidade** e **cidade vizinha**. d) **Sim**: papéis **seguidor** e **seguido**. E repare: aqui a ligação não é igual dos dois lados (eu posso seguir alguém que não me segue).

**Exercício 5:** a) **Especializar**: cada tipo tem atributos próprios (salário e férias de um lado; empresa e contrato do outro). b) **Atributo**: cor não traz nenhuma informação nova nem ligação própria; é só um campo **cor** em Produto. c) **Especializar**: carros e caminhões têm atributos próprios.
:::

## O que você aprendeu

- **Autorrelacionamento:** uma entidade ligada com **ela mesma**. As duas linhas voltam ao mesmo retângulo. Ex.: Leitor indica Leitor.
- **Papel:** o nome de cada linha num autorrelacionamento (quem indicou, indicado). É **obrigatório** nesse caso.
- A cardinalidade funciona igual, com o par na linha do papel que está sendo contado.
- **Especialização/generalização:** uma entidade geral e tipos específicos, ligados por um **triângulo** ("é um tipo de").
- **Herança:** os atributos e as ligações da entidade geral valem para todas as específicas.
- A especialização pode ser **total ou parcial** e **exclusiva ou compartilhada**.
- Só vale a pena especializar se os tipos tiverem **atributos ou ligações próprias**. Senão, basta um atributo **tipo**.

## No próximo capítulo

Você já tem todas as peças. Falta juntar tudo. No **Capítulo 14: Do texto ao diagrama**, o último da Parte 2, você vai receber um texto contando como a Vira-Página funciona e vai transformá-lo, em **quatro passos**, no croqui completo da biblioteca, com o dicionário de dados inteiro. É o seu primeiro projeto de banco de dados de verdade.

::: {.fala .dado}
Projeto de verdade! Vou chamar a minha família toda para ver!
:::

::: {.fala .integra}
A sua família toda é você mesmo, Dado. Em três números diferentes.
:::

## Para saber mais

O autorrelacionamento com papéis e a generalização/especialização estão no livro de Heuser e nos slides abertos baseados nele.

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 2 apresenta o autorrelacionamento com papéis, a generalização/especialização (total ou parcial, exclusiva ou compartilhada) e o identificador externo.
- **UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO (Ufes), Departamento de Informática.** *Banco de dados: modelagem conceitual*, slides de Vítor E. Silva Souza. Trazem o autorrelacionamento e a generalização/especialização. [Abrir os slides](https://www.inf.ufes.br/~vitorsouza/archive/2020/wp-content/uploads/academia-br-bdep-modelagem.pdf).
- **UNIVERSIDADE FEDERAL DE PERNAMBUCO (UFPE), Centro de Informática.** *Construção de diagramas ER*. Discute "atributo ou generalização/especialização?", com o exemplo do tipo de cliente. [Abrir os slides](https://www.cin.ufpe.br/~if685/ConstrucaoDiagramaER.pdf).
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 3 apresenta os papéis nos relacionamentos recursivos (como supervisor e supervisionado) e as entidades fracas; o capítulo 4 trata da especialização e da generalização, com outra notação.
