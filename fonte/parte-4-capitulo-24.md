---
titulo: Fazer perguntas ao banco
parte: Parte 4 · O banco ganha vida
numero: Capítulo 24
arquivo: capitulo-24.html
anterior: capitulo-23.html|Guardar dados
proximo: capitulo-25.html|Trocar, apagar e o perigo do filtro esquecido
---

Lembra do capítulo 1? Dado só vira **informação** quando alguém pergunta alguma coisa e ele responde. Um banco cheio de dados que ninguém consulta é um armário trancado. Este capítulo entrega a chave do armário: o comando **SELECT**, o mais usado de todo o SQL.

Você já viu o SELECT no capítulo 4 e no capítulo 21. Agora ele vai mostrar tudo o que sabe fazer: escolher colunas, filtrar linhas, pôr em ordem, contar e, o mais impressionante, **juntar tabelas**.

::: {.fala .dado}
Pergunta número um: quantos anos eu tenho?
:::

::: {.fala .integra}
Você não está no banco, Dado. Você é um dado solto. Faça uma pergunta sobre a biblioteca.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer o comando **SELECT** por inteiro, com as suas partes: **FROM**, **WHERE**, **AND**, **OR**, **LIKE**, **IS NULL**, **ORDER BY**, **COUNT**, **GROUP BY**, **AS** e **JOIN**. Parece muito, mas cada parte responde a um tipo de pergunta, e elas sempre aparecem **na mesma ordem**.

As respostas mostradas aqui são as do banco do capítulo 23. Se você guardou dados a mais nos exercícios (como a Rosa), eles também vão aparecer.
:::

## 24.1 Mostrar tudo

```
SELECT * FROM leitores;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | SELECIONE | Ordem para buscar e mostrar |
| `*` | (tudo) | Todas as colunas |
| `FROM` | DE | De qual tabela |
| `leitores` | (tabela) | A tabela de leitores |
| `;` | (ponto final) | Fim do comando |

Frase literal: SELECIONE tudo DE leitores. Em português: **mostre todos os leitores, com todas as informações.**

| **carteirinha** | **nome** | **data_nascimento** | **rua** | **numero** | **bairro** |
| --- | --- | --- | --- | --- | --- |
| 1 | Ana Souza | 1990-03-15 | Rua das Flores | 10 | Vila Nova |
| 2 | Pedro Alves | 1985-07-02 | Rua do Sol | 45 | Centro |
| 3 | Carla Dias | 2012-11-20 | Rua das Flores | 88 | Vila Nova |

## 24.2 Escolher as colunas

Nem sempre se quer tudo. No lugar do asterisco, escreva **só as colunas** que interessam, separadas por vírgula:

```
SELECT nome, bairro FROM leitores;
```

Frase literal: SELECIONE nome, bairro DE leitores. Em português: **mostre o nome e o bairro de cada leitor.**

| **nome** | **bairro** |
| --- | --- |
| Ana Souza | Vila Nova |
| Pedro Alves | Centro |
| Carla Dias | Vila Nova |

## 24.3 Filtrar as linhas: WHERE

O **WHERE** é a peneira: só passam as linhas que cumprem a condição.

```
SELECT nome FROM leitores WHERE bairro = 'Vila Nova';
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | SELECIONE | Ordem para mostrar |
| `nome` | (coluna) | Só a coluna nome |
| `FROM` | DE | De qual tabela |
| `leitores` | (tabela) | A tabela de leitores |
| `WHERE` | ONDE | "Somente nas linhas em que" |
| `bairro` | (coluna) | A coluna que será conferida |
| `=` | IGUAL A | Comparação |
| `'Vila Nova'` | (valor) | O valor procurado, entre aspas porque é texto |
| `;` | (ponto final) | Fim do comando |

Frase literal: SELECIONE nome DE leitores ONDE bairro é IGUAL A 'Vila Nova'. Em português: **quem mora na Vila Nova?**

| **nome** |
| --- |
| Ana Souza |
| Carla Dias |

::: {.caixa .guarde}
**💡 Guarde isto: SELECT escolhe colunas, WHERE escolhe linhas**

