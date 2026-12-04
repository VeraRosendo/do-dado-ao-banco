---
titulo: A tabela está arrumada?
parte: Parte 3 · Do desenho às tabelas
numero: Capítulo 19
arquivo: capitulo-19.html
anterior: capitulo-18.html|Casos especiais nas tabelas
proximo: capitulo-20.html|A biblioteca traduzida
---

Até aqui, as tabelas nasceram de um croqui bem feito. Mas, na vida real, muita tabela nasce sem croqui nenhum: alguém abre uma planilha e vai criando colunas conforme a necessidade. Foi assim que a Vira-Página chegou ao caos do capítulo 3.

Este capítulo ensina a fazer **a vistoria**: três testes, sempre na mesma ordem, que dizem se uma tabela está arrumada ou se vai dar problema. Os testes têm um nome que assusta, **formas normais**, mas cada um é uma pergunta só.

::: {.fala .integra}
Vistoria. A palavra mais bonita da língua portuguesa.
:::

::: {.fala .dado}
Ela fala isso de toda palavra que tem a ver com regra.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **4 palavras novas**: anomalia, dependência, normalização e forma normal (com as três primeiras: 1FN, 2FN e 3FN).
:::

## 19.1 A tabelona

Esta é uma tabela que um voluntário bem-intencionado fez numa planilha, antes de a Vira-Página conhecer bancos de dados:

| **numero** | **carteirinha** | **nome_leitor** | **telefones** | **codigo_livro** | **titulo** | **editora** | **cidade_editora** | **data_saida** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | Ana Souza | 99999-0001, 3333-0001 | 1024 | Dom Casmurro | Editora Exemplo | São Paulo | 2026-03-03 |
| 2 | 1 | Ana Souza | 99999-0001, 3333-0001 | 2001 | O Cortiço | Editora Horizonte | Vitória | 2026-04-15 |
| 3 | 2 | Pedro Alves | 98888-0002 | 1024 | Dom Casmurro | Editora Exemplo | São Paulo | 2026-05-20 |

Parece prática: tudo numa tabela só. Mas olhe de perto e você vai reconhecer os problemas do capítulo 3.

## 19.2 Os três sustos: as anomalias

::: {.caixa .palavra}
**📖 Palavra nova: anomalia**

**Anomalia** é um **susto** que a tabela mal arrumada dá quando alguém tenta **incluir**, **alterar** ou **apagar** dados. "Anomalia" quer dizer "coisa fora do normal".
:::

**Susto ao incluir.** A biblioteca recebeu um livro novo, que ninguém pegou ainda. Onde cadastrar? A tabelona só tem linhas de **empréstimo**: não dá para guardar um livro sem inventar um empréstimo falso.

**Susto ao alterar.** A Editora Exemplo se mudou para Campinas. É preciso trocar "São Paulo" em **todas** as linhas em que ela aparece. Se uma escapar, o banco passa a dizer duas cidades para a mesma editora: a **inconsistência** do capítulo 3.

**Susto ao apagar.** O Pedro devolveu o livro e a biblioteca decidiu apagar o empréstimo 3. Se essa fosse a única linha do Pedro, o banco esqueceria que ele existe, com nome e telefone. Apagar um empréstimo apagaria um leitor.

::: {.fala .integra}
Três sustos. E todos com a mesma causa: informações de coisas diferentes morando na mesma linha.
:::

## 19.3 Quem manda em quem: a dependência

Para fazer a vistoria, você precisa de uma ideia só. Olhe a tabelona e pergunte: **se eu souber a carteirinha, eu sei o nome do leitor?** Sim: a carteirinha 1 é sempre a Ana. A carteirinha **manda** no nome.

**Se eu souber o código do livro, eu sei o título?** Sim: 1024 é sempre Dom Casmurro. O código **manda** no título.

**Se eu souber a editora, eu sei a cidade dela?** Sim: a Editora Exemplo é sempre de São Paulo. A editora **manda** na cidade.

::: {.caixa .palavra}
**📖 Palavra nova: dependência**

Uma coluna **depende** de outra quando, sabendo o valor da segunda, você **sempre** sabe o valor da primeira. Em português simples: **quem manda em quem**.

"O nome depende da carteirinha": a carteirinha manda no nome. Os livros chamam isso de **dependência funcional**.
:::

A tabela arrumada segue um princípio simples: **em cada tabela, quem manda é a chave**. Todas as outras colunas devem depender da chave, e só dela.

## 19.4 Os três testes

::: {.caixa .palavra}
**📖 Palavra nova: normalização**

