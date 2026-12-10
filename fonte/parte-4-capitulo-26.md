---
titulo: A biblioteca funcionando
parte: Parte 4 · O banco ganha vida
numero: Capítulo 26
arquivo: capitulo-26.html
anterior: capitulo-25.html|Trocar, apagar e o perigo do filtro esquecido
proximo: epilogo.html|Epílogo: E quando a tabela não basta?
---

Lá no capítulo 1, o Dado chegou correndo com um "4" na placa e ninguém sabia o que aquele número queria dizer. Vinte e cinco capítulos depois, a Biblioteca Comunitária Vira-Página tem um banco de dados de verdade: oito tabelas, sete setinhas, regras que se defendem sozinhas e respostas para qualquer pergunta.

Neste último capítulo, você vai montar o banco inteiro de uma vez, ensinar à Dona Íntegra a regra mais esperta da biblioteca e fazer as perguntas que a coordenação faz todos os dias.

::: {.fala .losangelo}
O último capítulo! Eu não trouxe lenço suficiente.
:::

::: {.fala .integra}
Ninguém chora antes de rodar o script.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **3 coisas novas**: o **script** (o arquivo com todos os comandos), o **índice** (com o comando CREATE UNIQUE INDEX) e a **subconsulta** (uma pergunta dentro de outra). E vai usar a função **date('now')**, que diz a data de hoje.
:::

## 26.1 O banco inteiro num arquivo só

::: {.caixa .palavra}
**📖 Palavra nova: script**

**Script** é um **arquivo de texto com vários comandos**, na ordem certa, para serem rodados de uma vez. É a receita inteira escrita num papel só.
:::

