---
titulo: Guardar dados
parte: Parte 4 · O banco ganha vida
numero: Capítulo 23
arquivo: capitulo-23.html
anterior: capitulo-22.html|Criar as tabelas
proximo: capitulo-24.html|Fazer perguntas ao banco
---

As oito tabelas estão de pé, mas vazias, como uma casa recém-construída sem nenhum móvel. Neste capítulo, os moradores chegam: as editoras, os livros, os autores, a Ana, o Pedro, a Carla, os voluntários e os empréstimos. Cada um entra com um comando chamado **INSERT**.

E, pela primeira vez, você vai ver a Dona Íntegra **trabalhando de verdade**: barrando na porta tudo o que quebraria as regras.

::: {.fala .integra}
Pode mandar os dados. Um de cada vez, em fila, com documento.
:::

::: {.fala .dado}
Ela vai pedir documento até para o Dom Casmurro?
:::

::: {.fala .integra}
Principalmente para ele. Ele tem gêmeo.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **1 comando novo**, o **INSERT INTO** (inserir em), e a palavra **NULL** escrita num comando. Também vai aprender a **ler as mensagens de erro**, que são a Dona Íntegra falando com você.
:::

## 23.1 A primeira linha: uma editora

```
INSERT INTO editoras (cnpj, nome, cidade)
VALUES ('11.111.111/0001-11', 'Editora Exemplo', 'São Paulo');
```

**Passo 1: palavra por palavra**

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `INSERT` | INSIRA | Ordem para guardar uma linha nova |
| `INTO` | EM | Diz em qual tabela |
| `editoras` | (tabela) | A tabela que vai receber a linha |
| `(cnpj, nome, cidade)` | (colunas) | Quais colunas vamos preencher, e em que ordem |
| `VALUES` | VALORES | Avisa que agora vêm os valores |
| `('11.111.111/0001-11',` | (valor) | O CNPJ, entre aspas porque é texto |
| `'Editora Exemplo',` | (valor) | O nome |
| `'São Paulo')` | (valor) | A cidade |
| `;` | (ponto final) | Fim do comando |

**Passo 2: a frase inteira, ao pé da letra**

> INSIRA EM editoras ( cnpj, nome, cidade ) VALORES ( '11.111.111/0001-11', 'Editora Exemplo', 'São Paulo' ).

**Passo 3: em português do dia a dia**

> Guarde uma editora nova: CNPJ 11.111.111/0001-11, chamada Editora Exemplo, de São Paulo.

::: {.caixa .guarde}
**💡 Guarde isto: as duas listas casam na ordem**

A primeira lista (as colunas) e a segunda (os valores) **casam na ordem**: o primeiro valor vai para a primeira coluna, o segundo para a segunda, e assim por diante.

`(cnpj, nome, cidade)` ↔ `('11.111.111/0001-11', 'Editora Exemplo', 'São Paulo')`
:::

::: {.fala .losangelo}
Duas listas que casam na ordem! Cada coluna com o seu valor! É um casamento coletivo!
:::

## 23.2 O jeito curto (e o seu perigo)

Se você preencher **todas** as colunas, **na mesma ordem em que foram criadas**, pode pular a lista de colunas:

```
INSERT INTO editoras VALUES ('22.222.222/0001-22', 'Editora Horizonte', 'Vitória');
```

É mais curto, mas exige que você **lembre a ordem exata** das colunas do CREATE TABLE. Se trocar duas de lugar, o nome vai parar na cidade e a cidade no nome, e o banco não tem como perceber (as duas são texto). Por isso, enquanto estiver aprendendo, **prefira o jeito completo**, com a lista de colunas.

## 23.3 Várias linhas num comando só

Para não repetir o INSERT a cada linha, dá para mandar **várias linhas de uma vez**, separadas por vírgula:

```
INSERT INTO autores (codigo, nome, nacionalidade) VALUES
  (77, 'Machado de Assis', 'Brasil'),
  (78, 'Aluísio Azevedo', 'Brasil'),
  (90, 'Rosa Lima', 'Brasil'),
  (91, 'Bruno Lima', 'Brasil');
```

Repare: **vírgula entre as linhas**, **ponto e vírgula só no fim**. Os números (77, 78...) vão **sem aspas**.