**Normalização** é o processo de **arrumar** uma tabela, passando por testes e dividindo-a em tabelas menores quando ela não passa. Cada teste se chama **forma normal**.

Quem inventou a ideia foi o mesmo **Edgar Codd** do capítulo 6: a primeira forma normal aparece no artigo de 1970, e a segunda e a terceira, num trabalho de 1971.
:::

### Teste 1 (primeira forma normal, 1FN): cada célula, um valor só

**Pergunta:** existe alguma célula com **lista** de valores?

Na tabelona, sim: a coluna **telefones** tem "99999-0001, 3333-0001". Reprovada no teste 1.

**Conserto:** a lista sai e vira tabela própria, uma linha por valor. É o multivalorado do capítulo 17: tabela **telefones** (carteirinha, telefone).

### Teste 2 (segunda forma normal, 2FN): depender da chave inteira

Este teste só importa para tabelas cuja chave primária tem **duas ou mais colunas**.

**Pergunta:** alguma coluna depende de **só um pedaço** da chave?

Veja esta tabela de notas, com chave (matricula, codigo_disciplina):

| **matricula** | **codigo_disciplina** | **nome_aluno** | **nota_final** |
| --- | --- | --- | --- |
| 101 | MAT | Carla Dias | 8 |
| 101 | HIS | Carla Dias | 9 |

A **nota_final** depende do par inteiro (a Carla tem uma nota em cada disciplina): tudo bem. Mas o **nome_aluno** depende **só da matrícula**: Carla é Carla em qualquer disciplina. Reprovada no teste 2. E repare: o nome dela já está repetido.

**Conserto:** o que depende só de um pedaço vai para a tabela **daquele pedaço**. O nome vai para **alunos** (matricula, nome).

### Teste 3 (terceira forma normal, 3FN): nada de chefe intermediário

**Pergunta:** alguma coluna depende de **outra coluna que não é a chave**?

Na tabelona, a **cidade_editora** depende da **editora**, e não do número do empréstimo. A editora é uma "chefe intermediária" da cidade. Reprovada no teste 3.

**Conserto:** a coluna "chefe" e as que dependem dela vão para uma tabela própria: **editoras** (cnpj, nome, cidade). Na tabela original fica só a setinha.

::: {.caixa .guarde}
**💡 Guarde isto: a frase dos três testes**

Em 1983, o pesquisador William Kent resumiu as formas normais numa frase que todo estudante de banco de dados acaba decorando. Cada coluna que não é chave deve dizer algo sobre:

- **a chave** (1FN, com um valor só em cada célula),
- **a chave inteira** (2FN),
- **e nada além da chave** (3FN).
:::

::: {.fala .losangelo}
"A chave, a chave inteira e nada além da chave." Parece um juramento de casamento!
:::

::: {.fala .integra}
É um juramento de tabela. Bem mais sério.
:::

## 19.5 A tabelona depois da vistoria

Aplicando os três consertos (e separando também leitores e livros, que tinham o mesmo problema da editora), a tabelona vira:

- **leitores** (carteirinha, nome)
- **telefones** (carteirinha, telefone)
- **editoras** (cnpj, nome, cidade)
- **livros** (codigo, titulo, cnpj_editora)
- **emprestimos** (numero, codigo_livro, carteirinha, data_saida)

Confira os três sustos:

- **Incluir** um livro sem empréstimo? Agora sim: ele entra em livros.
- **Alterar** a cidade da editora? Uma linha só, na tabela editoras.
- **Apagar** um empréstimo? O leitor continua em leitores.

E repare numa coisa muito bonita: são **as mesmas tabelas** que a receita do capítulo 17 produziu a partir do croqui. Não é coincidência.

::: {.caixa .guarde}
**💡 Guarde isto**

Um croqui bem feito costuma gerar tabelas **já normalizadas**. A vistoria serve para duas coisas: **conferir** o seu trabalho e **arrumar** tabelas que nasceram sem croqui.
:::

Existem formas normais além da terceira (a de Boyce-Codd, a quarta, a quinta), para casos mais raros. Para quase todos os bancos do dia a dia, passar nos três testes deste capítulo já é estar arrumado.

## 19.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "Mas o nome repetido é mais prático"**

Na hora de ler, parece prático ver o nome do leitor ao lado de cada empréstimo. Mas o banco sabe **juntar** as tabelas na hora de mostrar (na Parte 4, você vai aprender). Guardar separado não é mostrar separado.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: confundir repetição de setinha com repetição de informação**

A carteirinha 1 aparece em vários empréstimos. Isso **não** é problema: é a setinha, e ela é curtinha. Problema é repetir o **nome**, o **telefone**, a **cidade**: informações que mudam e precisam ser corrigidas em vários lugares.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: aplicar o teste 2 em tabela de chave simples**