O script completo da Vira-Página está no site da apostila, pronto para usar: [do-dado-ao-banco.vercel.app/sql/viragina.txt](https://do-dado-ao-banco.vercel.app/sql/viragina.txt) (a mesma coisa, com a extensão própria de SQL, está em [viragina.sql](https://do-dado-ao-banco.vercel.app/sql/viragina.sql), para baixar). Ele tem, nesta ordem:

1. o `PRAGMA foreign_keys = ON;` (capítulo 21);
2. as oito tabelas (capítulo 22);
3. a regra esperta deste capítulo (seção 26.2);
4. todos os dados de exemplo (capítulo 23).

**Como usar:** abra o link, selecione tudo (Ctrl+A), copie (Ctrl+C), abra o [SQLite Fiddle](https://sqlite.org/fiddle), cole (Ctrl+V) na área de cima, acrescente `.mode box` na primeira linha e clique em **Run**. Em um segundo, a Vira-Página inteira está de pé.

::: {.fala .dado}
Um segundo? Eu levei vinte e cinco capítulos!
:::

::: {.fala .integra}
E foram esses vinte e cinco capítulos que fizeram o segundo funcionar.
:::

## 26.2 A regra mais esperta: um livro não sai duas vezes

No capítulo 20, ficou anotada no dicionário uma regra que nenhuma coluna sozinha conseguia cobrar: **o mesmo livro não pode ter dois empréstimos em aberto ao mesmo tempo**. Afinal, um exemplar não pode estar na mão de duas pessoas.

Repare que **não dá** para simplesmente proibir que o código do livro se repita em emprestimos: o Dom Casmurro 1024 **já saiu três vezes** (em março, maio e outubro), e isso é normal. O que não pode é repetir **entre os empréstimos abertos**, os que têm a devolução vazia.

Para isso, o SQLite tem uma ferramenta chamada **índice**.

::: {.caixa .palavra}
**📖 Palavra nova: índice**

**Índice** é uma lista organizada que o banco monta **por fora** da tabela para achar as linhas mais depressa, como o índice remissivo no fim de um livro. Um índice **UNIQUE** ("único") tem um poder a mais: ele **não deixa** o mesmo valor aparecer duas vezes.
:::

E o pulo do gato: o índice pode valer **só para algumas linhas**, as que cumprem uma condição.

```
CREATE UNIQUE INDEX livro_fora_unico
ON emprestimos (codigo_livro)
WHERE data_devolucao IS NULL;
```

**Passo 1: palavra por palavra**

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `CREATE` | CRIE | Ordem para construir algo novo |
| `UNIQUE` | ÚNICO | Regra: não pode haver repetição |
| `INDEX` | ÍNDICE | O que será construído |
| `livro_fora_unico` | (nome) | O nome que nós demos à regra |
| `ON` | EM | Em qual tabela |
| `emprestimos` | (tabela) | A tabela de empréstimos |
| `(codigo_livro)` | (coluna) | A coluna que não pode repetir |
| `WHERE` | ONDE | "Somente nas linhas em que" |
| `data_devolucao` | (coluna) | A data de devolução |
| `IS NULL` | É NULO | Está vazia (o livro não voltou) |
| `;` | (ponto final) | Fim do comando |

**Passo 2: a frase inteira, ao pé da letra**

> CRIE ÍNDICE ÚNICO livro_fora_unico EM emprestimos ( codigo_livro ) ONDE data_devolucao É NULO.

**Passo 3: em português do dia a dia**

> Entre os empréstimos que ainda não voltaram, o mesmo livro não pode aparecer duas vezes.

### Testando a regra

Hoje, o Dom Casmurro **1024** está com a Ana (empréstimo 5, aberto). O Pedro chega ao balcão e pede o mesmo exemplar:

```
INSERT INTO emprestimos (numero, codigo_livro, carteirinha, codigo_voluntario, data_saida, data_prevista)
VALUES (6, 1024, 2, 5, '2026-12-04', '2026-12-18');
```

Resposta: `UNIQUE constraint failed: emprestimos.codigo_livro`. **Recusado.** O 1024 já está fora.

Mas o gêmeo, o **1025**, está na estante:

```
INSERT INTO emprestimos (numero, codigo_livro, carteirinha, codigo_voluntario, data_saida, data_prevista)
VALUES (6, 1025, 2, 5, '2026-12-04', '2026-12-18');
```

**Aceito.** O Pedro sai com o Dom Casmurro 1025.

::: {.fala .integra}
Esta é a minha regra preferida. Ela impede um erro que nem o voluntário mais atento perceberia numa tarde de movimento.
:::

::: {.fala .losangelo}
Os gêmeos salvaram o dia! Um com a Ana, outro com o Pedro! Ninguém sai triste!
:::

::: {.caixa .pegadinha}
**⚠️ Atenção: nem todo banco aceita o WHERE no índice**

O índice com WHERE (chamado de **índice parcial**) funciona no **SQLite** e no **PostgreSQL**. Outros bancos, como o **MySQL**, não têm essa forma, e a mesma regra precisa ser feita por outro caminho. É um bom lembrete: o SQL é um padrão, mas cada banco tem os seus sotaques. Quando mudar de banco, confira a documentação.
:::

## 26.3 As perguntas de todo dia

A coordenação da Vira-Página tem quatro perguntas que faz toda semana. Cada uma usa o que você já sabe, mais uma ferramenta nova.

### Pergunta 1: quem está atrasado?

Atrasado é quem está com o livro (devolução vazia) e já passou da data prevista. Para isso, o banco precisa saber **que dia é hoje**:

```
SELECT leitores.nome, livros.titulo, emprestimos.data_prevista
FROM emprestimos
JOIN leitores ON emprestimos.carteirinha = leitores.carteirinha
JOIN livros ON emprestimos.codigo_livro = livros.codigo
WHERE emprestimos.data_devolucao IS NULL
  AND emprestimos.data_prevista < date('now')
ORDER BY emprestimos.data_prevista;
```

A peça nova é **date('now')**:

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `date` | DATA | Uma **função**: uma pequena máquina que devolve um valor |
| `('now')` | (agora) | O pedido: "a data de agora" |

Frase literal da condição nova: data_prevista MENOR QUE DATA('agora'). Em português: **a data combinada já passou.**

Em 4 de dezembro de 2026, a resposta seria:

| **nome** | **titulo** | **data_prevista** |
| --- | --- | --- |
| Ana Souza | O Cortiço | 2026-04-29 |
| Carla Dias | Contos da Vila | 2026-06-05 |
| Ana Souza | Dom Casmurro | 2026-10-15 |

Como o date('now') muda todo dia, a sua resposta pode ser diferente, dependendo do dia em que você rodar (e de quais devoluções você registrou no capítulo 25).

::: {.fala .dado}
A Ana está com dois livros atrasados! E ela parecia tão certinha!
:::

::: {.fala .integra}
Os dados não julgam, Dado. Eles só mostram. Quem liga para a Ana, com educação, é o voluntário.
:::

### Pergunta 2: quais livros estão na estante?

Na estante estão os livros que **não aparecem** entre os empréstimos abertos. Aqui entra uma ferramenta nova: uma **pergunta dentro da outra**.

```
SELECT codigo, titulo FROM livros
WHERE codigo NOT IN (SELECT codigo_livro FROM emprestimos WHERE data_devolucao IS NULL);
```

::: {.caixa .palavra}
**📖 Palavra nova: subconsulta**

**Subconsulta** é um **SELECT dentro de outro SELECT**, entre parênteses. O banco responde primeiro a de dentro e usa a resposta na de fora.
:::

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `NOT IN` | NÃO ESTÁ EM | Confere se o valor **não está** numa lista |
| `(SELECT ... )` | (subconsulta) | A lista: os códigos dos livros que estão fora |

Leia de dentro para fora:

1. **Dentro:** quais livros estão fora? Os códigos 1024, 2001 e 3001.
2. **Fora:** mostre os livros cujo código **não está** nessa lista.

Resposta (com os dados do capítulo 23): só o **1025, Dom Casmurro**. O gêmeo está na estante, esperando o Pedro.

### Pergunta 3: quais livros são os mais pedidos?

```
SELECT livros.codigo, livros.titulo, COUNT(*) AS vezes
FROM emprestimos
JOIN livros ON emprestimos.codigo_livro = livros.codigo
GROUP BY livros.codigo
ORDER BY vezes DESC;
```

Em português: **conte quantas vezes cada exemplar saiu e mostre do mais pedido para o menos pedido.**

| **codigo** | **titulo** | **vezes** |
| --- | --- | --- |
| 1024 | Dom Casmurro | 3 |
| 2001 | O Cortiço | 1 |
| 3001 | Contos da Vila | 1 |

(Com o mesmo número de saídas, O Cortiço e Contos da Vila podem aparecer em qualquer ordem entre si.)

### Pergunta 4: quantos anos tem cada leitor?

A idade é derivada (capítulo 11): não está guardada, é **calculada** a partir da data de nascimento. O cálculo parece complicado, mas é a mesma conta que a gente faz de cabeça:

```
SELECT nome,
  (strftime('%Y', 'now') - strftime('%Y', data_nascimento))
  - (strftime('%m-%d', 'now') < strftime('%m-%d', data_nascimento)) AS idade
FROM leitores;
```

Em português, em duas partes:

1. **strftime('%Y', ...)** pega só o **ano** de uma data. Ano de hoje menos o ano de nascimento: a idade "bruta".
2. **strftime('%m-%d', ...)** pega só o **mês e o dia**. Se o aniversário deste ano **ainda não chegou** (mês-dia de hoje é menor que o do nascimento), a comparação vale 1, e o banco tira 1 da idade bruta. Se já chegou, vale 0, e nada muda.

Em 4 de dezembro de 2026: **Ana, 36**; **Pedro, 41**; **Carla, 14**. No ano que vem, sem ninguém mexer em nada, todos estarão um ano mais velhos. É a lição do capítulo 1 funcionando: guarde a data, calcule a idade.

::: {.fala .dado}
O Pedro tem 41! Ele também é 41! Somos da mesma turma!
:::

::: {.fala .integra}
A diferença é que o 41 do Pedro foi calculado. O seu foi um acidente.
:::

## 26.4 O SQL inteiro na porta da geladeira

| **Para...** | **Comando** | **Capítulo** |
| --- | --- | --- |
| Ligar a conferência das setinhas | `PRAGMA foreign_keys = ON;` | 21 |
| Construir uma tabela | `CREATE TABLE t ( coluna TIPO regras, ... );` | 22 |
| Derrubar uma tabela | `DROP TABLE t;` | 22 |
| Guardar uma linha | `INSERT INTO t (colunas) VALUES (valores);` | 23 |
| Perguntar | `SELECT colunas FROM t JOIN ... ON ... WHERE ... GROUP BY ... ORDER BY ...;` | 24 |
| Trocar | `UPDATE t SET coluna = valor WHERE ...;` | 25 |
| Apagar | `DELETE FROM t WHERE ...;` | 25 |
| Rede de segurança | `BEGIN;` ... `COMMIT;` ou `ROLLBACK;` | 25 |
| Regra de "não repetir em parte das linhas" | `CREATE UNIQUE INDEX nome ON t (coluna) WHERE ...;` | 26 |

## 26.5 O projeto final

Este é o seu trabalho de conclusão. Faça com calma, um passo de cada vez, voltando aos capítulos sempre que precisar.

> "A **Horta Comunitária Raiz** quer um banco de dados. Cada **canteiro** tem um número, um tamanho em metros quadrados e o tipo de planta (hortaliça, erva ou flor). Cada **voluntário** tem um código, o nome e um ou mais telefones. Cada canteiro é cuidado por um ou mais voluntários, e cada voluntário pode cuidar de vários canteiros; há voluntários novos que ainda não cuidam de nenhum. Para cada voluntário em cada canteiro, a horta quer saber o dia da semana em que ele rega. A horta também registra as **colheitas**: cada colheita tem um número, a data, o canteiro de onde saiu e a quantidade em quilos."

**Entregue:**

1. **O croqui** (Parte 2): entidades, relacionamentos, cardinalidades, atributos e chaves, com o dicionário de dados.
2. **A planta** (Parte 3): as tabelas, com chaves primárias e estrangeiras, tipos, "pode ser nulo?" e a vistoria das formas normais.
3. **O script** (Parte 4): os CREATE TABLE, pelo menos três linhas de dados em cada tabela, e o SELECT que responde a cada pergunta:
   a) Quem rega o canteiro 1, e em que dia?
   b) Quantos quilos cada canteiro já produziu? (Dica: **SUM**, "some", funciona como o COUNT, mas soma os valores de uma coluna: `SUM(quantidade)`.)
   c) Quais voluntários ainda não cuidam de nenhum canteiro? (Dica: subconsulta com NOT IN.)