## 23.4 A célula vazia: NULL

Para deixar uma célula vazia (capítulo 15), há dois jeitos:

**Jeito 1: escrever NULL** no lugar do valor, **sem aspas**:

```
INSERT INTO leitores (carteirinha, nome, data_nascimento, rua, numero, bairro)
VALUES (4, 'Rosa Lima', NULL, NULL, NULL, 'Centro');
```

**Jeito 2: deixar a coluna fora das listas.** O que não foi citado fica nulo:

```
INSERT INTO leitores (carteirinha, nome, bairro)
VALUES (4, 'Rosa Lima', 'Centro');
```

Os dois comandos fazem a mesma coisa. Não precisa rodar nenhum agora: a Rosa vai entrar no banco no exercício 1 deste capítulo. (Se rodar os dois, o segundo será recusado, porque a carteirinha 4 já existirá.)

::: {.caixa .pegadinha}
**⚠️ Pegadinha: 'NULL' com aspas**

`'NULL'` com aspas **não é vazio**: é a palavra NULL escrita como texto, quatro letrinhas. O vazio é **NULL sem aspas**.
:::

## 23.5 A ordem de chegada

Lembra da ordem da obra (capítulo 22)? Com os dados é igual: **primeiro quem não aponta para ninguém**. Um livro só pode entrar se a editora dele **já estiver lá**, senão a setinha aponta para o nada.

A ordem segura para a Vira-Página é:

1. editoras, autores, leitores, voluntarios (não apontam para ninguém);
2. livros (aponta para editoras);
3. autorias (aponta para livros e autores) e telefones (aponta para leitores);
4. emprestimos (aponta para livros, leitores e voluntarios).

## 23.6 A Dona Íntegra na porta: as recusas

Agora a parte mais divertida. Tente guardar dados **errados** de propósito e veja a Dona Íntegra trabalhar. As mensagens vêm em inglês; a tabela abaixo traduz. (No Fiddle, elas aparecem com algumas palavras a mais, como o número da linha em que o erro aconteceu.)

| **Tentativa** | **Mensagem** | **Tradução e motivo** |
| --- | --- | --- |
| Guardar um leitor com a carteirinha 1, que já existe | `UNIQUE constraint failed: leitores.carteirinha` | "Regra de valor único violada": a chave primária não pode repetir |
| Guardar um leitor sem nome | `NOT NULL constraint failed: leitores.nome` | "Regra de não nulo violada": o nome é obrigatório |
| Guardar um livro do ano 1200 | `CHECK constraint failed: ano > 1400` | "Regra de conferência violada": o ano não passou na condição |
| Guardar um livro de uma editora que não existe | `FOREIGN KEY constraint failed` | "Regra de chave estrangeira violada": a setinha apontaria para o nada |
| Guardar um empréstimo com devolução antes da saída | `CHECK constraint failed: data_prevista >= data_saida` | A condição das datas não foi cumprida |

::: {.caixa .guarde}
**💡 Guarde isto: erro é proteção**

Quando o banco recusa um dado, ele **não está quebrado**: ele está **funcionando**. Cada mensagem de erro é uma regra que você mesma escreveu no CREATE TABLE sendo cumprida. A palavra **constraint** quer dizer "restrição", "regra". **Failed** quer dizer "falhou": o dado falhou no teste da regra.
:::

::: {.fala .integra}
Recusei. Com muito orgulho. Era um leitor sem nome. Quem empresta livro para ninguém?
:::

::: {.fala .dado}
Ela até parece mais feliz quando recusa.
:::

### O que fazer quando aparece um erro

1. **Leia o nome da regra** na mensagem: UNIQUE, NOT NULL, CHECK ou FOREIGN KEY.
2. **Leia a coluna** que vem depois dos dois-pontos (quando vem).
3. **Volte ao seu comando** e confira aquele valor.

Na Parte 4 inteira, quase todo erro é um destes quatro, ou um errinho de digitação (vírgula, aspas, ponto e vírgula).

## 23.7 Todos os dados da Vira-Página

Cole tudo no Fiddle, **depois** das tabelas do capítulo 22:

