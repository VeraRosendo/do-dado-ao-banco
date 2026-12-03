---
titulo: Croqui, planta e obra
parte: Parte 1 · Antes das tabelas
numero: Capítulo 5
arquivo: capitulo-5.html
anterior: capitulo-4.html|A bibliotecária do banco
proximo: capitulo-6.html|Codd e os balõezinhos
---

Ninguém constrói uma casa começando pelo tijolo. Primeiro a gente conversa sobre o que quer, depois rabisca, depois faz a planta e só então chama o pedreiro. Com o banco de dados é igualzinho.

::: {.fala .dado}
Eu ia começar pelo tijolo. Tijolo é concreto, dá para pegar na mão!
:::

::: {.fala .integra}
Quem constrói sem planta, constrói duas vezes, Dado.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer as **3 etapas** de construção de um banco de dados (**conceitual**, **lógica** e **física**) e **2 palavras novas**: **esquema** e **instância**.
:::

## 5.1 Antes de tudo: a conversa

Antes de pegar o lápis, o Losângelo foi conversar com quem vai usar a biblioteca. Perguntou coisas como:

- O que a biblioteca precisa guardar? (leitores, livros, empréstimos)
- O que vocês querem saber depois? (quem está com qual livro, quem está atrasado)
- Quais são as regras da casa? (cada leitor pode levar até três livros; o prazo é de 15 dias)

Essa conversa tem nome técnico, **levantamento de requisitos**, mas a ideia é só esta: **entender o que as pessoas precisam antes de desenhar qualquer coisa**. Um arquiteto também pergunta quantas pessoas vão morar na casa antes de desenhar os quartos.

## 5.2 Etapa 1: o croqui (o conceitual)

**Croqui** é aquele rabisco rápido que o arquiteto faz no papel, às vezes até num guardanapo: "aqui fica a sala, ali dois quartos, a cozinha ligada à área de serviço". Não tem medida, não tem material. Só a **ideia** da casa.

No banco de dados, o croqui mostra **quais coisas existem** e **como elas se ligam**. Veja o croqui da Vira-Página, feito pelo Losângelo:

![O croqui da biblioteca: Leitor ligado a Livro pela ação "pega emprestado"](imagens/croqui-biblioteca.png){width=90%}

Lê-se assim: **um leitor pega emprestado um livro**. Os retângulos são as "coisas" que a biblioteca quer guardar; o losango é a ligação entre elas.

::: {.fala .losangelo}
Repararam no losango? Sou eu! O casamenteiro que une o Leitor ao Livro.
:::

O croqui **não depende de computador nenhum**. Ele serviria para qualquer programa, e até para um fichário de papel. É o mundo do Losângelo, e é o assunto da **Parte 2** da apostila inteira. O nome técnico dessa etapa é **modelo conceitual** ("conceitual" porque trata das ideias, dos conceitos).

## 5.3 Etapa 2: a planta (o lógico)

A **planta** é o desenho com medidas: a parede tem 3 metros, a porta fica aqui, a janela ali. Já é preciso decidir **como** a casa vai ser construída (de alvenaria? de madeira?), mas ainda não se assentou nenhum tijolo.

No banco de dados, a planta transforma o croqui em **tabelas**, com as colunas que cada uma vai ter. Você já viu isso no capítulo 3:

**Tabela de leitores**

| **Carteirinha** | **Nome** | **Telefone** | **Bairro** |
| --- | --- | --- | --- |

**Tabela de livros**

| **Código** | **Título** | **Autor** |
| --- | --- | --- |

**Tabela de empréstimos**

| **Carteirinha** | **Código do livro** | **Data** |
| --- | --- | --- |

Repare: as tabelas estão **vazias**. A planta mostra o formato, não os dados. O nome técnico dessa etapa é **modelo lógico**, e ela é o assunto da **Parte 3**.

## 5.4 Etapa 3: a obra (o físico)

Agora sim: tijolo, cimento, pedreiro. A **obra** é a casa sendo construída de verdade, num terreno de verdade, com um material específico.

No banco de dados, a obra é **criar as tabelas dentro de um SGBD de verdade** (o PostgreSQL, o SQLite...), escolhendo detalhes que fazem o banco funcionar rápido e bem no computador. É a hora em que a Dona Íntegra entra em cena com a língua SQL. O nome técnico é **modelo físico** (ou projeto físico), e ele é o assunto da **Parte 4**.