## 26.6 Gabarito comentado do projeto final

::: gabarito
**1. Croqui:** **Voluntário** (código, nome, telefone (1,n)) **(1,n)** ◇ cuida de ◇ **(0,n) Canteiro** (número, tamanho, tipo de planta), com **dia da rega** no losango. **Canteiro (1,1)** ◇ produz ◇ **(0,n) Colheita** (número, data, quantidade): cada colheita sai de um canteiro; cada canteiro tem nenhuma ou muitas colheitas.

**2. Planta:** canteiros (numero PK, tamanho, tipo_planta) · voluntarios (codigo PK, nome) · telefones_voluntarios (codigo_voluntario FK, telefone; PK o par) · cuidados (codigo_voluntario FK, numero_canteiro FK, dia_rega; PK o par) · colheitas (numero PK, data, quantidade, numero_canteiro FK não nulo). Vistoria: todas passam nos três testes.

**3. Script** (uma resposta possível; os quatro primeiros CREATE TABLE estão no gabarito do capítulo 22):

```
CREATE TABLE colheitas (
  numero           INTEGER PRIMARY KEY,
  data             TEXT NOT NULL,
  quantidade       REAL NOT NULL CHECK (quantidade > 0),
  numero_canteiro  INTEGER NOT NULL REFERENCES canteiros (numero)
);

INSERT INTO canteiros (numero, tamanho, tipo_planta) VALUES
  (1, 6, 'hortaliça'), (2, 4, 'erva'), (3, 5, 'flor');
INSERT INTO voluntarios (codigo, nome) VALUES
  (21, 'Carla Dias'), (22, 'Bruno Lima'), (23, 'Rosa Lima');
INSERT INTO telefones_voluntarios (codigo_voluntario, telefone) VALUES
  (21, '(27) 97777-0003'), (22, '(27) 96666-0005'), (23, '(27) 94444-0004');
INSERT INTO cuidados (codigo_voluntario, numero_canteiro, dia_rega) VALUES
  (21, 1, 'segunda-feira'), (22, 1, 'quinta-feira'), (21, 2, 'terça-feira');
INSERT INTO colheitas (numero, data, quantidade, numero_canteiro) VALUES
  (1, '2026-11-02', 3.5, 1), (2, '2026-11-16', 2.0, 1), (3, '2026-11-20', 0.8, 2);
```

