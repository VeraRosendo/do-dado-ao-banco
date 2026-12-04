---
titulo: A receita de tradução
parte: Parte 3 · Do desenho às tabelas
numero: Capítulo 17
arquivo: capitulo-17.html
anterior: capitulo-16.html|As chaves
proximo: capitulo-18.html|Casos especiais nas tabelas
---

Traduzir o croqui em tabelas não exige criatividade: exige **receita**. Como uma receita de bolo, ela tem passos fixos, sempre na mesma ordem, e quem segue os passos chega ao mesmo bolo. Esta receita é ensinada, com pequenas variações, em praticamente todos os livros de banco de dados. Aqui, ela vem em **seis passos**.

::: {.fala .dado}
Receita? Agora estamos falando a minha língua! Eu sou um dado de cozinha!
:::

::: {.fala .integra}
Você é um dado de jogo, Dado. Mas a receita serve para você também.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Este capítulo **não tem palavra nova**: ele usa as palavras dos capítulos 15 e 16 (tabela, coluna, nulo, chave primária, chave estrangeira). O que ele traz é o **modo de fazer**. No fim, há um quadro-resumo para colar na geladeira.
:::

## 17.1 Passo 1: cada entidade vira uma tabela

Cada retângulo do croqui vira **uma tabela**, com o nome no plural e sem acento (capítulo 15). A bolinha preta vira a **chave primária**.

| **No croqui** | **Na planta** |
| --- | --- |
| Leitor, chave carteirinha | tabela **leitores**, chave primária **carteirinha** |
| Livro, chave código | tabela **livros**, chave primária **codigo** |
| Editora, chave CNPJ | tabela **editoras**, chave primária **cnpj** |

## 17.2 Passo 2: cada atributo vira coluna (com quatro cuidados)

O atributo **comum** vira uma coluna que **não pode ser nula**. Os outros tipos do capítulo 11 pedem cuidados:

**Opcional (0,1):** vira uma coluna que **pode ser nula**. O apelido do leitor, por exemplo.

**Composto:** **o pai some, os filhos ficam**. O atributo "endereço" não vira coluna; viram colunas os pedaços: **rua**, **numero**, **bairro**. É por isso que a gente dividiu o endereço lá no capítulo 11: para cada pedaço ter a sua própria coluna.

**Derivado:** **não vira coluna**. A idade não é guardada: na Parte 4, você vai ver como o banco a calcula a partir da data de nascimento.

**Multivalorado (1,n) ou (0,n):** **vira uma tabela própria**. Uma célula não guarda lista (capítulo 16), então os telefones do leitor vão para a tabela **telefones**, com duas colunas: a **carteirinha** (chave estrangeira, apontando para o leitor) e o **telefone**. A chave primária é o par.

| **carteirinha** | **telefone** |
| --- | --- |
| 1 | (27) 99999-0001 |
| 1 | (27) 3333-0001 |
| 2 | (27) 98888-0002 |

Se o atributo era **(1,n)**, a regra "todo leitor tem pelo menos um telefone" não cabe na tabela: ela fica anotada no **dicionário de dados**, para o sistema da biblioteca cobrar no cadastro.

::: {.fala .integra}
O telefone saiu de casa e foi morar sozinho. Cresceu.
:::

## 17.3 Passo 3: ligação 1:N vira chave estrangeira do lado do "muitos"

Você já viu este passo no capítulo 16. Na ligação **Editora (1,1) publica (0,n) Livro**:

- O lado do "muitos" é **livros** (uma editora, muitos livros).
- Em livros, entra a coluna **cnpj_editora**, chave estrangeira para editoras.

E agora um detalhe novo: **a chave estrangeira pode ser nula?** Quem responde é o **mínimo** do lado do "um":

- **(1,1)** ao lado de Editora: todo livro **precisa** ter editora. A coluna **cnpj_editora** **não pode ser nula**.
- Se fosse **(0,1)**: o livro **poderia** não ter editora (um livro artesanal, feito pela comunidade). A coluna **poderia ser nula**.

::: {.caixa .guarde}
**💡 Guarde isto**

Na ligação 1:N, **o máximo** diz **onde** fica a setinha (do lado do "muitos"). **O mínimo** diz se a setinha **pode ficar vazia** (0 = pode, 1 = não pode).
:::

## 17.4 Passo 4: ligação N:N vira uma tabela nova

Na ligação **Livro (0,n) é escrito por (1,n) Autor**, os dois lados são "muitos". Onde fica a setinha?

- Se ficar em livros, um livro com três autores precisaria de três códigos na mesma célula. Não pode.
- Se ficar em autores, um autor com dez livros precisaria de dez códigos na mesma célula. Também não.

A saída é criar **uma tabela só para a ligação**, com **duas setinhas**: uma para cada lado.

![Três tabelas: livros (codigo PK...), autorias (codigo_livro PK FK, codigo_autor PK FK) e autores (codigo PK, nome, nacionalidade). Da tabela autorias saem duas setas, uma para livros e outra para autores](imagens/p3-tabela-de-ligacao.png){width=100%}

