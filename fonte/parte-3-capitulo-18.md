---
titulo: Casos especiais nas tabelas
parte: Parte 3 · Do desenho às tabelas
numero: Capítulo 18
arquivo: capitulo-18.html
anterior: capitulo-17.html|A receita de tradução
proximo: capitulo-19.html|A tabela está arrumada?
---

Na Parte 2, os capítulos 12 e 13 trouxeram os casos especiais do croqui: a informação que mora na ligação, a entidade associativa, a entidade que se liga com ela mesma e a especialização. Cada um tem a sua tradução, e todas usam só as peças que você já conhece: tabela, coluna, chave primária e chave estrangeira.

::: {.fala .losangelo}
Os casos especiais! Os meus casamentos mais complicados! Será que vão caber em tabelas?
:::

::: {.fala .integra}
Tudo cabe em tabela, Losângelo. Até você.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Este capítulo também **não tem palavra nova**. Ele aplica a receita do capítulo 17 a quatro situações especiais. Se alguma palavra parecer estranha, volte aos capítulos 12, 13, 15 e 16.
:::

## 18.1 O atributo que mora na ligação

No capítulo 12, a **nota final** do aluno em cada disciplina morava no losango **cursa**, porque não é só do aluno nem só da disciplina. Na planta, a pergunta é: **onde mora o losango?** O atributo vai morar junto com ele.

**Se a ligação é N:N**, ela virou uma tabela (capítulo 17). O atributo vira **mais uma coluna** dessa tabela:

**matriculas**

| **matricula** | **codigo_disciplina** | **nota_final** |
| --- | --- | --- |
| 101 | MAT | 8 |
| 101 | HIS | 9 |
| 102 | MAT | 6 |

**Se a ligação é 1:N**, ela virou uma setinha do lado do "muitos". O atributo vai **para o mesmo lado**, ao lado da setinha. Exemplo: se cada livro tivesse uma editora e a biblioteca quisesse guardar o "ano do contrato com a editora", essa coluna moraria em **livros**, junto com **cnpj_editora**.

::: {.caixa .guarde}
**💡 Guarde isto**

O atributo da ligação **segue o losango**: se o losango virou tabela, ele vira coluna da tabela; se o losango virou setinha, ele vira coluna ao lado da setinha.
:::

## 18.2 A entidade associativa: o Empréstimo

No capítulo 12, o **Empréstimo** virou entidade associativa por dois motivos: o mesmo par (Ana, Dom Casmurro) pode se repetir em datas diferentes, e o empréstimo precisa se ligar ao **Voluntário** que o registrou.

Na planta, a entidade associativa vira **uma tabela**, como qualquer entidade. E aqui o primeiro motivo faz diferença: **a chave primária não pode ser o par** (carteirinha, codigo_livro), porque o par se repete. Por isso, no capítulo 16, a Vira-Página decidiu dar a cada empréstimo um **número** próprio, uma chave artificial.

**emprestimos**

| **numero** | **codigo_livro** | **carteirinha** | **codigo_voluntario** | **data_saida** | **data_prevista** | **data_devolucao** |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1024 | 1 | 5 | 2026-03-03 | 2026-03-17 | 2026-03-15 |
| 2 | 2001 | 1 | 5 | 2026-04-15 | 2026-04-29 | (nulo) |
| 5 | 1024 | 1 | 5 | 2026-10-01 | 2026-10-15 | (nulo) |

Leia a tabela com calma:

- **numero**: a chave primária. Cada empréstimo tem o seu.
- **codigo_livro** e **carteirinha**: as duas setinhas da ligação original, uma para livros e outra para leitores. Nenhuma pode ser nula: todo empréstimo tem livro e leitor.
- **codigo_voluntario**: a setinha da ligação **registra** (1:N, com o "muitos" do lado do empréstimo).
- As três **datas**: os atributos do empréstimo. A **data_devolucao** pode ser nula (capítulo 15).

Repare nas linhas 1 e 5: o mesmo par (livro 1024, leitora 1), em datas diferentes. Com o **numero** como chave, não há problema nenhum.

::: {.fala .dado}
A Ana gosta MESMO do Dom Casmurro.
:::

::: {.fala .integra}
E agora o banco consegue provar.
:::

## 18.3 O autorrelacionamento: Leitor indica Leitor

