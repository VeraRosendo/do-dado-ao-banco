---
titulo: As chaves
parte: Parte 3 · Do desenho às tabelas
numero: Capítulo 16
arquivo: capitulo-16.html
anterior: capitulo-15.html|Vocabulário novo para coisas conhecidas
proximo: capitulo-17.html|A receita de tradução
---

No croqui, as ligações eram losangos. Na tabela, não existe losango: só linhas e colunas. Então como a tabela de livros vai "saber" de qual editora veio cada livro? A resposta é uma das ideias mais bonitas de toda a apostila, e cabe numa coluna só.

Mas, antes, a bolinha preta precisa ganhar o seu nome de gente grande.

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **5 palavras novas**: chave primária, chave candidata, chave artificial, chave estrangeira e integridade referencial. São as peças que fazem as tabelas conversarem entre si.
:::

## 16.1 A chave primária

No capítulo 11, a bolinha preta era a **chave**: o atributo que nunca repete, quase nunca muda e nunca fica vazio. Na tabela, ela continua com o mesmo trabalho e ganha um nome completo.

::: {.caixa .palavra}
**📖 Palavra nova: chave primária**

**Chave primária** é a coluna (ou o grupo de colunas) cujo valor **identifica uma linha só** da tabela. Em inglês, **primary key**, e por isso muita gente escreve só **PK**.

Regras que o banco vai cobrar: na chave primária, **nunca** há dois valores iguais, e **nunca** há valor nulo.

Na Vira-Página: **carteirinha** é a chave primária de **leitores**.
:::

### Por que "primária"? A chave candidata

Às vezes, mais de uma coluna passa no teste das três perguntas (capítulo 11). Na tabela **editoras**, o **CNPJ** nunca repete; o **nome** da editora, numa cidade pequena, talvez também não. As duas são **candidatas** a chave. Uma é escolhida como a principal: a **primária**.

::: {.caixa .palavra}
**📖 Palavra nova: chave candidata**

**Chave candidata** é qualquer coluna (ou grupo) que **poderia** ser a chave primária, porque não repete. Entre as candidatas, escolhe-se **uma** para ser a primária. As outras continuam valendo como regra de "não pode repetir".
:::

### A chave artificial: o número inventado

No capítulo 11, você viu que, quando nenhum atributo natural passa no teste, a gente **inventa um número**. Esse número tem nome.

::: {.caixa .palavra}
**📖 Palavra nova: chave artificial**

**Chave artificial** é uma chave **inventada** só para identificar as linhas, sem significado fora do banco: carteirinha, código, número do pedido.

O contrário é a **chave natural**, que já existe no mundo: CNPJ, placa de carro.
:::

A chave artificial tem uma vantagem enorme: ela **nunca muda**, porque não depende de nada do mundo lá fora. Por isso, a Vira-Página vai usar chaves artificiais em quase tudo, inclusive num lugar que ficou em aberto no capítulo 14: os **empréstimos**. Em vez de identificar cada empréstimo por "leitor + livro + data de saída", cada um ganha um **número** próprio (1, 2, 3...). É mais simples de escrever, de procurar e de citar no balcão: "o empréstimo número 5".

::: {.fala .integra}
Um número para cada empréstimo. Exatamente como eu fazia no caderno, com a caneta vermelha.
:::

## 16.2 A chave estrangeira: uma tabela apontando para outra

Agora o mistério do começo. A tabela **livros** precisa dizer de qual editora veio cada livro. A solução: colocar, na tabela de livros, **uma coluna com a chave primária da editora**.

**editoras**

| **cnpj** | **nome** | **cidade** |
| --- | --- | --- |
| 11.111.111/0001-11 | Editora Exemplo | São Paulo |
| 22.222.222/0001-22 | Editora Horizonte | Vitória |

**livros**

| **codigo** | **titulo** | **ano** | **cnpj_editora** |
| --- | --- | --- | --- |
| 1024 | Dom Casmurro | 2019 | 11.111.111/0001-11 |
| 2001 | O Cortiço | 2015 | 22.222.222/0001-22 |
| 3001 | Contos da Vila | 2022 | 22.222.222/0001-22 |

A coluna **cnpj_editora** é uma **setinha**: ela aponta para uma linha da tabela editoras. Para saber de onde veio o Dom Casmurro, você lê o CNPJ na linha dele e procura esse CNPJ na tabela editoras: Editora Exemplo, de São Paulo.

![Duas tabelas: editoras (cnpj PK, nome, cidade) e livros (codigo PK, titulo, ano, cnpj_editora FK). Uma seta sai da coluna cnpj_editora e aponta para a tabela editoras](imagens/p3-chave-estrangeira.png){width=80%}

::: {.caixa .palavra}
**📖 Palavra nova: chave estrangeira**

