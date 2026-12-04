---
titulo: Criar as tabelas
parte: Parte 4 · O banco ganha vida
numero: Capítulo 22
arquivo: capitulo-22.html
anterior: capitulo-21.html|Onde rodar, sem instalar nada
proximo: capitulo-23.html|Guardar dados
---

A planta do capítulo 20 tem oito tabelas. Neste capítulo, cada uma vai ser **construída** no SQLite, com as colunas, os tipos, as chaves e as regras. É o momento de levantar as paredes da casa.

::: {.fala .losangelo}
O dia da construção! Vou ver as minhas setinhas virando concreto!
:::

::: {.fala .integra}
Concreto não. Código. Mas é tão firme quanto.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **1 comando novo**, o **CREATE TABLE** (criar tabela), e as **5 regras** que se escrevem junto com as colunas: **PRIMARY KEY**, **NOT NULL**, **UNIQUE**, **CHECK** e **REFERENCES**. Cada regra é a tradução de algo que você já anotou no dicionário de dados.
:::

## 22.1 A primeira tabela: editoras

Comece pela tabela mais simples, que não aponta para ninguém:

```
CREATE TABLE editoras (
  cnpj    TEXT PRIMARY KEY,
  nome    TEXT NOT NULL,
  cidade  TEXT
);
```

**Passo 1: palavra por palavra**

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `CREATE` | CRIE | Ordem para construir algo novo |
| `TABLE` | TABELA | O que será construído |
| `editoras` | (tabela) | O nome da tabela nova |
| `(` | (abre parênteses) | Começa a lista de colunas |
| `cnpj` | (coluna) | A primeira coluna |
| `TEXT` | TEXTO | O tipo de dado da coluna (capítulo 15) |
| `PRIMARY KEY` | CHAVE PRIMÁRIA | Regra: esta coluna é a chave primária (capítulo 16) |
| `,` | (vírgula) | Separa uma coluna da outra |
| `nome` | (coluna) | A segunda coluna |
| `TEXT` | TEXTO | Tipo de dado |
| `NOT NULL` | NÃO NULO | Regra: esta coluna nunca pode ficar vazia |
| `,` | (vírgula) | Separa as colunas |
| `cidade` | (coluna) | A terceira coluna |
| `TEXT` | TEXTO | Tipo de dado (sem regra: pode ficar vazia) |
| `)` | (fecha parênteses) | Termina a lista de colunas |
| `;` | (ponto final) | Fim do comando |

**Passo 2: a frase inteira, ao pé da letra**

> CRIE TABELA editoras ( cnpj TEXTO CHAVE PRIMÁRIA, nome TEXTO NÃO NULO, cidade TEXTO ).

**Passo 3: em português do dia a dia**

> Crie a tabela de editoras, com três colunas: o CNPJ, que é a chave; o nome, que é obrigatório; e a cidade, que pode ficar em branco.

Repare que o comando ocupa **várias linhas**. Isso é só para ficar bonito: para o banco, as quebras de linha e os espaços extras não fazem diferença. O que manda é o **ponto e vírgula** no fim.

::: {.fala .dado}
Os espaços a mais no meio são para alinhar as colunas? Que capricho!
:::

::: {.fala .integra}
Capricho que ajuda a enxergar. Recomendo.
:::

## 22.2 A tabela com setinha: livros

```
CREATE TABLE livros (
  codigo        INTEGER PRIMARY KEY,
  titulo        TEXT NOT NULL,
  ano           INTEGER CHECK (ano > 1400),
  cnpj_editora  TEXT NOT NULL REFERENCES editoras (cnpj)
);
```

Duas regras novas aparecem aqui. Veja só as palavras novas:

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `INTEGER` | INTEIRO | Tipo de dado: número sem vírgula |
| `CHECK` | CONFIRA | Regra: só aceite se a condição for verdadeira |
| `(ano > 1400)` | (condição) | A condição: o ano deve ser **maior que** 1400 |
| `REFERENCES` | REFERE-SE A | Regra: esta coluna é uma **setinha** (chave estrangeira) |
| `editoras` | (tabela) | Para qual tabela a setinha aponta |
| `(cnpj)` | (coluna) | Para qual coluna dessa tabela |

**Frase literal da última coluna:** cnpj_editora TEXTO NÃO NULO REFERE-SE A editoras (cnpj).

**Em português do dia a dia:** a coluna cnpj_editora é obrigatória e aponta para o CNPJ de uma editora que exista.

