---
titulo: Quando a informação é da ligação
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 12
arquivo: capitulo-12.html
anterior: capitulo-11.html|Tipos de atributo e a chave
proximo: capitulo-13.html|Casos especiais
---

Desde o capítulo 2, a Vira-Página anota no caderno: quem pegou, qual livro, **em que dia**. O "quem" virou a entidade Leitor. O "qual livro" virou a entidade Livro. A ligação entre os dois virou o losango **pega emprestado**. Mas e o "em que dia"? Até agora, a **data do empréstimo** não tem onde morar.

Este capítulo resolve esse mistério. E, de quebra, mostra o momento em que um losango cresce tanto que precisa virar retângulo.

::: {.fala .dado}
Fácil! A data vai na ficha do leitor.
:::

::: {.fala .integra}
A Ana pegou cinco livros este ano. Em cinco datas diferentes. Qual delas vai na ficha dela?
:::

::: {.fala .dado}
...a mais bonita?
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **2 palavras novas**: atributo de relacionamento e entidade associativa. E vai aprender um teste muito útil para descobrir **de quem é** uma informação: o **teste do fixa e varia**.
:::

## 12.1 Uma informação que não é de ninguém sozinho

Olhe para a tabela de empréstimos da Vira-Página:

| **Leitor** | **Livro** | **Data do empréstimo** |
| --- | --- | --- |
| Ana | Dom Casmurro | 03/03 |
| Ana | O Cortiço | 15/04 |
| Pedro | Dom Casmurro | 20/05 |

Tente colocar a data na ficha da **Ana**. Qual data? 03/03 ou 15/04? Ela tem duas. Não cabe.

Tente colocar a data na ficha do **Dom Casmurro**. Qual? 03/03 (com a Ana) ou 20/05 (com o Pedro)? Também tem duas. Também não cabe.

Agora olhe para o **par**: (Ana, Dom Casmurro). Esse par tem **uma** data: 03/03. O par (Ana, O Cortiço) tem uma: 15/04. O par (Pedro, Dom Casmurro), uma: 20/05.

A data não é da Ana. Não é do livro. É **do encontro dos dois**.

::: {.fala .losangelo}
Uma data que só existe porque os dois se encontraram! Como o aniversário de namoro! Não é dele, não é dela: é deles!
:::

::: {.fala .integra}
Pela primeira vez, a comparação romântica está tecnicamente correta.
:::

## 12.2 O teste do fixa e varia

Para descobrir **de quem** é uma informação, existe um teste simples. Você **fixa** um lado e **varia** o outro, e observa se a informação muda.

**Rodada 1: fixe o leitor.** Fique só com a Ana e varie os livros. A data mudou? Sim: 03/03 com um livro, 15/04 com outro. Então a data **não é só da Ana**.

**Rodada 2: fixe o livro.** Fique só com o Dom Casmurro e varie os leitores. A data mudou? Sim: 03/03 com a Ana, 20/05 com o Pedro. Então a data **não é só do livro**.

**Rodada 3: fixe os dois.** Ana **e** Dom Casmurro juntos. Quantas datas? **Uma**. Então a data **é do par**, ou seja, **da ligação**.

::: {.caixa .guarde}
**💡 Guarde isto: o teste do fixa e varia**

- Se a informação **não muda** quando você fixa **um lado**, ela é **daquele lado** (atributo da entidade).
- Se ela **muda** dos dois jeitos, mas **fica uma só** quando você fixa **os dois**, ela é **da ligação** (atributo do relacionamento).

Faça o teste com o **nome** da Ana: fixe a Ana e varie os livros. O nome muda? Não: é sempre Ana. Então o nome é dela, do Leitor. Funciona.
:::

## 12.3 O atributo que mora no losango

Agora que você sabe que a data é da ligação, o desenho é simples: a bolinha fica **presa ao losango**, e não a um retângulo.

![Leitor ligado ao losango pega emprestado, ligado a Livro, com (0,n) dos dois lados. Uma bolinha chamada data do empréstimo está presa ao losango](imagens/p2-atributo-relacionamento.png){width=95%}

::: {.caixa .palavra}
**📖 Palavra nova: atributo de relacionamento**

**Atributo de relacionamento** é uma informação que **pertence à ligação**, e não a nenhuma das entidades sozinha. No desenho, a bolinha fica **presa ao losango**.