**Chave estrangeira** é uma coluna que guarda **a chave primária de outra tabela**, para apontar para uma linha dela. Em inglês, **foreign key**, ou **FK**.

"Estrangeira" porque é uma chave que **veio de fora**: é a chave de outra tabela, morando nesta.

Na Vira-Página: **cnpj_editora**, na tabela livros, é chave estrangeira que aponta para **editoras**.
:::

Repare no costume do nome: **cnpj_editora** diz **o quê** (o CNPJ) e **de quem** (da editora). Assim, quem lê a tabela sabe na hora para onde a setinha aponta.

::: {.fala .losangelo}
Espere... a setinha faz o meu trabalho? Ela casa o livro com a editora?
:::

::: {.fala .integra}
Faz. O seu losango virou uma coluna. Você não sumiu: você se mudou para dentro da tabela.
:::

::: {.fala .losangelo}
Morar dentro do livro... Sempre foi o meu sonho.
:::

### Por que a setinha fica do lado do livro?

Uma editora tem **muitos** livros; cada livro tem **uma** editora (é a ligação 1:N do capítulo 10). Se a setinha ficasse na tabela editoras, a Editora Horizonte precisaria de uma célula com **dois** códigos de livro (2001 e 3001), e amanhã de três, de dez... Uma célula não guarda uma lista. Na tabela livros, cada livro tem **uma** editora só: uma célula basta.

::: {.caixa .guarde}
**💡 Guarde isto**

A chave estrangeira fica **do lado do "muitos"**. Cada livro aponta para a sua editora; a editora não precisa apontar para os livros. A regra completa está no próximo capítulo.
:::

## 16.3 Integridade referencial: a setinha não pode apontar para o nada

Imagine que alguém cadastra um livro com o CNPJ **99.999.999/0001-99**, que não existe na tabela editoras. A setinha aponta para... ninguém. Quem procurar a editora desse livro não vai achar nada.

Ou o contrário: a Editora Horizonte sai do cadastro, mas O Cortiço e Contos da Vila continuam apontando para ela. Duas setinhas apontando para o vazio.

É aqui que a Dona Íntegra brilha. Lembra das tarefas dela, no capítulo 4? Uma era cuidar da **integridade**.

::: {.caixa .palavra}
**📖 Palavra nova: integridade referencial**

**Integridade referencial** é a regra que garante que **toda chave estrangeira aponta para uma linha que existe**. O banco recusa:

- cadastrar um livro com um CNPJ que não está em editoras;
- apagar uma editora que ainda tem livros apontando para ela.

"Referencial" porque é sobre as **referências**, as setinhas.
:::

::: {.fala .integra}
Setinha apontando para o nada? Não no meu turno.
:::

Na Parte 4, você vai ver a Dona Íntegra recusando de verdade, com uma mensagem de erro. E vai ficar feliz com isso.

## 16.4 Chave primária com duas colunas

No capítulo 11, você viu a **chave composta**: duas colunas juntas que nunca repetem. Ela também existe na tabela. Na Parte 3, ela vai aparecer muito em tabelas que **ligam** outras duas, como a dos telefones:

**telefones**

| **carteirinha** | **telefone** |
| --- | --- |
| 1 | (27) 99999-0001 |
| 1 | (27) 3333-0001 |
| 2 | (27) 98888-0002 |

A carteirinha 1 aparece duas vezes. O telefone também poderia repetir (dois irmãos com o mesmo fixo). Mas o par **(carteirinha, telefone)** nunca repete. A chave primária é o par. E repare: a carteirinha, aqui, é **ao mesmo tempo** parte da chave primária e chave estrangeira (aponta para leitores). Uma coluna pode ter os dois papéis.

## 16.5 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: guardar o nome da editora no lugar da chave**

Escrever "Editora Horizonte" na tabela livros, em vez do CNPJ. Se a editora mudar de nome, você vai ter que corrigir em todos os livros, e algum vai escapar. É a **inconsistência** do capítulo 3. A setinha guarda **a chave**, e o nome fica num lugar só: na tabela editoras.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: a setinha do lado errado**

Uma coluna **livros** na tabela editoras, com "2001, 3001". Uma célula com lista é sinal de setinha do lado errado. Lado do "muitos"!
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: chave primária que muda**

Usar o e-mail ou o telefone como chave primária. Quando o leitor trocar de e-mail, todas as setinhas que apontavam para ele ficam erradas. Prefira chaves artificiais, que nunca mudam.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: achar que estrangeira não pode repetir**

A chave **primária** nunca repete. A **estrangeira** pode repetir à vontade: vários livros apontam para a mesma editora. É exatamente essa repetição que mostra o "muitos".
:::

## 16.6 Exercícios

### Exercício 1 (resolvido: só acompanhe)

Entidades: **Turma** (código, idioma, horário) e **Professor** (código, nome). Cada turma tem um professor; cada professor tem várias turmas.