E a regra do ano? Por que 1400? Porque a imprensa de tipos móveis de Gutenberg é do século XV: um livro impresso com ano anterior a isso só pode ser erro de digitação (alguém escreveu 201 em vez de 2019). A regra **CHECK** é a Dona Íntegra conferindo, na porta, se o valor faz sentido.

::: {.caixa .guarde}
**💡 Guarde isto: do dicionário para o SQL**

| **No dicionário de dados** | **No CREATE TABLE** |
| --- | --- |
| Chave primária | `PRIMARY KEY` |
| Pode ser nulo? **Não** | `NOT NULL` |
| Não pode repetir (chave candidata) | `UNIQUE` |
| Condição (ano maior que 1400) | `CHECK (condição)` |
| Aponta para outra tabela | `REFERENCES tabela (coluna)` |
:::

## 22.3 Chave de duas colunas: autorias

Quando a chave primária é um **par** (capítulo 16), ela não cabe ao lado de uma coluna só. Ela vem **no fim**, numa linha própria:

```
CREATE TABLE autorias (
  codigo_livro  INTEGER NOT NULL REFERENCES livros (codigo),
  codigo_autor  INTEGER NOT NULL REFERENCES autores (codigo),
  PRIMARY KEY (codigo_livro, codigo_autor)
);
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `PRIMARY KEY` | CHAVE PRIMÁRIA | A regra de chave primária, agora sozinha numa linha |
| `(codigo_livro, codigo_autor)` | (colunas) | As duas colunas que, **juntas**, formam a chave |

**Em português do dia a dia:** crie a tabela de autorias, em que cada linha liga um livro a um autor; as duas setinhas são obrigatórias; e o mesmo par livro-autor não pode aparecer duas vezes.

Atenção à ordem: a tabela **autorias** aponta para **autores**, então **autores tem que existir antes**. Senão, a setinha aponta para uma tabela que ainda não foi construída. Regra de obra: **primeiro as tabelas que não apontam para ninguém, depois as que apontam.**

## 22.4 Regra que envolve duas colunas: emprestimos

A última tabela tem uma regra que olha **duas colunas ao mesmo tempo**: a data prevista não pode ser antes da data de saída. Essa regra também vai numa linha própria, no fim:

```
CREATE TABLE emprestimos (
  numero             INTEGER PRIMARY KEY,
  codigo_livro       INTEGER NOT NULL REFERENCES livros (codigo),
  carteirinha        INTEGER NOT NULL REFERENCES leitores (carteirinha),
  codigo_voluntario  INTEGER NOT NULL REFERENCES voluntarios (codigo),
  data_saida         TEXT NOT NULL,
  data_prevista      TEXT NOT NULL,
  data_devolucao     TEXT,
  CHECK (data_prevista >= data_saida)
);
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `CHECK` | CONFIRA | Regra de conferência |
| `data_prevista` | (coluna) | A data combinada para devolver |
| `>=` | MAIOR OU IGUAL A | Sinal de comparação |
| `data_saida` | (coluna) | A data em que o livro saiu |

**Frase literal:** CONFIRA ( data_prevista MAIOR OU IGUAL A data_saida ).

**Em português do dia a dia:** não aceite empréstimo com devolução marcada para antes do dia em que o livro saiu.

E repare na **data_devolucao**: sem nenhuma regra. Ela **pode** ficar vazia, porque fica nula enquanto o livro está fora (capítulo 15).

::: {.caixa .guarde}
**💡 Guarde isto: as comparações**

| **Sinal** | **Lê-se** |
| --- | --- |
| `=` | igual a |
| `<>` ou `!=` | diferente de |
| `>` | maior que |
| `<` | menor que |
| `>=` | maior ou igual a |
| `<=` | menor ou igual a |

Com datas no formato ano-mês-dia (capítulo 15), "maior" quer dizer "mais tarde" e "menor" quer dizer "mais cedo".
:::

## 22.5 As oito tabelas, na ordem certa

Cole tudo no Fiddle, depois das três linhas do capítulo 21, e clique em Run:

```
CREATE TABLE editoras (
  cnpj    TEXT PRIMARY KEY,
  nome    TEXT NOT NULL,
  cidade  TEXT
);

CREATE TABLE livros (
  codigo        INTEGER PRIMARY KEY,
  titulo        TEXT NOT NULL,
  ano           INTEGER CHECK (ano > 1400),
  cnpj_editora  TEXT NOT NULL REFERENCES editoras (cnpj)
);

CREATE TABLE autores (
  codigo         INTEGER PRIMARY KEY,
  nome           TEXT NOT NULL,
  nacionalidade  TEXT
);

CREATE TABLE autorias (
  codigo_livro  INTEGER NOT NULL REFERENCES livros (codigo),
  codigo_autor  INTEGER NOT NULL REFERENCES autores (codigo),
  PRIMARY KEY (codigo_livro, codigo_autor)
);

CREATE TABLE leitores (
  carteirinha      INTEGER PRIMARY KEY,
  nome             TEXT NOT NULL,
  data_nascimento  TEXT,
  rua              TEXT,
  numero           TEXT,
  bairro           TEXT
);

CREATE TABLE telefones (
  carteirinha  INTEGER NOT NULL REFERENCES leitores (carteirinha),
  telefone     TEXT NOT NULL,
  PRIMARY KEY (carteirinha, telefone)
);

CREATE TABLE voluntarios (
  codigo    INTEGER PRIMARY KEY,
  nome      TEXT NOT NULL,
  telefone  TEXT
);

CREATE TABLE emprestimos (
  numero             INTEGER PRIMARY KEY,
  codigo_livro       INTEGER NOT NULL REFERENCES livros (codigo),
  carteirinha        INTEGER NOT NULL REFERENCES leitores (carteirinha),
  codigo_voluntario  INTEGER NOT NULL REFERENCES voluntarios (codigo),
  data_saida         TEXT NOT NULL,
  data_prevista      TEXT NOT NULL,
  data_devolucao     TEXT,
  CHECK (data_prevista >= data_saida)
);
```

Se nada aparecer na área de respostas, **é bom sinal**: comandos que constroem não respondem nada quando dá certo. Para conferir, escreva a linha abaixo (de novo um pedido ao programa, com ponto na frente e sem ponto e vírgula):

```
.tables
```

A resposta é a lista das tabelas: autores, autorias, editoras, emprestimos, leitores, livros, telefones e voluntarios. Oito paredes de pé.

::: {.fala .losangelo}
Oito tabelas! Sete setinhas! Estou emocionado. Cadê o meu lenço?
:::

## 22.6 E se eu errar? DROP TABLE

Se você criou uma tabela com erro, o jeito mais simples, enquanto ela ainda está vazia, é **demolir e construir de novo**:

```
DROP TABLE autorias;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `DROP` | DERRUBE | Ordem para destruir |
| `TABLE` | TABELA | O que será destruído |
| `autorias` | (tabela) | Qual tabela |
| `;` | (ponto final) | Fim do comando |

**Em português do dia a dia:** derrube a tabela autorias, com tudo o que estiver dentro.

::: {.caixa .pegadinha}
**⚠️ Cuidado com o DROP TABLE**

Ele apaga a tabela **e todos os dados dela**, sem pedir confirmação. Num banco de verdade, com dados de verdade, não se usa DROP TABLE para corrigir um detalhe. Aqui, no Fiddle, com a tabela vazia, tudo bem.
:::

## 22.7 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: vírgula na última coluna**

`cidade TEXT,` seguido de `);` dá erro: a vírgula avisa que vem mais uma coluna, e ela não vem. A **última** linha antes do `)` não tem vírgula.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: criar na ordem errada**

Criar **emprestimos** antes de **leitores**. Primeiro as tabelas que não apontam para ninguém (editoras, autores, leitores, voluntarios); depois as que apontam.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: criar a mesma tabela duas vezes**

Rodar o CREATE TABLE de novo, com a tabela já existindo, dá o erro "table already exists" ("a tabela já existe"). Ou você recarrega a página do Fiddle (que começa um banco vazio), ou usa o DROP TABLE antes.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: acento no nome**

`CREATE TABLE empréstimos` pode até funcionar no SQLite, mas vai te obrigar a digitar o acento para sempre, e outros programas podem estranhar. Sem acento (capítulo 15).
:::

## 22.8 Exercícios

### Exercício 1 (resolvido: só acompanhe)

A tabela **turmas** da escola de idiomas: codigo (chave), idioma (obrigatório), horario (opcional) e codigo_professor (obrigatório, aponta para professores).

```
CREATE TABLE turmas (
  codigo            INTEGER PRIMARY KEY,
  idioma            TEXT NOT NULL,
  horario           TEXT,
  codigo_professor  INTEGER NOT NULL REFERENCES professores (codigo)
);
```

Em português: crie a tabela de turmas; o código é a chave; o idioma é obrigatório; o horário pode ficar vazio; e toda turma aponta para um professor que exista.

### Exercício 2 (meio resolvido: complete)

A tabela **produtos**: codigo (chave), descricao (obrigatória), preco (REAL, obrigatório, maior que zero).

```
CREATE TABLE produtos (
  codigo     INTEGER ________,
  descricao  TEXT ________,
  preco      REAL NOT NULL ________ (preco > 0)
);
```

### Exercício 3 (sozinho: a horta)

Escreva os CREATE TABLE das quatro tabelas da horta (capítulo 20, exercício 1): canteiros, voluntarios, telefones_voluntarios e cuidados. Escolha a ordem certa.

### Exercício 4 (1:1 com UNIQUE)

Escreva o CREATE TABLE de **salas** (codigo, nome, codigo_voluntario), em que todo voluntário coordena no máximo uma sala e toda sala tem um voluntário (capítulo 17). Use **UNIQUE**.

### Exercício 5 (caça ao erro)

```
CREATE TABLE leitores (
  carteirinha INTEGER PRIMARY KEY
  nome TEXT NOT NULL,
  bairro TEXT,
);
```

Encontre os dois erros.

## 22.9 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Lembre que a tabela professores precisa ser criada antes.

**Exercício 2:** `PRIMARY KEY`; `NOT NULL`; `CHECK`.

**Exercício 3:** primeiro as que não apontam para ninguém:

```
CREATE TABLE canteiros (
  numero       INTEGER PRIMARY KEY,
  tamanho      REAL,
  tipo_planta  TEXT NOT NULL CHECK (tipo_planta IN ('hortaliça', 'erva', 'flor'))
);