Na Vira-Página: **data do empréstimo**, presa ao losango **pega emprestado**.
:::

Repare também na cardinalidade do desenho: **(0,n)** dos dois lados. Faça as quatro perguntas do capítulo 10:

- Um livro pode nunca ter sido emprestado? Sim (chegou ontem) → 0. Pode ter sido emprestado a vários leitores? Sim, ao longo do tempo → n. Par **(0,n)** ao lado de Leitor.
- Um leitor pode nunca ter pegado nada? Sim (acabou de se cadastrar) → 0. Pode ter pegado vários? Sim → n. Par **(0,n)** ao lado de Livro.

É uma ligação **muitos para muitos** (N:N). E não é por acaso: atributos de relacionamento aparecem principalmente nas ligações muitos para muitos, porque é nelas que a informação não cabe em nenhum dos lados.

Outros exemplos do dia a dia:

| **Ligação** | **Informação da ligação** | **Por que não é de um lado só** |
| --- | --- | --- |
| Aluno **cursa** Disciplina | nota | A Carla tem uma nota em cada disciplina; cada disciplina tem uma nota para cada aluno |
| Ator **atua em** Filme | nome do personagem | O mesmo ator faz personagens diferentes em cada filme |
| Cliente **compra** Produto | quantidade | O mesmo cliente compra quantidades diferentes de cada produto |

## 12.4 Quando o losango não dá conta

O atributo no losango resolveu a data. Mas a coordenação da Vira-Página trouxe duas novidades:

**Novidade 1: "A Ana gostou tanto do Dom Casmurro que pegou de novo em outubro."** Agora o par (Ana, Dom Casmurro) apareceu **duas vezes**: uma em março, outra em outubro. Só que um losango guarda **cada par uma vez só**: ele diz se a Ana e o Dom Casmurro estão ligados ou não. Não tem como dizer "estão ligados duas vezes, em duas datas".

**Novidade 2: "Queremos saber qual voluntário registrou cada empréstimo."** Para isso, o empréstimo precisaria se **ligar** ao Voluntário. Mas lembre da regra do sanduíche, do capítulo 9: losangos só se ligam a **retângulos**. Um losango não pode se ligar a outro losango.

::: {.fala .losangelo}
Socorro! Eu não posso ter um losango como padrinho! Seria um padrinho de padrinho! A cerimônia viraria uma bagunça!
:::

As duas novidades pedem a mesma coisa: que o empréstimo deixe de ser só uma ligação e passe a ser tratado como **uma coisa**, com ficha própria. Uma coisa pode se repetir (dois empréstimos, duas fichas) e pode se ligar a outras coisas (ao voluntário que registrou).

## 12.5 A entidade associativa: o losango que vira retângulo

A solução tem um nome e um desenho muito expressivo: você **desenha um retângulo em volta do losango**. O losango continua ali, porque a ligação entre Leitor e Livro continua existindo. Mas agora, por fora, ele é também um retângulo, e retângulos podem se ligar a outros losangos.

![O losango Empréstimo aparece dentro de um retângulo, ligado a Leitor e a Livro com (0,n) dos dois lados. Uma bolinha data está presa ao retângulo. Abaixo, o retângulo-losango Empréstimo se liga ao losango registra, que se liga a Voluntário: (0,n) perto de Empréstimo e (1,1) perto de Voluntário](imagens/p2-entidade-associativa.png){width=95%}

::: {.caixa .palavra}
**📖 Palavra nova: entidade associativa**

**Entidade associativa** é um **relacionamento que passa a ser tratado como entidade**. Ele continua ligando as entidades de antes, mas agora também pode ter a sua própria ficha e se **ligar a outras entidades**.

No brModelo, ela é desenhada como **um losango dentro de um retângulo**.

Na Vira-Página: **Empréstimo**, que liga Leitor e Livro e, ao mesmo tempo, se liga a Voluntário pelo losango **registra**.
:::

Leia o desenho com calma, parte por parte:

1. **Empréstimo liga Leitor e Livro**, com (0,n) dos dois lados: a mesma ligação muitos para muitos de antes.
2. **Empréstimo tem o atributo data**: cada empréstimo tem a sua data. Como a Ana pode pegar o mesmo livro em datas diferentes, cada empréstimo é reconhecido pelo **leitor, pelo livro e pela data** juntos. São duas fichas diferentes: (Ana, Dom Casmurro, março) e (Ana, Dom Casmurro, outubro).
3. **Empréstimo se liga a Voluntário** pelo losango **registra**. As quatro perguntas: um empréstimo pode existir sem voluntário? Não → 1. Pode ter mais de um? Não → 1. Par **(1,1)** ao lado de Voluntário. Um voluntário pode não ter registrado nenhum? Sim → 0. Pode ter registrado vários? Sim → n. Par **(0,n)** ao lado de Empréstimo.

Leitura em voz alta: "Cada empréstimo é registrado por exatamente um voluntário. Cada voluntário registra de zero a muitos empréstimos."

::: {.fala .integra}
Agora sim. Cada empréstimo tem ficha, data e responsável. Eu consigo dormir.
:::

### Um outro jeito de desenhar a mesma coisa

Alguns professores e livros preferem não usar o losango dentro do retângulo. Eles desenham **Empréstimo como uma entidade comum** (um retângulo simples) e ligam ela a Leitor e a Livro com dois relacionamentos um para muitos:

- Leitor **faz** Empréstimo: cada empréstimo é de um leitor; cada leitor faz vários.
- Empréstimo **inclui** Livro: cada empréstimo é de um livro; cada livro aparece em vários empréstimos.

Os dois desenhos dizem **a mesma coisa** e, na Parte 3, viram as mesmas tabelas. As aulas de projeto de banco de dados da Universidade Federal de Pernambuco, por exemplo, mostram essa equivalência. Use o que o seu professor ou a sua equipe preferir; nesta apostila, usamos o losango dentro do retângulo porque ele lembra, só de olhar, que a coisa nasceu de uma ligação.

## 12.6 Como decidir: atributo, losango ou retângulo?

Você agora tem três lugares possíveis para uma informação. Use este roteiro, na ordem:

| **Pergunta** | **Se a resposta for sim** |
| --- | --- |
| 1. Fixando **um lado** só, a informação fica igual? | Ela é **atributo daquela entidade** |
| 2. Ela só fica igual fixando **os dois lados**? | Ela é **atributo do relacionamento** (bolinha no losango) |
| 3. O mesmo par pode se repetir no tempo, **ou** a ligação precisa se ligar a outra entidade? | O relacionamento vira **entidade associativa** (losango dentro do retângulo) |

## 12.7 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: a data na ficha do leitor**

É o primeiro impulso de todo mundo, inclusive do Dado. Mas o leitor tem várias datas, uma para cada empréstimo. Faça o teste do fixa e varia: fixou a Ana, a data mudou? Então não é dela.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: "data do último empréstimo" na ficha do livro**

Parece esperto: cada livro tem um último empréstimo só. Mas você perde todo o histórico. Quem pegou antes? Quantas vezes o livro saiu? E, se a data é a do último, ela é **derivada** (capítulo 11): dá para descobrir olhando os empréstimos. Guarde todos os empréstimos e calcule o último.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: ligar losango com losango**

"Pega emprestado" ligado direto ao losango "registra". Não pode: a regra do sanduíche vale sempre. Se uma ligação precisa se ligar a outra coisa, ela primeiro vira **entidade associativa** (ganha o retângulo em volta).
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: transformar todo losango em associativa**

A entidade associativa é a solução para um problema específico (par que se repete ou ligação que precisa se ligar a outra). Se nenhum dos dois acontece, o losango simples, talvez com um atributo, resolve. Não complique o desenho sem motivo.
:::

## 12.8 Exercícios

### Exercício 1 (resolvido: só acompanhe)

> "Na escola, cada aluno cursa várias disciplinas, e cada disciplina tem vários alunos. A escola quer guardar a **nota final** de cada aluno em cada disciplina."

Teste do fixa e varia com a nota:

- Fixe a Carla e varie as disciplinas: a nota muda (8 em Matemática, 9 em História). **Não é só da Carla.**
- Fixe Matemática e varie os alunos: a nota muda (8 da Carla, 6 do Bruno). **Não é só da disciplina.**
- Fixe Carla **e** Matemática: uma nota só, 8. **É da ligação.**