- Chaves primárias: **turmas.codigo** e **professores.codigo** (artificiais).
- O lado do "muitos" é **turmas** (um professor, muitas turmas). A setinha mora em turmas: coluna **codigo_professor**, chave estrangeira para professores.

**professores** (codigo PK, nome) · **turmas** (codigo PK, idioma, horario, codigo_professor FK)

### Exercício 2 (meio resolvido: complete)

Entidades: **Tutor** (código, nome, telefone) e **Animal** (código, nome, espécie). Cada animal tem um tutor; cada tutor pode ter vários animais.

**tutores** (________ PK, nome, telefone) · **animais** (codigo PK, nome, especie, ________ FK)

### Exercício 3 (sozinho)

Entidades: **Departamento** (sigla, nome) e **Funcionário** (matrícula, nome, e-mail). Cada funcionário trabalha em um departamento; cada departamento tem vários funcionários.

a) Quais são as chaves primárias? Alguma é natural?

b) Onde mora a chave estrangeira? Dê um nome a ela.

c) Desenhe as duas tabelas com três linhas de exemplo cada.

d) O e-mail é chave candidata? Por que não é a primária?

### Exercício 4 (integridade referencial)

Com as tabelas editoras e livros da seção 16.2, diga se a Dona Íntegra aceita ou recusa, e por quê:

a) Cadastrar o livro 4001, com cnpj_editora = 33.333.333/0001-33 (que não existe em editoras).

b) Apagar a Editora Exemplo.

c) Cadastrar uma editora nova, sem nenhum livro.

d) Cadastrar dois livros com o mesmo cnpj_editora.

## 16.7 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. O nome **codigo_professor** diz o quê (código) e de quem (do professor).

**Exercício 2:** tutores (**codigo** PK, nome, telefone) · animais (codigo PK, nome, especie, **codigo_tutor** FK).

**Exercício 3:** a) departamentos: **sigla** (natural, já existe na empresa: "RH", "TI"); funcionarios: **matricula** (artificial). b) Em **funcionarios** (lado do "muitos"): **sigla_departamento**, apontando para departamentos. c) Por exemplo: departamentos ("RH", Recursos Humanos), ("TI", Tecnologia), ("FIN", Financeiro); funcionarios (101, Carla Dias, carla@empresa.exemplo, "TI"), (102, Bruno Lima, bruno@empresa.exemplo, "RH"), (103, Rosa Lima, rosa@empresa.exemplo, "TI"). d) Sim, é **candidata** (cada funcionário tem o seu). Não é a primária porque **muda** (troca de e-mail, troca de domínio da empresa). A matrícula nunca muda.

**Exercício 4:** a) **Recusa**: a setinha apontaria para uma editora que não existe. b) **Recusa**: o Dom Casmurro aponta para ela; apagar deixaria a setinha apontando para o nada. c) **Aceita**: nenhuma regra exige que a editora tenha livro (é o (0,n) do croqui). d) **Aceita**: chave estrangeira pode repetir; é o "muitos".
:::

## O que você aprendeu

- **Chave primária (PK):** identifica cada linha; nunca repete, nunca é nula.
- **Chave candidata:** qualquer coluna que poderia ser a primária. Escolhe-se uma.
- **Chave artificial:** número inventado (carteirinha, código). Nunca muda. A Vira-Página dá um **número** a cada empréstimo.
- **Chave estrangeira (FK):** a chave de outra tabela, guardada aqui, como uma setinha. É assim que as tabelas se ligam: o losango se muda para dentro da tabela.
- A estrangeira fica **do lado do "muitos"** e **pode repetir**.
- **Integridade referencial:** nenhuma setinha aponta para o nada. A Dona Íntegra recusa o que quebraria essa regra.

## No próximo capítulo

Você já sabe transformar uma ligação 1:N numa setinha. E as outras? No **Capítulo 17: A receita de tradução**, você vai receber a receita completa, passo a passo, para transformar qualquer croqui em tabelas: entidades, atributos de todos os tipos e as ligações 1:1, 1:N e N:N.

## Para saber mais

- **CODD, Edgar F.** A relational model of data for large shared data banks. *Communications of the ACM*, v. 13, n. 6, p. 377-387, jun. 1970. O artigo já define a chave primária (*primary key*) e a chave estrangeira (*foreign key*): um domínio que não é a chave primária da sua relação, mas cujos valores são os da chave primária de outra relação.
- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Explica chave primária, chave alternativa e chave estrangeira, e as restrições de integridade.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 5 define chave candidata, chave primária, chave estrangeira e a restrição de integridade referencial.
- **SQLITE.** *SQLite Foreign Key Support*. Mostra como o SQLite cobra a integridade referencial, com exemplos de inclusões recusadas. [Ler a documentação](https://www.sqlite.org/foreignkeys.html) (em inglês).