Pense na tabela como uma folha quadriculada. O **SELECT** recorta as **colunas** (em pé). O **WHERE** recorta as **linhas** (deitadas). A resposta é o pedacinho que sobra.
:::

### Comparar números e datas

As comparações do capítulo 22 (`>`, `<`, `>=`, `<=`, `<>`) funcionam aqui:

```
SELECT titulo, ano FROM livros WHERE ano >= 2019;
```

Em português: **quais livros são de 2019 em diante?** Resposta: Dom Casmurro (2019), Dom Casmurro (2019) e Contos da Vila (2022). Os gêmeos aparecem duas vezes, porque são duas linhas.

### Duas condições: AND e OR

- **AND** ("e"): as **duas** condições precisam ser verdadeiras.
- **OR** ("ou"): basta **uma** ser verdadeira.

```
SELECT nome FROM leitores WHERE bairro = 'Vila Nova' AND data_nascimento < '2000-01-01';
```

Frase literal: SELECIONE nome DE leitores ONDE bairro IGUAL A 'Vila Nova' E data_nascimento MENOR QUE '2000-01-01'. Em português: **quem mora na Vila Nova e nasceu antes de 2000?** Resposta: só a **Ana Souza**. A Carla mora na Vila Nova, mas nasceu em 2012.

### Procurar um pedaço do texto: LIKE

Para procurar quem tem "Dias" em qualquer parte do nome:

```
SELECT nome FROM leitores WHERE nome LIKE '%Dias%';
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `LIKE` | PARECIDO COM | Compara com um "molde" de texto |
| `'%Dias%'` | (molde) | O **%** quer dizer "qualquer coisa, ou nada": qualquer coisa antes, "Dias", qualquer coisa depois |

Em português: **quem tem "Dias" no nome?** Resposta: **Carla Dias**. Com `'A%'`, a pergunta seria "quem tem o nome começando com A?".

### Procurar o vazio: IS NULL

Quais empréstimos ainda estão abertos (o livro não voltou)? São os que têm a **data_devolucao vazia**:

```
SELECT numero, codigo_livro FROM emprestimos WHERE data_devolucao IS NULL ORDER BY numero;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `IS NULL` | É NULO | Confere se a célula está vazia |

Resposta: os empréstimos **2** (livro 2001), **4** (livro 3001) e **5** (livro 1024). (O `ORDER BY numero` no fim só põe em ordem; está explicado logo abaixo.)

::: {.caixa .pegadinha}
**⚠️ Pegadinha: = NULL não funciona**

`WHERE data_devolucao = NULL` **não traz nada**, nem dá erro. Como nulo quer dizer "não sabemos", o banco não consegue dizer se uma coisa é "igual a não sabemos". Para o vazio, use sempre **IS NULL** (é nulo) ou **IS NOT NULL** (não é nulo).
:::

## 24.4 Pôr em ordem: ORDER BY

```
SELECT nome, data_nascimento FROM leitores ORDER BY data_nascimento;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `ORDER BY` | ORDENE POR | Põe as linhas da resposta em ordem |
| `data_nascimento` | (coluna) | Qual coluna decide a ordem |

Em português: **mostre os leitores do mais velho para o mais novo.**

| **nome** | **data_nascimento** |
| --- | --- |
| Pedro Alves | 1985-07-02 |
| Ana Souza | 1990-03-15 |
| Carla Dias | 2012-11-20 |

Funcionou porque as datas estão no formato ano-mês-dia (capítulo 15). Para a ordem **ao contrário** (do maior para o menor), acrescente **DESC** (de *descending*, "descendo"): `ORDER BY data_nascimento DESC`.

## 24.5 Contar: COUNT e GROUP BY

**Quantos livros a biblioteca tem?**

```
SELECT COUNT(*) FROM livros;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `COUNT(*)` | CONTE (tudo) | Conta quantas linhas há |

Resposta: **4**. (Os dois Dom Casmurros contam como dois: são dois exemplares.)

**Quantos leitores há em cada bairro?** Aqui é preciso **agrupar** antes de contar:

```
SELECT bairro, COUNT(*) AS quantidade FROM leitores GROUP BY bairro;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | SELECIONE | Ordem para mostrar |
| `bairro,` | (coluna) | O bairro |
| `COUNT(*)` | CONTE (tudo) | A contagem de linhas |
| `AS` | COMO | Dá um apelido para a coluna da resposta |
| `quantidade` | (apelido) | O apelido escolhido por nós |
| `FROM leitores` | DE leitores | De qual tabela |
| `GROUP BY` | AGRUPE POR | Junta as linhas que têm o mesmo valor |
| `bairro` | (coluna) | Qual coluna define os grupos |
| `;` | (ponto final) | Fim do comando |

Frase literal: SELECIONE bairro, CONTE(tudo) COMO quantidade DE leitores AGRUPE POR bairro. Em português: **separe os leitores em montinhos por bairro e diga quantos há em cada montinho.**

| **bairro** | **quantidade** |
| --- | --- |
| Centro | 1 |
| Vila Nova | 2 |

::: {.fala .integra}
Montinhos. Eu adoro montinhos bem contados.
:::

## 24.6 Juntar tabelas: JOIN

Agora o grande momento. A tabela **livros** só tem o **CNPJ** da editora, a setinha (capítulo 16). Mas, ao mostrar, a gente quer ver o **nome** da editora. É preciso **seguir a setinha**: juntar cada livro com a editora para a qual ele aponta.

```
SELECT livros.titulo, editoras.nome
FROM livros
JOIN editoras ON livros.cnpj_editora = editoras.cnpj;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | SELECIONE | Ordem para mostrar |
| `livros.titulo` | (tabela.coluna) | A coluna titulo **da tabela livros**; o ponto quer dizer "de" |
| `,` | (vírgula) | Separa as colunas |
| `editoras.nome` | (tabela.coluna) | A coluna nome **da tabela editoras** |
| `FROM` | DE | De qual tabela começar |
| `livros` | (tabela) | Começa pelos livros |
| `JOIN` | JUNTE COM | Junta outra tabela |
| `editoras` | (tabela) | A tabela que será juntada |
| `ON` | QUANDO | A condição para juntar |
| `livros.cnpj_editora` | (tabela.coluna) | A setinha, no livro |
| `=` | IGUAL A | Comparação |
| `editoras.cnpj` | (tabela.coluna) | A chave primária, na editora |
| `;` | (ponto final) | Fim do comando |

Frase literal: SELECIONE livros.titulo, editoras.nome DE livros JUNTE COM editoras QUANDO livros.cnpj_editora IGUAL A editoras.cnpj.

Em português: **para cada livro, siga a setinha até a editora e mostre o título do livro e o nome da editora.**

| **titulo** | **nome** |
| --- | --- |
| Dom Casmurro | Editora Exemplo |
| Dom Casmurro | Editora Exemplo |
| O Cortiço | Editora Horizonte |
| Contos da Vila | Editora Horizonte |

::: {.caixa .guarde}
**💡 Guarde isto: a condição do JOIN é sempre a setinha**

O **ON** quase sempre tem a mesma forma: **a chave estrangeira de uma tabela = a chave primária da outra**. Olhe a planta do capítulo 20, siga a seta, e você saberá o que escrever.

E o **ponto** em `livros.titulo` quer dizer "a coluna titulo **da tabela** livros". Ele é necessário quando duas tabelas têm colunas com o mesmo nome (livros e editoras não têm, mas leitores e voluntarios têm, as duas, uma coluna **nome**).
:::

::: {.fala .losangelo}
O JOIN! Ele refaz o casamento na hora de mostrar! A setinha guardou, o JOIN reúne a família!
:::

::: {.fala .integra}
Exatamente. Guardar separado, mostrar junto. Lembra do capítulo 19?
:::

### Juntar três tabelas

**Quem está com qual livro agora?** Os empréstimos abertos só têm números (carteirinha e código do livro). Para ver os nomes, é preciso seguir **duas** setinhas: uma até leitores e outra até livros.

```
SELECT leitores.nome, livros.titulo, emprestimos.data_saida
FROM emprestimos
JOIN leitores ON emprestimos.carteirinha = leitores.carteirinha
JOIN livros ON emprestimos.codigo_livro = livros.codigo
WHERE emprestimos.data_devolucao IS NULL
ORDER BY emprestimos.data_saida;
```