::: {.caixa .guarde}
**💡 Guarde isto**

| **Na construção** | **No banco de dados** | **Quem manda** | **Parte da apostila** |
| --- | --- | --- | --- |
| Croqui | Conceitual: quais coisas existem e como se ligam | Losângelo | Parte 2 |
| Planta | Lógico: as tabelas e suas colunas | Losângelo e Dona Íntegra | Parte 3 |
| Obra | Físico: as tabelas criadas no SGBD | Dona Íntegra | Parte 4 |

Do mais solto (croqui) ao mais concreto (obra). Cada etapa parte da anterior.
:::

::: {.fala .dado}
Ah, então eu estava querendo pular direto para a Parte 4! Desculpa, Losângelo.
:::

## 5.5 O formulário e as fichas preenchidas

Agora, duas palavras novas que confundem muita gente, mas que você já entende sem saber.

Pense num **formulário de inscrição em branco**: ele tem os campos Nome, Telefone, Bairro, com os espacinhos vazios. Agora pense numa **pilha de formulários preenchidos**: o da Maria, o do João, o da Ana.

O formulário em branco quase nunca muda. A pilha de preenchidos muda todo dia, porque chega gente nova, alguém troca de telefone, alguém se muda.

::: {.caixa .palavra}
**📖 Palavra nova: esquema**

**Esquema** é o **formulário em branco** do banco de dados: a descrição de quais tabelas existem, que colunas cada uma tem e quais são as regras.

As tabelas vazias da seção 5.3 são um esquema. O esquema muda **pouco**.
:::

::: {.caixa .palavra}
**📖 Palavra nova: instância**

**Instância** é a **pilha de fichas preenchidas** num certo momento: os dados que estão guardados no banco **agora**.

É como uma **foto do dia**: a foto de hoje é diferente da de ontem, porque hoje a Ana devolveu um livro e o Pedro pegou outro. A instância muda **o tempo todo**.
:::

| **Esquema (formulário em branco)** | **Instância (fichas de hoje)** |
| --- | --- |
| Nome, Telefone, Bairro | Maria, 9999-0000, Centro; João, 8888-5678, Vila Nova |
| Muda pouco | Muda o tempo todo |
| Desenhado no projeto | Preenchido pelo uso |

::: {.fala .integra}
O esquema é meu livro de regras. A instância é a biblioteca funcionando. Não confundam.
:::

## 5.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "Pular o croqui economiza tempo"**

Parece que sim, mas é o contrário. Quem vai direto para as tabelas costuma descobrir no meio do caminho que esqueceu alguma coisa (os livros têm autor? um livro pode ter vários exemplares?) e precisa desmanchar o que já fez. O croqui é barato: é só papel e lápis. A reforma é cara.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: "O croqui já tem tabela"**

Não tem. O croqui mostra **coisas e ligações** (Leitor, Livro, "pega emprestado"). As tabelas só aparecem na planta, a etapa lógica. Se você desenhou colunas no croqui, pulou uma etapa.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: "Esquema e dados são a mesma coisa"**

O esquema é a **forma**; a instância são os **dados** dentro dela. Uma tabela de leitores sem nenhum leitor cadastrado já tem esquema (as colunas existem), mas a instância está vazia.
:::

## 5.7 Exercícios

### Exercício 1 (croqui, planta ou obra?)

Em qual etapa acontece cada coisa?

- a) Decidir que a biblioteca guarda leitores, livros e empréstimos, e que leitor pega livro emprestado.
- b) Criar a tabela de leitores dentro do SQLite.
- c) Decidir que a tabela de empréstimos terá as colunas Carteirinha, Código do livro e Data.

### Exercício 2 (colocar em ordem)

Coloque na ordem certa: projeto físico, conversa com quem vai usar, modelo conceitual, modelo lógico.

### Exercício 3 (esquema ou instância?)

- a) A tabela de livros tem as colunas Código, Título e Autor.
- b) Hoje há 312 livros cadastrados.
- c) O livro de código 15 é "Iracema", de José de Alencar.
- d) Todo empréstimo precisa ter uma data.