```
INSERT INTO editoras (cnpj, nome, cidade) VALUES
  ('11.111.111/0001-11', 'Editora Exemplo', 'São Paulo'),
  ('22.222.222/0001-22', 'Editora Horizonte', 'Vitória'),
  ('33.333.333/0001-33', 'Editora Aurora', 'Rio de Janeiro');

INSERT INTO autores (codigo, nome, nacionalidade) VALUES
  (77, 'Machado de Assis', 'Brasil'),
  (78, 'Aluísio Azevedo', 'Brasil'),
  (90, 'Rosa Lima', 'Brasil'),
  (91, 'Bruno Lima', 'Brasil');

INSERT INTO leitores (carteirinha, nome, data_nascimento, rua, numero, bairro) VALUES
  (1, 'Ana Souza', '1990-03-15', 'Rua das Flores', '10', 'Vila Nova'),
  (2, 'Pedro Alves', '1985-07-02', 'Rua do Sol', '45', 'Centro'),
  (3, 'Carla Dias', '2012-11-20', 'Rua das Flores', '88', 'Vila Nova');

INSERT INTO voluntarios (codigo, nome, telefone) VALUES
  (5, 'Bruno Lima', '(27) 96666-0005'),
  (6, 'Lúcia Prado', '(27) 95555-0006');

INSERT INTO livros (codigo, titulo, ano, cnpj_editora) VALUES
  (1024, 'Dom Casmurro', 2019, '11.111.111/0001-11'),
  (1025, 'Dom Casmurro', 2019, '11.111.111/0001-11'),
  (2001, 'O Cortiço', 2015, '22.222.222/0001-22'),
  (3001, 'Contos da Vila', 2022, '22.222.222/0001-22');

INSERT INTO autorias (codigo_livro, codigo_autor) VALUES
  (1024, 77), (1025, 77), (2001, 78), (3001, 90), (3001, 91);

INSERT INTO telefones (carteirinha, telefone) VALUES
  (1, '(27) 99999-0001'),
  (1, '(27) 3333-0001'),
  (2, '(27) 98888-0002'),
  (3, '(27) 97777-0003');

INSERT INTO emprestimos (numero, codigo_livro, carteirinha, codigo_voluntario, data_saida, data_prevista, data_devolucao) VALUES
  (1, 1024, 1, 5, '2026-03-03', '2026-03-17', '2026-03-15'),
  (2, 2001, 1, 5, '2026-04-15', '2026-04-29', NULL),
  (3, 1024, 2, 6, '2026-05-20', '2026-06-03', '2026-06-01'),
  (4, 3001, 3, 6, '2026-05-22', '2026-06-05', NULL),
  (5, 1024, 1, 5, '2026-10-01', '2026-10-15', NULL);
```

Repare nos **dois Dom Casmurros** (1024 e 1025): mesmo título, mesmo ano, mesma editora, códigos diferentes. São os gêmeos do capítulo 11. E repare no **Bruno Lima**, que é autor (código 91, na tabela autores) e também voluntário (código 5, na tabela voluntarios): para o banco, são duas linhas em tabelas diferentes, sem confusão nenhuma.

## 23.8 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: texto sem aspas**

`VALUES (5, Bruno Lima, ...)` dá erro: sem aspas, o banco acha que **Bruno** é o nome de uma coluna. Texto, sempre entre aspas simples.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: apóstrofo dentro do texto**

Como guardar "Joana D'Arc", se a aspa simples fecha o texto? Escreva a aspa **duas vezes**: `'Joana D''Arc'`. O banco entende como uma aspa só.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: data no formato brasileiro**

`'15/03/1990'` é aceito (é texto), mas estraga todas as comparações e ordenações: "15/03/1990" viria depois de "02/07/1985" por causa do 1 e do 0. Sempre **'1990-03-15'** (capítulo 15).
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: contar colunas e valores diferentes**

Três colunas na primeira lista e dois valores na segunda: erro. As duas listas precisam ter **o mesmo tamanho**.
:::

## 23.9 Exercícios

### Exercício 1 (resolvido: só acompanhe)

Guardar a leitora **Rosa Lima**, carteirinha 4, bairro Centro, sem data de nascimento nem endereço, com o telefone (27) 94444-0004.

```
INSERT INTO leitores (carteirinha, nome, bairro) VALUES (4, 'Rosa Lima', 'Centro');
INSERT INTO telefones (carteirinha, telefone) VALUES (4, '(27) 94444-0004');
```