Leia por partes, na ordem em que o banco pensa:

1. **FROM emprestimos:** comece pelos empréstimos.
2. **JOIN leitores ON...:** siga a setinha da carteirinha até o leitor.
3. **JOIN livros ON...:** siga a setinha do código até o livro.
4. **WHERE ... IS NULL:** fique só com os que ainda não voltaram.
5. **ORDER BY ...:** ponha em ordem de saída.
6. **SELECT ...:** mostre o nome, o título e a data.

| **nome** | **titulo** | **data_saida** |
| --- | --- | --- |
| Ana Souza | O Cortiço | 2026-04-15 |
| Carla Dias | Contos da Vila | 2026-05-22 |
| Ana Souza | Dom Casmurro | 2026-10-01 |

Em português: **a Ana está com O Cortiço e com um Dom Casmurro; a Carla está com Contos da Vila.**

::: {.fala .dado}
É a mesma tabela do caderno do capítulo 2! Só que agora ninguém escreveu o nome da Ana três vezes!
:::

## 24.7 A ordem das partes

As partes do SELECT sempre aparecem **nesta ordem** (as que não forem usadas, simplesmente não aparecem):

| **Ordem** | **Parte** | **Responde a** |
| --- | --- | --- |
| 1 | `SELECT` | O que mostrar? |
| 2 | `FROM` | De qual tabela? |
| 3 | `JOIN ... ON` | Juntar com qual outra, seguindo qual setinha? |
| 4 | `WHERE` | Só quais linhas? |
| 5 | `GROUP BY` | Agrupar por quê? |
| 6 | `ORDER BY` | Em que ordem? |

## 24.8 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: texto com maiúscula diferente**

`WHERE bairro = 'vila nova'` não acha "Vila Nova": para o `=`, maiúscula e minúscula são letras diferentes. É por isso que o dicionário dizia "bairro, escrito sempre do mesmo jeito" (capítulo 11). (Curiosidade: no SQLite, o `LIKE` não liga para maiúsculas nas letras sem acento.)
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: JOIN sem ON**

Esquecer a condição do JOIN junta **cada** linha de uma tabela com **todas** as linhas da outra: 4 livros com 3 editoras viram 12 linhas, a maioria sem sentido. Todo JOIN precisa do seu ON.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: as partes fora de ordem**

`SELECT nome FROM leitores ORDER BY nome WHERE bairro = 'Centro';` dá erro: o WHERE vem **antes** do ORDER BY. Consulte a tabela da seção 24.7.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: coluna com o mesmo nome em duas tabelas**

`SELECT nome FROM emprestimos JOIN leitores ... JOIN voluntarios ...` dá erro de "nome ambíguo": o banco não sabe se é o nome do leitor ou do voluntário. Escreva `leitores.nome` ou `voluntarios.nome`.
:::

## 24.9 Exercícios

### Exercício 1 (resolvido: só acompanhe)

**Pergunta:** quais livros são da Editora Horizonte?

```
SELECT titulo FROM livros WHERE cnpj_editora = '22.222.222/0001-22';
```

Frase literal: SELECIONE titulo DE livros ONDE cnpj_editora IGUAL A '22.222.222/0001-22'. Resposta: **O Cortiço** e **Contos da Vila**.

### Exercício 2 (meio resolvido: complete)

**Pergunta:** quais são os telefones da Ana (carteirinha 1)?

```
SELECT ________ FROM telefones ________ carteirinha = ________;
```

### Exercício 3 (sozinho, uma tabela)

Escreva e rode o SELECT para cada pergunta:

a) Qual é o nome e o telefone de cada voluntário?

b) Quais livros foram publicados antes de 2020, em ordem de ano?

c) Quantos empréstimos já foram feitos (abertos e fechados)?

d) Quantos empréstimos cada voluntário registrou? (Mostre o código do voluntário e a quantidade.)

### Exercício 4 (juntando tabelas)

a) Mostre o título de cada livro e o nome de cada um dos seus autores (dica: comece por **autorias** e siga as duas setinhas).

b) Mostre o nome de cada leitor e os seus telefones.