Desenho: **Aluno (0,n)** ◇ cursa ◇ **(1,n) Disciplina**, com a bolinha **nota final** presa ao losango **cursa**. (A cardinalidade depende das regras da escola; aqui, toda disciplina pode estar vazia, e todo aluno cursa pelo menos uma.)

### Exercício 2 (meio resolvido: complete)

> "Numa academia, os alunos se inscrevem em aulas (pilates, dança, natação). A academia quer guardar o **nome** de cada aula, o **telefone** de cada aluno e a **data de inscrição** de cada aluno em cada aula."

| **Informação** | **Fixando o aluno, muda?** | **Fixando a aula, muda?** | **É de quem?** |
| --- | --- | --- | --- |
| nome da aula | ________ | Não | Aula |
| telefone | Não | ________ | ________ |
| data de inscrição | ________ | ________ | ________ |

### Exercício 3 (sozinho: duas entidades, um relacionamento com atributo)

> "Uma loja de roupas quer guardar o nome e o telefone de cada **cliente**, e a descrição e o preço de cada **produto**. Um cliente pode comprar vários produtos, e um produto pode ser comprado por vários clientes. A loja quer saber **quantas unidades** de cada produto cada cliente comprou."

a) Quais são as entidades, os atributos de cada uma e o relacionamento?

b) Escreva a cardinalidade (as quatro perguntas). Considere que um cliente só é cadastrado quando compra algo, e que há produtos que ninguém comprou ainda.

c) Onde mora a **quantidade**? Use o teste do fixa e varia.

d) Desenhe o croqui e monte o dicionário de dados (com a coluna Tipo).

### Exercício 4 (agora vira associativa?)

Continue o exercício 3. A loja contou duas novidades:

- "O mesmo cliente volta e compra o mesmo produto outras vezes, e queremos guardar cada compra com a sua data."
- "Queremos saber qual **vendedor** atendeu cada compra."

a) Por que o losango simples não dá mais conta?

b) Desenhe a solução com uma entidade associativa **Compra** e o relacionamento com **Vendedor**. Escreva a cardinalidade de Compra com Vendedor.

### Exercício 5 (de quem é?)

Para cada informação, diga se é atributo da primeira entidade, da segunda ou da ligação:

a) Médico **atende** Paciente: a **especialidade** do médico.

b) Médico **atende** Paciente: a **data da consulta**.

c) Ator **atua em** Filme: o **ano de lançamento** do filme.

d) Ator **atua em** Filme: o **cachê** que o ator recebeu por aquele filme.

## 12.9 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que a nota passou pelas três rodadas do teste do jeito clássico: muda fixando um lado, muda fixando o outro, fica uma só fixando os dois.

**Exercício 2:** nome da aula: fixando o aluno, **muda** (o mesmo aluno faz pilates e dança) → é da **Aula**. Telefone: fixando a aula, **muda** (cada aluno da aula tem o seu telefone) → é do **Aluno**. Data de inscrição: fixando o aluno, **muda**; fixando a aula, **muda** → é **da ligação** (atributo do relacionamento se inscreve em).

**Exercício 3:** a) **Cliente**: nome, telefone. **Produto**: descrição, preço. Relacionamento: Cliente **compra** Produto. b) Pergunta 1 (a partir de um produto): pode não ter cliente? Sim (ninguém comprou ainda) → 0. Vários? Sim → n. Par **(0,n)** ao lado de **Cliente**. Pergunta 3 (a partir de um cliente): pode não ter produto? Não (só é cadastrado quando compra) → 1. Vários? Sim → n. Par **(1,n)** ao lado de **Produto**. Tipo: **N:N**. c) Fixando o cliente, a quantidade muda (2 camisetas, 1 calça). Fixando o produto, muda (a Carla levou 2 camisetas, o Bruno levou 5). Fixando os dois, é uma só. Então a quantidade é **atributo do relacionamento compra**. d) **Cliente (0,n)** ◇ compra ◇ **(1,n) Produto**, com a bolinha **quantidade** no losango. Dicionário, uma resposta possível:

| **Entidade ou relacionamento** | **Atributo** | **Tipo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- | --- |
| Cliente | nome | Comum | Nome completo do cliente | Carla Dias |
| Cliente | telefone | Comum | Telefone para contato | (27) 95555-0005 |
| Produto | descrição | Comum | Como o produto aparece na etiqueta | Camiseta branca P |
| Produto | preço | Comum | Preço de uma unidade, em reais | 49,90 |
| compra (relacionamento) | quantidade | Comum | Unidades daquele produto levadas pelo cliente | 2 |

