---
titulo: Codd e os balõezinhos
parte: Parte 1 · Antes das tabelas
numero: Capítulo 6
arquivo: capitulo-6.html
anterior: capitulo-5.html|Croqui, planta e obra
proximo: capitulo-7.html|Para os curiosos
---

Hoje parece óbvio guardar dados em tabelas. Mas nem sempre foi assim. Este capítulo conta a história de um matemático que olhou para uma coisa que você viu na escola, os **conjuntos**, aqueles balõezinhos com elementos dentro, e teve uma ideia que mudou o mundo dos bancos de dados.

::: {.caixa .guarde}
**💡 Guarde isto**

Este capítulo tem um pouco de história e **4 nomes chiques** para coisas que você já conhece: **domínio**, **tupla**, **relação** e **modelo relacional**.

Não precisa decorar nada agora. Esses nomes vão voltar na Parte 3, e aí você já vai estar íntimo deles.
:::

## 6.1 Antes de Codd: gaveta dentro de gaveta

Nos anos 1960, os computadores começaram a guardar muitos dados, mas de um jeito complicado. Os primeiros bancos de dados organizavam tudo em estruturas rígidas, como uma **árvore**: uma gaveta grande, com gavetas menores dentro, com gavetinhas dentro das gavetas.

Para achar um dado, era preciso saber **o caminho exato**: "abra a gaveta 3, depois a gaveta B, depois a pasta azul". Muitas vezes, para buscar uma informação simples, um especialista precisava escrever um programa inteiro. Era caro, lento e só gente muito técnica conseguia.

O mais famoso desses sistemas em árvore foi o IMS, da IBM, colocado à disposição dos clientes em 1969.

::: {.fala .dado}
Gaveta dentro de gaveta? Igual à minha gaveta de meias. Nunca acho o par.
:::

## 6.2 Quem foi Codd

**Edgar Frank Codd**, conhecido como Ted Codd, nasceu em 1923 na Inglaterra. Estudou matemática e química na Universidade de Oxford, foi piloto da Força Aérea Real na Segunda Guerra Mundial e, depois, foi trabalhar com computadores na IBM, nos Estados Unidos.

Em 1970, trabalhando no laboratório de pesquisa da IBM em San José, na Califórnia, ele publicou um artigo de nome comprido: *"A Relational Model of Data for Large Shared Data Banks"* (em português, algo como "Um modelo relacional de dados para grandes bancos de dados compartilhados").

A ideia central era simples e revolucionária:

1. **Guardar os dados em tabelas**, com linhas e colunas.
2. **Ligar as tabelas pelos próprios valores**, e não por caminhos escondidos. Exatamente como a carteirinha do capítulo 3: o número 12 na tabela de empréstimos aponta para a Maria na tabela de leitores.
3. **Quem usa não precisa saber como o computador guarda os dados por dentro.** Basta pedir o que quer. (Lembra da regra da Dona Íntegra, "ninguém mexe na estante, pede pra mim"? A ideia é essa.)

::: {.fala .integra}
Esse senhor entendia de organização. Eu gosto dele.
:::

## 6.3 Os balõezinhos

De onde Codd tirou a ideia das tabelas? Da matemática dos **conjuntos**, aquela dos balõezinhos que você talvez tenha visto na escola: um círculo com elementos dentro.

Vamos fazer como ele. Imagine dois balões:

- o **balão dos nomes**, com todos os nomes possíveis de leitores;
- o **balão dos bairros**, com todos os bairros possíveis da cidade.

Agora, para cada leitor, a gente liga um nome a um bairro com uma setinha:

![Dois balões, um de nomes e outro de bairros, com setinhas ligando cada nome ao seu bairro](imagens/baloes-codd.png){width=90%}

Cada setinha forma um **par**: (Maria, Centro), (João, Vila Nova), (Ana, Vila Nova), (Pedro, Centro). E agora, a mágica: escreva esses pares um embaixo do outro.

| **Nome** | **Bairro** |
| --- | --- |
| Maria | Centro |
| João | Vila Nova |
| Ana | Vila Nova |
| Pedro | Centro |

**Virou uma tabela!** Para Codd, uma tabela não passa disso: um conjunto de pares (ou trios, ou quartetos...) formados escolhendo um valor de cada balão.

Repare no bairro **Lagoa**: ele está no balão, mas ninguém mora lá ainda. O balão guarda **tudo o que é possível**; a tabela guarda **o que de fato aconteceu**.