Primeiro a leitora, depois o telefone, porque o telefone aponta para ela.

### Exercício 2 (meio resolvido: complete)

Guardar o voluntário **Caio Reis**, código 7, telefone (27) 93333-0007.

```
INSERT INTO ________ (codigo, nome, telefone) ________ (7, ________, '(27) 93333-0007');
```

### Exercício 3 (sozinho)

A biblioteca recebeu o livro **Poemas do Bairro**, código 4001, de 2024, da Editora Aurora, escrito por um autor novo: **Davi Nunes**, código 92, brasileiro. Escreva os três INSERT, na ordem certa.

### Exercício 4 (o que a Dona Íntegra responde?)

Diga se cada comando é aceito ou recusado e, se recusado, qual regra falha:

a) `INSERT INTO livros (codigo, titulo, ano, cnpj_editora) VALUES (5001, 'Atlas', 2020, '44.444.444/0001-44');`

b) `INSERT INTO autorias (codigo_livro, codigo_autor) VALUES (1024, 77);`

c) `INSERT INTO voluntarios (codigo, nome) VALUES (8, 'Lia Souza');`

d) `INSERT INTO leitores (carteirinha, bairro) VALUES (9, 'Centro');`

### Exercício 5 (caça ao erro)

`INSERT INTO leitores (carteirinha, nome, bairro) VALUES (5, Joana Dias, 'Centro')`

Encontre os dois erros.

## 23.10 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Confira com `SELECT * FROM leitores;`: a Rosa aparece com as colunas que não foram citadas vazias.

**Exercício 2:** `INSERT INTO voluntarios (codigo, nome, telefone) VALUES (7, 'Caio Reis', '(27) 93333-0007');`

**Exercício 3:**

```
INSERT INTO autores (codigo, nome, nacionalidade) VALUES (92, 'Davi Nunes', 'Brasil');
INSERT INTO livros (codigo, titulo, ano, cnpj_editora) VALUES (4001, 'Poemas do Bairro', 2024, '33.333.333/0001-33');
INSERT INTO autorias (codigo_livro, codigo_autor) VALUES (4001, 92);
```

O autor e o livro podem vir em qualquer ordem entre si (nenhum aponta para o outro); a autoria vem por último.

**Exercício 4:** a) **Recusado**: FOREIGN KEY (a editora 44.444.444/0001-44 não existe). b) **Recusado**: UNIQUE (o par 1024-77 já existe; é a chave primária de autorias). c) **Aceito**: o telefone do voluntário pode ficar nulo. d) **Recusado**: NOT NULL (falta o nome).

**Exercício 5:** 1) **Joana Dias** está sem aspas: `'Joana Dias'`. 2) Falta o **ponto e vírgula** no fim.
:::

## O que você aprendeu

- **INSERT INTO tabela (colunas) VALUES (valores);** guarda uma linha nova. As duas listas casam na ordem.
- Dá para guardar **várias linhas** num comando, separadas por vírgula.
- O vazio é **NULL sem aspas**, ou a coluna fora da lista.
- **Ordem de chegada:** primeiro quem não aponta para ninguém.
- As recusas da Dona Íntegra: **UNIQUE**, **NOT NULL**, **CHECK** e **FOREIGN KEY**. Erro é proteção.
- Texto entre aspas simples; apóstrofo dentro do texto se escreve com duas aspas ( '' ).

## No próximo capítulo

A casa está mobiliada. Agora vem a parte que dá sentido a tudo: **perguntar**. Quem mora na Vila Nova? Quais livros estão fora? Quem está atrasado? No **Capítulo 24: Fazer perguntas ao banco**, você vai dominar o **SELECT**, o comando mais usado de todo o SQL, e vai aprender a juntar tabelas para ver o nome do leitor ao lado do título do livro.

## Para saber mais

- **SQLITE.** *INSERT*. A documentação oficial do comando, inclusive a forma com várias linhas. [Ler a documentação](https://www.sqlite.org/lang_insert.html) (em inglês).
- **SQLITE.** *SQL As Understood By SQLite: literal values*. Explica as aspas simples e como escrever um apóstrofo dentro do texto. [Ler a documentação](https://www.sqlite.org/lang_expr.html#literal_values_constants_) (em inglês).