Repare que a primeira coluna do dicionário agora pode ter o nome de um **relacionamento**, porque ele também tem atributo. E faltou uma chave em Cliente e em Produto! Se você criou um **código** para cada um, parabéns: aplicou o capítulo 11 sem ninguém pedir.

**Exercício 4:** a) Por dois motivos: o par (Carla, Camiseta) agora se **repete** em datas diferentes, e o losango guarda cada par uma vez só; e a compra precisa se **ligar** a Vendedor, mas losango não se liga a losango. b) Desenhe um retângulo em volta do losango, que passa a se chamar **Compra**, com os atributos **data** e **quantidade**. Ligue Compra ao losango **atende** (ou **registra**), e este a **Vendedor**. Cardinalidade: cada compra é atendida por exatamente um vendedor → **(1,1)** ao lado de Vendedor; cada vendedor atende de zero a muitas compras → **(0,n)** ao lado de Compra. Se você desenhou Compra como entidade comum, ligada a Cliente e a Produto por dois relacionamentos um para muitos, também está certo: é o outro jeito de desenhar a mesma coisa.

**Exercício 5:** a) Do **Médico**: fixando o médico, a especialidade não muda, qualquer que seja o paciente. b) **Da ligação**: o mesmo paciente vai a vários médicos, em várias datas. (E, se o mesmo paciente volta ao mesmo médico várias vezes, a ligação vira a entidade associativa **Consulta**.) c) Do **Filme**: fixando o filme, o ano é sempre o mesmo. d) **Da ligação**: o cachê muda de filme para filme e de ator para ator.
:::

## O que você aprendeu

- Algumas informações não são de nenhuma entidade sozinha: são **da ligação**. Ex.: a data do empréstimo.
- **Teste do fixa e varia:** fixe um lado e veja se a informação muda. Se só ficar uma fixando os dois lados, ela é da ligação.
- **Atributo de relacionamento:** bolinha presa ao **losango**. Aparece principalmente nas ligações **N:N**.
- Quando o **mesmo par se repete** no tempo ou a ligação **precisa se ligar a outra entidade**, o relacionamento vira **entidade associativa**: um **losango dentro de um retângulo**.
- A mesma situação também pode ser desenhada como uma **entidade comum** ligada às outras por dois relacionamentos 1:N. Os dois desenhos são equivalentes.

## No próximo capítulo

Faltam dois casos que aparecem em muitos bancos e costumam assustar no primeiro encontro. O primeiro: quando uma entidade se liga **com ela mesma** (um leitor que indica outro leitor). O segundo: quando várias entidades têm muita coisa em comum (livros e revistas são, os dois, itens do acervo). No **Capítulo 13: Casos especiais**, você vai ver que os dois têm desenhos simples e muito lógicos.

::: {.fala .losangelo}
Uma entidade que se casa com ela mesma? Eu já vi de tudo nesta profissão.
:::

## Para saber mais

O atributo de relacionamento e a entidade associativa, com o desenho do losango dentro do retângulo, fazem parte da abordagem de Heuser e do brModelo.

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 2 apresenta o atributo de relacionamento e a entidade associativa, com o exemplo clássico do relacionamento que precisa se ligar a outra entidade.
- **UNIVERSIDADE FEDERAL DE PERNAMBUCO (UFPE), Centro de Informática.** *Construção de diagramas ER*. Mostra que diferentes diagramas podem ser equivalentes, como o relacionamento muitos para muitos desenhado como entidade, e discute quando usar entidade associativa. [Abrir os slides](https://www.cin.ufpe.br/~if685/ConstrucaoDiagramaER.pdf).
- **CHEN, Peter Pin-Shan.** The entity-relationship model: toward a unified view of data. *ACM Transactions on Database Systems*, v. 1, n. 1, p. 9-36, mar. 1976. Já no artigo original, os relacionamentos também podem ter atributos próprios. [Ler o artigo no site do autor](https://www.csc.lsu.edu/~chen/pdf/erd-5-pages.pdf) (em inglês).
- **brModeloWeb**, para desenhar a sua própria entidade associativa e ver como a ferramenta a representa: [www.brmodeloweb.com](https://www.brmodeloweb.com).