CREATE TABLE voluntarios (
  codigo  INTEGER PRIMARY KEY,
  nome    TEXT NOT NULL
);

CREATE TABLE telefones_voluntarios (
  codigo_voluntario  INTEGER NOT NULL REFERENCES voluntarios (codigo),
  telefone           TEXT NOT NULL,
  PRIMARY KEY (codigo_voluntario, telefone)
);

CREATE TABLE cuidados (
  codigo_voluntario  INTEGER NOT NULL REFERENCES voluntarios (codigo),
  numero_canteiro    INTEGER NOT NULL REFERENCES canteiros (numero),
  dia_rega           TEXT,
  PRIMARY KEY (codigo_voluntario, numero_canteiro)
);
```

O **CHECK** com **IN** é um presente extra: `tipo_planta IN ('hortaliça', 'erva', 'flor')` quer dizer "o tipo de planta tem que ser **um destes três**". Se você não usou, tudo bem: a regra é opcional.

**Exercício 4:**

```
CREATE TABLE salas (
  codigo             INTEGER PRIMARY KEY,
  nome               TEXT NOT NULL,
  codigo_voluntario  INTEGER NOT NULL UNIQUE REFERENCES voluntarios (codigo)
);
```

**NOT NULL**: toda sala tem voluntário. **UNIQUE**: o mesmo voluntário não aparece em duas salas.

**Exercício 5:** 1) Falta a **vírgula** depois de `PRIMARY KEY`. 2) Sobra a **vírgula** depois de `bairro TEXT`, a última coluna.
:::

## O que você aprendeu

- **CREATE TABLE** constrói uma tabela: nome, parênteses, colunas separadas por vírgula, ponto e vírgula no fim.
- Cada coluna leva **nome**, **tipo** (INTEGER, TEXT, REAL) e, se precisar, **regras**.
- **PRIMARY KEY** (chave primária), **NOT NULL** (não pode ser nulo), **UNIQUE** (não repete), **CHECK** (condição), **REFERENCES** (setinha).
- Chave de duas colunas e regras que olham duas colunas vão **numa linha própria, no fim**.
- **Ordem da obra:** primeiro as tabelas que não apontam para ninguém.
- **DROP TABLE** derruba a tabela inteira, com os dados. Cuidado.

## No próximo capítulo

As paredes estão de pé, mas a casa está vazia. No **Capítulo 23: Guardar dados**, você vai colocar a Ana, o Pedro, a Carla, o Dom Casmurro e todos os outros dentro do banco, com o comando **INSERT**. E vai ver, pela primeira vez, a Dona Íntegra **recusando** um dado errado.

## Para saber mais

- **SQLITE.** *CREATE TABLE*. A documentação oficial do comando, com todas as regras de coluna (PRIMARY KEY, NOT NULL, UNIQUE, CHECK, REFERENCES). [Ler a documentação](https://www.sqlite.org/lang_createtable.html) (em inglês).
- **SQLITE.** *Datatypes in SQLite*. Os tipos de dado do SQLite. [Ler a documentação](https://www.sqlite.org/datatype3.html) (em inglês).
- **SQLITE.** *Command Line Shell for SQLite*. Explica os pedidos que começam com ponto, como `.tables` e `.mode box`. [Ler a documentação](https://www.sqlite.org/cli.html) (em inglês).