::: {.fala .losangelo}
Que lindo... As setinhas são pequenos casamentos entre os balões. Eu choraria, se eu fosse de chorar. Eu sou.
:::

## 6.4 Os nomes chiques

Os matemáticos deram nomes a cada pedaço dessa história. Você já entendeu todos; agora é só batizar:

::: {.caixa .palavra}
**📖 Nome chique 1: domínio**

**Domínio** é o **balão**: o conjunto de todos os valores possíveis de uma coluna.

O domínio da coluna Bairro é {Centro, Vila Nova, Jardim, Praia, Lagoa}. Um valor que não está no balão, como "ontem", não pode entrar na coluna. (A Dona Íntegra adora domínios.)
:::

::: {.caixa .palavra}
**📖 Nome chique 2: tupla**

**Tupla** é cada **par, trio ou quarteto** escolhido, ou seja, **cada linha** da tabela. (Maria, Centro) é uma tupla.

O nome vem de palavras como "dupla", "tripla", "quádrupla".
:::

::: {.caixa .palavra}
**📖 Nome chique 3: relação**

**Relação** é o **conjunto de tuplas**, ou seja, **a tabela inteira**.

Para Codd, "relação" é o nome matemático da tabela.
:::

::: {.caixa .palavra}
**📖 Nome chique 4: modelo relacional**

**Modelo relacional** é o jeito de organizar os dados inventado por Codd: tudo guardado em **relações** (tabelas), ligadas umas às outras pelos valores.

Até hoje, é o modelo mais usado para guardar os dados de empresas.
:::

E como uma relação é um **conjunto**, ela herda duas regrinhas dos balões da escola, que vão ser muito úteis:

1. **Num conjunto, não há elementos repetidos.** Então, numa relação, não existem duas linhas exatamente iguais. (Lembra da redundância do capítulo 3?)
2. **Num conjunto, a ordem não importa.** {Maria, João} e {João, Maria} são o mesmo conjunto. Então, numa relação, tanto faz se a Maria está na primeira ou na última linha.

## 6.5 Ninguém acreditou de primeira

A ideia de Codd não fez sucesso da noite para o dia. Muita gente achou que era simples demais para funcionar, e a matemática dele assustava. Foi preciso provar na prática:

- Em **1973**, um grupo da própria IBM começou o **System R**, para mostrar que um banco relacional podia funcionar de verdade e com rapidez.
- Dois pesquisadores desse grupo, **Don Chamberlin** e **Raymond Boyce**, criaram a língua **SQL**, aquela que a Dona Íntegra fala.
- Segundo a própria IBM, a empresa de Larry Ellison que depois se chamaria **Oracle** lançou o primeiro banco relacional à venda, em **1977**. A IBM lançou o seu, o **DB2**, em **1983**.

Em **1981**, Codd recebeu o **Prêmio Turing**, considerado a maior honra da área (há quem o chame de "Nobel da computação"). E o modelo dele virou o jeito mais usado de guardar dados de empresas no mundo inteiro.

::: {.fala .dado}
Então tudo isso começou com uns balõezinhos? Eu devia ter prestado mais atenção nas aulas de matemática.
:::

## 6.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "Relacional vem de relacionamento"**

Esta é a pegadinha mais famosa da área. Parece que "banco relacional" se chama assim porque as tabelas se relacionam entre si. Mas não: o nome vem de **relação**, o nome matemático da **tabela**. Banco relacional quer dizer **banco feito de tabelas**. (As tabelas se ligam, sim, mas o nome não vem daí.)
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: "A ordem das linhas importa"**

Não importa. Como a relação é um conjunto, a primeira linha não é mais importante que a última. Se você quer os leitores em ordem alfabética, **pede** à Dona Íntegra para ordenar na hora de mostrar. A tabela em si não tem ordem.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: "O domínio é a coluna"**

Quase. A **coluna** é o espaço na tabela; o **domínio** é o balão de valores **que podem** entrar nela. A coluna Bairro mostra os bairros que aparecem hoje (Centro e Vila Nova); o domínio inclui também os possíveis que ainda não apareceram (Jardim, Praia e Lagoa).
:::

## 6.7 Exercícios

### Exercício 1 (montar os pares)

Balão das frutas: {Banana, Uva, Manga}. Balão das cores: {Amarela, Roxa, Verde, Vermelha}. Ligue cada fruta à sua cor e escreva a tabela que resulta.

### Exercício 2 (sobrou alguém?)

No exercício 1, alguma cor ficou sem fruta? O que isso mostra sobre a diferença entre o domínio e a tabela?