### Exercício 4 (perguntas da conversa)

Uma horta comunitária quer um banco de dados para controlar quem planta o quê em cada canteiro. Escreva **três perguntas** que você faria na conversa inicial, antes de desenhar qualquer coisa.

### Exercício 5 (seu primeiro croqui)

Faça um croqui (com retângulos e um losango, como o do Losângelo) para esta frase: **"Um voluntário cuida de um canteiro."** Não precisa de régua: um rabisco serve.

## 5.8 Gabarito comentado

::: gabarito
**Exercício 1:** a) Croqui (conceitual): são as coisas e a ligação entre elas. b) Obra (físico): é a criação dentro de um SGBD de verdade. c) Planta (lógico): são as tabelas com suas colunas.

**Exercício 2:** conversa com quem vai usar → modelo conceitual → modelo lógico → projeto físico.

**Exercício 3:** a) Esquema: descreve a forma da tabela. b) Instância: é uma contagem dos dados de hoje, e amanhã pode ser outra. c) Instância: é um dado preenchido. d) Esquema: é uma regra que faz parte do formulário.

**Exercício 4:** exemplos de boas perguntas: "Quantos canteiros existem?"; "Um voluntário pode cuidar de mais de um canteiro?"; "O que vocês querem saber depois, por exemplo, o que foi plantado em cada mês?"; "Precisam guardar a data da colheita?". Boas perguntas são as que descobrem **o que guardar** e **quais são as regras**.

**Exercício 5:** um retângulo escrito **Voluntário**, um losango escrito **cuida de** e um retângulo escrito **Canteiro**, ligados por linhas, igual ao croqui da biblioteca. Se ficou torto, não tem problema: croqui é para ser rabiscado.
:::

## O que você aprendeu

- Construir um banco de dados é como construir uma casa: primeiro a **conversa**, depois o **croqui**, a **planta** e a **obra**.
- **Croqui = modelo conceitual**: quais coisas existem e como se ligam. Não depende de computador. (Parte 2)
- **Planta = modelo lógico**: as tabelas e suas colunas. (Parte 3)
- **Obra = projeto físico**: as tabelas criadas dentro de um SGBD de verdade. (Parte 4)
- **Esquema** é o formulário em branco: muda pouco.
- **Instância** são as fichas preenchidas de hoje: muda o tempo todo.

## No próximo capítulo

Falamos tanto de tabelas... mas quem teve a ideia de guardar os dados em tabelas? No **Capítulo 6: Codd e os balõezinhos**, você vai conhecer o matemático que, em 1970, olhou para os conjuntos da matemática da escola (aqueles balõezinhos com elementos dentro) e mudou a história dos bancos de dados.

::: {.fala .losangelo}
Balõezinhos! Já estou apaixonado por esse capítulo.
:::

## Para saber mais

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 1 descreve as três etapas do projeto: a modelagem conceitual, o projeto lógico e o projeto físico.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. Explica as fases do projeto de banco de dados e a diferença entre o esquema e o estado (instância) do banco.
- **UNIVERSIDADE DE SÃO PAULO (IME).** *Modelo Entidade-Relacionamento*, slides da disciplina CBD5951. Lista as etapas do projeto: levantamento e análise de requisitos, projeto conceitual, projeto lógico e projeto físico. [Abrir os slides](https://www.ime.usp.br/~kellyrb/CBD5951/modelo_entidade_relacionamento.pdf).
- **UNIVERSIDADE FEDERAL DE SANTA CATARINA (UFSC).** Aula do professor Alexandre Gonçalves Silva. Mostra que o modelo conceitual não depende do SGBD, enquanto o modelo físico depende. [Abrir a aula](https://www.inf.ufsc.br/~alexandre.goncalves.silva/courses/15s1/ine5223/slides/aula0602.pdf).
- **INSTITUTO FEDERAL DO RIO GRANDE DO NORTE (IFRN).** *Modelos de bancos de dados*, slides do professor Eliézio Soares. Define esquema como a descrição formal da estrutura de um banco de dados. [Abrir os slides](https://docente.ifrn.edu.br/elieziosoares/disciplinas/programacao-com-acesso-a-banco-de-dados/2-modelos-de-bancos-de-dados).