No capítulo 13, um leitor podia indicar outros leitores, e cada leitor era indicado por **no máximo um**. É uma ligação **1:N** em que os dois lados são a **mesma tabela**.

A receita do 1:N não muda: a setinha mora do lado do "muitos" (os indicados). Só que o lado do "muitos" é a própria tabela leitores. Então a setinha aponta... **para a mesma tabela**.

**leitores** (com a coluna nova)

| **carteirinha** | **nome** | **indicado_por** |
| --- | --- | --- |
| 1 | Ana Souza | (nulo) |
| 2 | Pedro Alves | 1 |
| 3 | Carla Dias | 1 |

Leitura: o Pedro foi indicado pela leitora de carteirinha 1, a Ana. A Carla também. A Ana chegou sozinha: a célula dela fica nula.

O nome da coluna é muito importante aqui. "carteirinha_leitor" não diria nada, porque **toda** a tabela é de leitores. O nome tem que contar o **papel** (capítulo 13): **indicado_por**.

**E se o autorrelacionamento for N:N?** Como as disciplinas que são pré-requisito de outras (capítulo 13): vira uma tabela de ligação, com **duas setinhas para a mesma tabela**, cada uma com o nome do seu papel.

**pre_requisitos**

| **codigo_disciplina** | **codigo_pre_requisito** |
| --- | --- |
| CALC2 | CALC1 |
| FIS2 | CALC1 |
| FIS2 | FIS1 |

::: {.fala .losangelo}
Uma setinha que sai da tabela e volta para ela mesma! É um bumerangue de amor!
:::

## 18.4 A especialização: Item do acervo, Livro e Revista

No capítulo 13, **Item do acervo** (código, título) se especializava em **Livro** (autor) e **Revista** (edição). Aqui não existe receita única: existem **três jeitos** de traduzir, e cada um tem vantagens.

### Jeito 1: uma tabela só, com uma coluna "tipo"

**itens**

| **codigo** | **titulo** | **tipo** | **autor** | **edicao** |
| --- | --- | --- | --- | --- |
| 1024 | Dom Casmurro | livro | Machado de Assis | (nulo) |
| 5001 | Revista Ciência Hoje | revista | (nulo) | 412 |

**Vantagem:** simples, uma tabela só, um losango de empréstimo só. **Desvantagem:** colunas que ficam sempre nulas (o autor da revista, a edição do livro). Bom quando os tipos têm **poucos** atributos próprios.

### Jeito 2: uma tabela para o geral e uma para cada tipo

**itens** (codigo, titulo) · **livros** (codigo, autor) · **revistas** (codigo, edicao)

Nas tabelas livros e revistas, o **codigo** é, ao mesmo tempo, a chave primária e uma chave estrangeira para itens: a setinha diz "eu sou o item tal". **Vantagem:** é a tradução mais fiel ao croqui, e não sobra célula vazia. **Desvantagem:** para ver tudo de um livro, é preciso juntar duas tabelas (na Parte 4, você vai aprender a fazer isso).

### Jeito 3: só as tabelas dos tipos

**livros** (codigo, titulo, autor) · **revistas** (codigo, titulo, edicao)

**Vantagem:** cada tabela tem tudo do seu tipo. **Desvantagem:** o código e o título se repetem nas duas tabelas, e o empréstimo precisaria de duas setinhas (uma para livros, outra para revistas). Só funciona bem se a especialização for **total** (todo item é livro ou revista).

::: {.caixa .guarde}
**💡 Guarde isto: como escolher**

- Poucos atributos próprios? **Jeito 1** (uma tabela com "tipo").
- Muitos atributos ou ligações próprias? **Jeito 2** (geral + tipos).
- Tipos que nunca se misturam e quase nada em comum? **Jeito 3** (só os tipos).

Os três estão certos. O que importa é escolher pensando no uso e **anotar a escolha** no dicionário de dados.
:::

No croqui final da Vira-Página (capítulo 14), a especialização não entrou: a biblioteca ainda não recebe revistas. Mas, no dia em que receber, você já sabe três jeitos de fazer.

## 18.5 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: o par como chave quando o par repete**

Usar (carteirinha, codigo_livro) como chave primária de emprestimos. No segundo empréstimo do Dom Casmurro para a Ana, a Dona Íntegra recusa: "par repetido". Se o par pode repetir, use uma chave artificial.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: autorrelacionamento com nome genérico**