Repare que, no SQL, o número com vírgula se escreve **com ponto**: 3.5, e não 3,5 (a vírgula separa os valores).

a)

```
SELECT voluntarios.nome, cuidados.dia_rega
FROM cuidados
JOIN voluntarios ON cuidados.codigo_voluntario = voluntarios.codigo
WHERE cuidados.numero_canteiro = 1;
```

Resposta: Carla Dias (segunda-feira) e Bruno Lima (quinta-feira).

b)

```
SELECT numero_canteiro, SUM(quantidade) AS quilos
FROM colheitas
GROUP BY numero_canteiro;
```

Resposta: canteiro 1, 5.5 quilos; canteiro 2, 0.8 quilo. O canteiro 3 não aparece, porque ainda não teve colheita.

c)

```
SELECT nome FROM voluntarios
WHERE codigo NOT IN (SELECT codigo_voluntario FROM cuidados);
```

Resposta: Rosa Lima, a voluntária nova.

Se o seu banco ficou diferente deste e você consegue explicar cada escolha, ele está certo. Projeto de banco de dados não tem uma resposta só: tem respostas **bem justificadas**.
:::

## 26.7 Até logo

Você começou esta apostila sem saber o que era um dado. Agora sabe:

- transformar uma conversa num **croqui** (Parte 2);
- transformar o croqui numa **planta** arrumada (Parte 3);
- construir o banco, guardar dados, fazer perguntas e corrigir com segurança, em **SQL** (Parte 4).