**autorias**

| **codigo_livro** | **codigo_autor** |
| --- | --- |
| 1024 | 77 |
| 2001 | 78 |
| 3001 | 90 |
| 3001 | 91 |

Cada linha é **um par** livro-autor: exatamente a "ocorrência de relacionamento" do capítulo 9! O livro 3001, Contos da Vila, tem dois autores: aparece em duas linhas. A chave primária é o **par** (codigo_livro, codigo_autor), porque o mesmo par não pode aparecer duas vezes.

Dê à tabela um nome que conte a ligação: **autorias** (o ato de ser autor), **matriculas**, **inscricoes**. Se não achar um bom nome, junte os dois: **livros_autores**.

::: {.fala .losangelo}
Uma tabela inteira só para mim! Eu disse que ia ser homenageado!
:::

::: {.fala .integra}
Só os losangos muitos-para-muitos ganham tabela própria. Os outros viram setinha. Não se acostume.
:::

## 17.5 Passo 5: ligação 1:1 vira chave estrangeira que não repete

Na ligação **Sala (0,1) é coordenada por (1,1) Voluntário** (capítulo 10), os dois máximos são 1. A setinha pode morar em qualquer um dos lados, mas há um lado melhor: **o lado em que a ligação é obrigatória**.

- Toda **sala** tem um voluntário (o (1,1) está ao lado de Voluntário).
- Nem todo **voluntário** coordena sala (o (0,1) está ao lado de Sala).

Colocando a setinha em **salas** (coluna **codigo_voluntario**), ela **nunca fica vazia**. Se a colocássemos em voluntarios, a maioria dos voluntários teria a célula vazia, porque não coordena sala nenhuma.

Falta um detalhe: num 1:1, um voluntário coordena **no máximo uma** sala. Então a coluna **codigo_voluntario** **não pode repetir** em salas. Ela é uma **chave candidata** (capítulo 16): não é a primária, mas também não aceita repetição. Na Parte 4, essa regra se escreve com a palavra **UNIQUE** ("único").

| **Pergunta** | **Resposta para Sala e Voluntário** |
| --- | --- |
| Onde mora a setinha? | Do lado obrigatório: **salas.codigo_voluntario** |
| Pode ser nula? | **Não** (toda sala tem voluntário) |
| Pode repetir? | **Não** (cada voluntário coordena no máximo uma sala) |

## 17.6 Passo 6: confira e monte o dicionário

O último passo é sempre o mesmo da Parte 2: **conferir**. Para cada tabela, pergunte:

- Tem **chave primária**?
- Alguma célula guardaria uma **lista**? (Então falta uma tabela.)
- Toda **setinha** aponta para uma chave primária que existe?
- Cada coluna tem **tipo de dado** e a resposta para **"pode ser nula?"**?

E então escreva o dicionário de dados da planta, com as colunas do capítulo 15.

## 17.7 O quadro-resumo da receita

| **No croqui** | **Na planta** |
| --- | --- |
| Entidade | Tabela |
| Chave (bolinha preta) | Chave primária |
| Atributo comum | Coluna, não pode ser nula |
| Atributo opcional (0,1) | Coluna, pode ser nula |
| Atributo composto | Uma coluna para cada pedaço (o pai some) |
| Atributo derivado | Nenhuma coluna (é calculado) |
| Atributo multivalorado | Tabela própria, com chave estrangeira para o dono |
| Ligação 1:N | Chave estrangeira do lado do "muitos"; nula só se o mínimo do outro lado for 0 |
| Ligação N:N | Tabela nova, com duas chaves estrangeiras; chave primária = o par |
| Ligação 1:1 | Chave estrangeira do lado obrigatório, que não pode repetir (UNIQUE) |

::: {.fala .dado}
Dez linhas. Cabe na porta da geladeira. Vou colar do lado da foto do meu 41.
:::

## 17.8 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: uma tabela para cada losango**

Criar a tabela "publicacoes" para a ligação 1:N entre editoras e livros. Funciona, mas é desperdício: no 1:N, uma setinha resolve. Tabela própria é só para o **N:N** (e para os casos especiais do próximo capítulo).
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: colunas telefone1, telefone2**

O multivalorado tentando se esconder de novo (já caiu no capítulo 11). Na planta, ele vira **tabela própria**.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: esquecer o pai do composto**

Criar as colunas rua, numero, bairro **e** uma coluna endereco com tudo junto. Agora a mesma informação está em dois lugares: **redundância** (capítulo 3). O pai some.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: tabela N:N sem chave primária**

Sem chave, o mesmo par (1024, 77) pode entrar duas vezes, e o Machado de Assis vira autor do Dom Casmurro "duas vezes". A chave primária do par impede.
:::

## 17.9 Exercícios

### Exercício 1 (resolvido: só acompanhe)

Croqui: **Aluno** (matrícula, nome, telefones (1,n)) **(0,n)** ◇ se matricula em ◇ **(1,n) Disciplina** (código, nome).