Uma coluna **carteirinha2** em leitores. Ninguém sabe o que ela quer dizer. Use o papel: **indicado_por**.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: o atributo da ligação numa das entidades**

Colocar **nota_final** na tabela alunos. O aluno tem uma nota em cada disciplina: uma célula não guarda todas. O atributo segue o losango.
:::

## 18.6 Exercícios

### Exercício 1 (resolvido: só acompanhe)

Croqui: **Cliente** (código, nome) **(0,n)** ◇ compra ◇ **(1,n) Produto** (código, descrição), com o atributo **quantidade** no losango.

N:N → tabela **compras** (codigo_cliente FK, codigo_produto FK, **quantidade**; PK o par).

### Exercício 2 (meio resolvido: complete)

Croqui: **Funcionário** (matrícula, nome) com o autorrelacionamento **supervisiona**, papéis **supervisor (0,1)** e **supervisionado (0,n)**.

Tabela **funcionarios** (matricula PK, nome, ________ FK para ________). Essa coluna pode ser nula? ________, porque ________.

### Exercício 3 (sozinho: associativa)

Croqui: **Compra** é entidade associativa entre Cliente e Produto (o mesmo cliente compra o mesmo produto várias vezes), com os atributos **data** e **quantidade**, e ligada a **Vendedor** (código, nome) por **atende** (cada compra tem um vendedor).

Faça a planta: tabelas, chaves primárias, chaves estrangeiras e o que pode ser nulo.

### Exercício 4 (especialização)

Croqui: **Animal** (código, nome) especializado em **Cão** (porte) e **Gato** (sai de casa). Especialização total e exclusiva.

Escreva as tabelas pelos jeitos 1 e 2. Qual você escolheria para uma clínica pequena? Por quê?

## 18.7 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. A quantidade seguiu o losango, que virou a tabela compras.

**Exercício 2:** funcionarios (matricula PK, nome, **supervisor** FK para **funcionarios**). Pode ser nula? **Sim**, porque o diretor não tem supervisor (o mínimo é 0). Nomes como **matricula_supervisor** também são ótimos: contam o papel.

**Exercício 3:** **clientes** (codigo PK, nome) · **produtos** (codigo PK, descricao) · **vendedores** (codigo PK, nome) · **compras** (**numero** PK, codigo_cliente FK, codigo_produto FK, codigo_vendedor FK, data, quantidade). Nenhuma coluna de compras pode ser nula. A chave é o **numero** porque o par cliente-produto se repete.

**Exercício 4:** Jeito 1: **animais** (codigo, nome, tipo, porte, sai_de_casa), com porte nulo para gatos e sai_de_casa nulo para cães. Jeito 2: **animais** (codigo, nome) · **caes** (codigo PK FK, porte) · **gatos** (codigo PK FK, sai_de_casa). Para uma clínica pequena, o **jeito 1** costuma bastar: só há um atributo próprio de cada lado, e uma tabela só é mais simples de usar. Se você escolheu o 2 e justificou com "quero evitar células vazias", também está certo.
:::

## O que você aprendeu

- O **atributo da ligação** segue o losango: vira coluna da tabela de ligação (N:N) ou fica ao lado da setinha (1:N).
- A **entidade associativa** vira tabela. Se o par pode repetir, ela ganha **chave artificial** (o **numero** do empréstimo).
- **Autorrelacionamento 1:N**: setinha que aponta para a própria tabela, com o nome do **papel** (indicado_por).
- **Autorrelacionamento N:N**: tabela de ligação com duas setinhas para a mesma tabela.
- **Especialização**: três jeitos (uma tabela com "tipo"; geral + tipos; só os tipos). Escolha pelo uso e anote no dicionário.

## No próximo capítulo

Você já sabe fazer tabelas a partir do croqui. Mas e quando alguém entrega uma tabela **pronta**, feita sem croqui, e pergunta se ela está boa? No **Capítulo 19: A tabela está arrumada?**, você vai aprender três testes simples, as **formas normais**, para descobrir se uma tabela vai causar os problemas do capítulo 3.

## Para saber mais

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Mostra a tradução da entidade associativa, do autorrelacionamento e as alternativas para a generalização/especialização.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 9 traz as opções de mapeamento da especialização para tabelas (várias tabelas com ou sem a superclasse, ou uma tabela só com um atributo de tipo).