Guarde o caminho inteiro numa tabela só. Ele serve para a Vira-Página, para a horta, para a clínica e para qualquer problema que você encontrar daqui para a frente:

### Do problema ao banco funcionando

| **Etapa** | **Pergunta que responde** | **Ferramenta** |
| --- | --- | --- |
| 1. A dor | Que problema precisa ser resolvido? | Conversa, pesquisa, prints |
| 2. Modelo conceitual (MER) | Quais coisas existem e como se ligam? | brModelo |
| 3. Modelo lógico | Quais tabelas, colunas e chaves? | Papel ou texto (ENTIDADE: coluna, coluna) |
| 4. Modelo físico | Como criar as tabelas de verdade? | SQL num SGBD: CREATE TABLE e CREATE UNIQUE INDEX |
| 5. Dados | O que vai dentro? | SQL: INSERT |
| 6. Perguntas ao banco | Que respostas quem decide quer? | SQL: SELECT |
| 7. Telas | Como as pessoas usam? | Protótipo de interface |

As etapas 1 a 6 são o que você praticou nesta apostila. A etapa 7, as **telas** (o formulário do balcão, o botão "meus empréstimos" no celular), é o próximo passo: é por elas que as pessoas usam o banco sem nunca ver um SELECT. Ela fica para outra conversa.

É exatamente o caminho que se faz nos cursos de banco de dados das universidades, e o mesmo que os profissionais fazem no trabalho. A diferença é o tamanho dos bancos, não a ideia.

::: {.fala .dado}
Eu comecei como um número perdido. Agora eu sei que sou uma informação esperando contexto.
:::

::: {.fala .losangelo}
E eu casei todas as entidades! Algumas com setinha, algumas com tabela própria, e uma até consigo mesma!
:::

::: {.fala .integra}
E eu cuidei para que nada saísse errado. Foi um prazer trabalhar com vocês. Agora fechem a porta ao sair. E não esqueçam o ponto e vírgula.
:::

Se esta apostila ajudou você, passe adiante: ela é livre, como todo conhecimento deveria ser.

## O que você aprendeu na Parte 4

- O **SQL** é a língua dos bancos relacionais; o **SQLite Fiddle** roda no navegador.
- **CREATE TABLE** constrói, com PRIMARY KEY, NOT NULL, UNIQUE, CHECK e REFERENCES.
- **INSERT** guarda; as recusas da Dona Íntegra são proteção.
- **SELECT** pergunta, com WHERE, ORDER BY, COUNT, GROUP BY e **JOIN** (que segue as setinhas).
- **UPDATE** troca e **DELETE** apaga: sempre com WHERE, e com o SELECT antes.
- **BEGIN, COMMIT e ROLLBACK** são a rede de segurança.
- **Índice único parcial**, **subconsulta** e **funções de data** resolvem as perguntas mais espertas.

## Para saber mais

- **SQLITE.** *Partial Indexes*. A documentação oficial do índice com WHERE. [Ler a documentação](https://www.sqlite.org/partialindex.html) (em inglês).
- **POSTGRESQL.** *Partial Indexes*. A mesma ideia no PostgreSQL, com um exemplo de regra de "não repetir em parte das linhas". [Ler a documentação](https://www.postgresql.org/docs/current/indexes-partial.html) (em inglês).
- **SQLITE.** *Date And Time Functions*. Explica o date('now') e o strftime. [Ler a documentação](https://www.sqlite.org/lang_datefunc.html) (em inglês).
- **SQLITE.** *SQL As Understood By SQLite: the IN operator*. Explica o IN, o NOT IN e as subconsultas. [Ler a documentação](https://www.sqlite.org/lang_expr.html#the_in_and_not_in_operators) (em inglês).
- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Para continuar estudando modelagem com mais exemplos e exercícios.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. Os capítulos 6 e 7 aprofundam o SQL.