- Passo 1: tabelas **alunos** (PK matricula) e **disciplinas** (PK codigo).
- Passo 2: telefones é multivalorado → tabela **telefones_alunos** (matricula FK, telefone; PK o par).
- Passo 4: N:N → tabela **matriculas** (matricula FK, codigo_disciplina FK; PK o par).

Resultado: alunos (matricula, nome) · disciplinas (codigo, nome) · telefones_alunos (matricula, telefone) · matriculas (matricula, codigo_disciplina).

### Exercício 2 (meio resolvido: complete)

Croqui: **Professor** (código, nome) **(1,1)** ◇ é responsável por ◇ **(0,n) Turma** (código, idioma, horário).

- Tabelas: **professores** (PK ________) e **turmas** (PK codigo).
- Tipo da ligação: ________. A setinha mora em ________, coluna ________.
- Ela pode ser nula? ________, porque o mínimo ao lado de Professor é ________.

### Exercício 3 (sozinho)

Croqui da clínica: **Médico** (CRM, nome) **(0,n)** ◇ atende ◇ **(0,n) Paciente** (código, nome, endereço composto por rua, número e cidade; e-mail opcional; idade derivada).

Faça a planta completa: tabelas, colunas, chaves primárias e estrangeiras, e o que pode ser nulo.

### Exercício 4 (1:1)

Croqui: **Carro** (placa, modelo) **(0,1)** ◇ ocupa ◇ **(1,1) Vaga** (número, andar). Leia os pares com cuidado: o (1,1) está ao lado de **Vaga**, então todo **carro** ocupa exatamente uma vaga. O (0,1) está ao lado de **Carro**, então cada **vaga** tem nenhum ou um carro.

Onde mora a setinha? Pode ser nula? Pode repetir?

### Exercício 5 (caça ao erro)

O Dado traduziu Leitor assim: tabela **Leitor** (carteirinha, nome, endereco, rua, numero, bairro, idade, telefone1, telefone2). Encontre **quatro** problemas.

## 17.10 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que o croqui tinha **duas** entidades e virou **quatro** tabelas: uma para o multivalorado, uma para o N:N.

**Exercício 2:** professores (PK **codigo**). Tipo: **1:N**. A setinha mora em **turmas**, coluna **codigo_professor**. **Não** pode ser nula, porque o mínimo ao lado de Professor é **1** (toda turma tem professor).

**Exercício 3:** **medicos** (crm PK, nome) · **pacientes** (codigo PK, nome, rua, numero, cidade, email pode ser nulo; sem idade, que é derivada) · **atendimentos** (crm FK, codigo_paciente FK; PK o par), porque Médico e Paciente é **N:N**. Se você lembrou que o mesmo paciente volta ao mesmo médico várias vezes e por isso pensou numa data, ótimo: é o assunto do próximo capítulo.

**Exercício 4:** a setinha mora em **carros** (lado obrigatório: todo carro ocupa uma vaga), coluna **numero_vaga**. **Não** pode ser nula (todo carro tem vaga). **Não** pode repetir (cada vaga tem no máximo um carro): é uma chave candidata, UNIQUE.

**Exercício 5:** 1) Nome da tabela no singular e com maiúscula: o costume desta apostila é **leitores**. 2) **endereco** junto com rua, numero e bairro: o pai do composto devia sumir. 3) **idade** é derivada: não vira coluna. 4) **telefone1, telefone2**: multivalorado, vira a tabela **telefones**.
:::

## O que você aprendeu

- A tradução segue uma **receita** de seis passos.
- **Entidade** → tabela; **chave** → chave primária; **atributo** → coluna.
- **Opcional** → pode ser nulo. **Composto** → só os pedaços. **Derivado** → nada. **Multivalorado** → tabela própria.
- **1:N** → setinha do lado do "muitos"; o **mínimo** diz se ela pode ficar vazia.
- **N:N** → tabela nova com duas setinhas; a chave primária é o par.
- **1:1** → setinha do lado obrigatório, que **não repete** (UNIQUE).

## No próximo capítulo

Ficaram de fora os casos especiais da Parte 2: o atributo que mora no losango (a data do empréstimo), a entidade associativa, o autorrelacionamento (Leitor indica Leitor) e a especialização (Livro e Revista). No **Capítulo 18: Casos especiais nas tabelas**, cada um ganha a sua tradução.

## Para saber mais

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Traz as regras de transformação do modelo ER para o modelo relacional, com as alternativas para cada tipo de relacionamento.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 9 apresenta o mapeamento do modelo ER para o relacional em passos numerados, incluindo atributos multivalorados e relacionamentos 1:1, 1:N e N:N.
- **UNIVERSIDADE FEDERAL DE PERNAMBUCO (UFPE), Centro de Informática.** *Construção de diagramas ER*. Mostra a equivalência entre o relacionamento N:N e a entidade com dois relacionamentos 1:N, que é a base da tabela de ligação. [Abrir os slides](https://www.cin.ufpe.br/~if685/ConstrucaoDiagramaER.pdf).