### Exercício 3 (dar nome aos bois)

Na tabela do exercício 1, aponte:

- a) uma tupla;
- b) a relação;
- c) o domínio da coluna Cor.

### Exercício 4 (pode ou não pode?)

Esta tabela é uma relação, no sentido de Codd? Por quê?

| **Nome** | **Bairro** |
| --- | --- |
| Maria | Centro |
| João | Vila Nova |
| Maria | Centro |

### Exercício 5 (a pegadinha da prova)

Um colega diz: "O banco se chama relacional porque as tabelas se relacionam umas com as outras". Explique, com suas palavras, o engano.

## 6.8 Gabarito comentado

::: gabarito
**Exercício 1:**

| **Fruta** | **Cor** |
| --- | --- |
| Banana | Amarela |
| Uva | Roxa |
| Manga | Verde |

(Se você ligou a manga ao vermelho, também vale: tem manga vermelha. O importante é cada fruta ter um par.)

**Exercício 2:** sim, a Vermelha (ou a Verde, se você escolheu a manga vermelha). Isso mostra que o **domínio** guarda todos os valores possíveis, e a **tabela** guarda só os que foram usados.

**Exercício 3:** a) Qualquer linha, por exemplo (Uva, Roxa). b) A tabela inteira, com as três linhas. c) {Amarela, Roxa, Verde, Vermelha}.

**Exercício 4:** não. A linha (Maria, Centro) aparece duas vezes, e num conjunto não existem elementos repetidos. Para virar uma relação, uma das duas linhas iguais precisa sair.

**Exercício 5:** o nome vem de **relação**, que é o nome matemático da **tabela**. "Banco relacional" quer dizer "banco feito de tabelas". As tabelas também se ligam entre si, mas não é daí que vem o nome.
:::

## O que você aprendeu

- Antes de 1970, os bancos de dados guardavam tudo em estruturas rígidas, como gavetas dentro de gavetas, e buscar um dado era difícil.
- **Edgar F. Codd**, matemático da IBM, propôs em 1970 guardar os dados em **tabelas**, ligadas pelos próprios valores.
- A ideia veio dos **conjuntos** (os balõezinhos): o **domínio** é o balão de valores possíveis; a **tupla** é cada linha; a **relação** é a tabela inteira.
- **Modelo relacional** é esse jeito de organizar os dados, e ele é usado até hoje no mundo inteiro.
- Relacional vem de **relação** (tabela), não de relacionamento.
- Numa relação não há linhas repetidas, e a ordem das linhas não importa.

## No próximo capítulo

O **Capítulo 7: Para os curiosos** é um passeio leve, para quem quer saber mais: quem são as pessoas que trabalham com bancos de dados, onde os bancos "moram" e que bancos são esses que **não** usam tabelas. É o último capítulo da Parte 1. Depois dele, o lápis passa para o Losângelo.

## Para saber mais

- **CODD, Edgar F.** A relational model of data for large shared data banks. *Communications of the ACM*, v. 13, n. 6, p. 377-387, jun. 1970. O artigo original (em inglês), que começa dizendo que os futuros usuários de grandes bancos de dados precisam ser protegidos de ter que saber como os dados estão organizados na máquina. [Ler o artigo](https://www.seas.upenn.edu/~zives/03f/cis550/codd.pdf).
- **IBM.** *The relational database*. Página de história da IBM (em inglês) sobre o surgimento do banco relacional, os primeiros bancos em árvore, o System R, a SQL de Chamberlin e Boyce e o DB2. [Abrir a página](https://www.ibm.com/br-pt/history/relational-database).
- **ENCYCLOPAEDIA BRITANNICA.** *Edgar Frank Codd*. Biografia de Codd (em inglês): nascido em 1923, na Inglaterra, e autor do artigo de 1970 que criou o modelo relacional, com ideias da teoria dos conjuntos. [Abrir a página](https://www.britannica.com/biography/Edgar-Frank-Codd).
- **ACM.** *Edgar F. ("Ted") Codd: A.M. Turing Award, 1981*. Página oficial do prêmio (em inglês), que explica que as relações podem ser desenhadas no papel como simples tabelas de linhas e colunas. [Abrir a página](https://amturing.acm.org/info/codd_1000892.cfm).
- **CHAMBERLIN, Don.** 50 years of queries. *Communications of the ACM*. Um dos criadores da SQL conta a história (em inglês), incluindo o IMS, da IBM, liberado aos clientes em 1969. [Ler o artigo](https://cacm.acm.org/research/50-years-of-queries).