c) Mostre, para cada empréstimo, o número, o nome do leitor e o nome do voluntário que registrou.

### Exercício 5 (caça ao erro)

`SELECT nome FROM leitores WHERE bairro = Centro ORDER BY nome`

Encontre os dois erros.

## 24.10 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Na próxima seção você vai saber fazer a mesma pergunta pelo **nome** da editora, com um JOIN.

**Exercício 2:** `SELECT telefone FROM telefones WHERE carteirinha = 1;` Resposta: (27) 99999-0001 e (27) 3333-0001.

**Exercício 3:**

a) `SELECT nome, telefone FROM voluntarios;`

b) `SELECT titulo, ano FROM livros WHERE ano < 2020 ORDER BY ano;` Resposta: O Cortiço (2015), Dom Casmurro (2019), Dom Casmurro (2019).

c) `SELECT COUNT(*) FROM emprestimos;` Resposta: **5**.

d) `SELECT codigo_voluntario, COUNT(*) AS quantidade FROM emprestimos GROUP BY codigo_voluntario;` Resposta: voluntário 5, três empréstimos; voluntário 6, dois.

**Exercício 4:**

a)

```
SELECT livros.titulo, autores.nome
FROM autorias
JOIN livros ON autorias.codigo_livro = livros.codigo
JOIN autores ON autorias.codigo_autor = autores.codigo;
```

Contos da Vila aparece duas vezes, uma para cada autor (Rosa Lima e Bruno Lima).

b)

```
SELECT leitores.nome, telefones.telefone
FROM leitores
JOIN telefones ON leitores.carteirinha = telefones.carteirinha;
```

c)

```
SELECT emprestimos.numero, leitores.nome, voluntarios.nome
FROM emprestimos
JOIN leitores ON emprestimos.carteirinha = leitores.carteirinha
JOIN voluntarios ON emprestimos.codigo_voluntario = voluntarios.codigo;
```

Aqui é obrigatório escrever `leitores.nome` e `voluntarios.nome`: as duas tabelas têm uma coluna nome. Para a resposta ficar clara, você pode dar apelidos: `leitores.nome AS leitor, voluntarios.nome AS voluntario`.

**Exercício 5:** 1) **Centro** sem aspas: o banco acha que é o nome de uma coluna. O certo é `'Centro'`. 2) Falta o **ponto e vírgula**.
:::

## O que você aprendeu

- **SELECT** escolhe as colunas (ou `*` para todas); **FROM** diz a tabela.
- **WHERE** filtra as linhas: `=`, `>`, `<`, **AND**, **OR**, **LIKE** com `%`, **IS NULL**.
- **ORDER BY** põe em ordem (**DESC** para o contrário).
- **COUNT(\*)** conta; **GROUP BY** faz montinhos; **AS** dá apelido.
- **JOIN ... ON** segue a setinha e junta tabelas: chave estrangeira = chave primária.
- A ordem das partes: SELECT, FROM, JOIN, WHERE, GROUP BY, ORDER BY.

## No próximo capítulo

Os dados mudam: a Carla muda de bairro, o livro volta, o leitor pede para sair do cadastro. No **Capítulo 25: Trocar, apagar e o perigo do filtro esquecido**, você vai aprender os comandos **UPDATE** e **DELETE**, e o hábito que separa quem trabalha com banco de dados com tranquilidade de quem perde dados numa tarde.

::: {.fala .integra}
O capítulo do perigo. Eu vou estar muito atenta.
:::

## Para saber mais

- **SQLITE.** *SELECT*. A documentação oficial do comando, com todas as partes vistas aqui. [Ler a documentação](https://www.sqlite.org/lang_select.html) (em inglês).
- **SQLITE.** *SQL Language Expressions*. Explica as comparações, o LIKE com `%` e o IS NULL. [Ler a documentação](https://www.sqlite.org/lang_expr.html) (em inglês).
- **CHAMBERLIN, Donald D.** Early history of SQL. *IEEE Annals of the History of Computing*, v. 34, n. 4, p. 78-82, 2012. Um dos criadores do SQL conta como a língua foi pensada para que perguntas ao banco parecessem frases.