Se a chave primária tem **uma** coluna só, não existe "pedaço da chave": a tabela passa automaticamente no teste 2. Vá direto ao teste 3.
:::

## 19.7 Exercícios

### Exercício 1 (resolvido: só acompanhe)

Tabela **pedidos** (numero, nome_cliente, telefone_cliente, data). Chave: numero.

- Teste 1: nenhuma célula com lista. Passa.
- Teste 2: chave de uma coluna só. Passa.
- Teste 3: o **telefone_cliente** depende do **cliente**, não do pedido. Reprova.
- Conserto: **clientes** (codigo, nome, telefone) · **pedidos** (numero, codigo_cliente, data).

### Exercício 2 (meio resolvido: complete)

Tabela **turmas** (codigo, estilo, horario, nome_professor, telefone_professor). Chave: codigo.

- Teste 1: ________.
- Teste 2: passa, porque ________.
- Teste 3: ________ depende de ________. Conserto: ________.

### Exercício 3 (sozinho)

Tabela **itens_pedido** (numero_pedido, codigo_produto, quantidade, descricao_produto, preco_produto). Chave: (numero_pedido, codigo_produto).

Faça os três testes e arrume.

### Exercício 4 (os sustos)

Na tabela **alunos_cursos** (matricula, nome_aluno, codigo_curso, nome_curso, mensalidade_curso), dê um exemplo de cada susto: ao incluir, ao alterar e ao apagar.

## 19.8 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. O nome_cliente também foi para clientes, porque depende do cliente, e não do pedido.

**Exercício 2:** Teste 1: **passa** (nenhuma lista). Teste 2: passa, porque **a chave tem uma coluna só**. Teste 3: **nome_professor e telefone_professor** dependem **do professor**, e não da turma. Conserto: **professores** (codigo, nome, telefone) · **turmas** (codigo, estilo, horario, codigo_professor).

**Exercício 3:** Teste 1: passa. Teste 2: **descricao_produto** e **preco_produto** dependem **só do codigo_produto** (um pedaço da chave). Reprova. A **quantidade** depende do par inteiro: fica. Conserto: **produtos** (codigo, descricao, preco) · **itens_pedido** (numero_pedido, codigo_produto, quantidade). Teste 3 nas duas: passam. Uma observação de quem trabalha com lojas: às vezes se guarda o **preço do dia da venda** em itens_pedido, porque o preço do produto muda com o tempo. Aí ele depende do par (é o preço **daquele** pedido), e está certo ficar ali.

**Exercício 4:** Incluir: não dá para cadastrar um curso novo sem nenhum aluno. Alterar: se a mensalidade de um curso subir, é preciso trocar em todas as linhas dos alunos desse curso. Apagar: se o único aluno de um curso sair, o banco esquece o curso e a mensalidade dele.
:::

## O que você aprendeu

- Tabela mal arrumada dá **três sustos** (anomalias): ao incluir, ao alterar e ao apagar.
- **Dependência** é "quem manda em quem": sabendo a carteirinha, sei o nome.
- **Normalização** é arrumar a tabela com testes, as **formas normais**, criadas por Codd (1970 e 1971).
- **1FN:** cada célula, um valor só. **2FN:** depender da chave inteira. **3FN:** nada de chefe intermediário.
- A frase de Kent: **a chave, a chave inteira e nada além da chave**.
- Um croqui bem feito costuma gerar tabelas já normalizadas.

## No próximo capítulo

Chegou a hora de juntar tudo. No **Capítulo 20: A biblioteca traduzida**, o croqui completo da Vira-Página vira a planta completa: oito tabelas, todas as setinhas, o dicionário de dados inteiro e a vistoria final. É a planta que, na Parte 4, vai virar um banco de verdade.

## Para saber mais

- **CODD, Edgar F.** Further normalization of the data base relational model. *IBM Research Report* RJ909, 1971. Publicado depois em: RUSTIN, R. (org.). *Data Base Systems*. Englewood Cliffs: Prentice-Hall, 1972. É o trabalho que definiu a segunda e a terceira formas normais.
- **KENT, William.** A simple guide to five normal forms in relational database theory. *Communications of the ACM*, v. 26, n. 2, p. 120-125, fev. 1983. Um guia curto e claro, de onde vem a frase sobre "a chave, a chave inteira e nada além da chave".
- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Traz a normalização com exemplos passo a passo, partindo de documentos e planilhas.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 14 apresenta as dependências funcionais e as formas normais, com as anomalias de inserção, exclusão e modificação.
