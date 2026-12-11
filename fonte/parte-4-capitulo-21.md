---
titulo: Onde rodar, sem instalar nada
parte: Parte 4 · O banco ganha vida
numero: Capítulo 21
arquivo: capitulo-21.html
anterior: capitulo-20.html|A biblioteca traduzida
proximo: capitulo-22.html|Criar as tabelas
---

Chegou a obra. O croqui (Parte 2) virou planta (Parte 3), e agora a planta vai virar **um banco de dados de verdade**, funcionando no computador. Para isso, você vai conversar com a Dona Íntegra na língua dela, o **SQL**, que você espiou no capítulo 4.

E a melhor notícia: **não precisa instalar nada**. Basta um navegador.

::: {.fala .integra}
Finalmente alguém vai falar comigo direito. Sem retângulos, sem losangos. Só frases claras e com ponto e vírgula no fim.
:::

::: {.fala .dado}
Ponto e vírgula? Eu nunca sei onde se põe isso nem em português!
:::

::: {.fala .integra}
Aqui é fácil: sempre no fim de cada pedido. Sempre.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **4 palavras novas**: comando, SQL, SQLite e comentário. E vai rodar o seu primeiro comando de verdade.
:::

## 21.1 A língua da Dona Íntegra

::: {.caixa .palavra}
**📖 Palavra nova: SQL**

**SQL** é a língua usada para **conversar com bancos de dados relacionais**: criar tabelas, guardar dados, fazer perguntas e corrigir o que estiver errado. Fala-se "ésse-quê-éle" ou, à moda americana, "síquel".

O nome vem do inglês ***Structured Query Language***: "linguagem estruturada de consultas".
:::

O SQL nasceu na IBM, no começo dos anos 1970, pelas mãos de **Donald Chamberlin** e **Raymond Boyce**, colegas do Codd do capítulo 6. Eles queriam uma língua que parecesse inglês, para que qualquer pessoa conseguisse fazer perguntas ao banco sem precisar ser programadora. A primeira versão, de 1974, se chamava **SEQUEL**; depois, o nome encurtou para SQL. Desde 1986, o SQL é um **padrão oficial**, mantido hoje pela ISO (a organização internacional de normas): por isso, quem aprende SQL num banco consegue usar, com poucas adaptações, quase todos os outros.

::: {.caixa .palavra}
**📖 Palavra nova: comando**

**Comando** é **um pedido completo** feito ao banco, em SQL. Ele sempre termina com **ponto e vírgula** ( ; ).

Exemplo: `SELECT * FROM emprestimos WHERE carteirinha = 1;` é um comando.
:::

### Como vamos ler cada comando

Você já conhece o método do capítulo 4. Ele vale para **todo comando novo** desta parte, sempre em três passos:

1. **Palavra por palavra:** uma tabela com cada pedacinho do comando (inclusive a pontuação), a tradução literal e a função.
2. **A frase inteira, ao pé da letra:** o comando "traduzido" na mesma ordem, com as palavras do SQL em MAIÚSCULAS.
3. **Em português do dia a dia:** o que o comando quer dizer, numa frase comum.

Nas tabelas palavra por palavra, os nomes que **nós** escolhemos aparecem marcados: **(tabela)**, **(coluna)** ou **(valor)**. Tudo o que não está marcado é palavra do SQL, que nunca muda.

::: {.fala .dado}
Tradução palavra por palavra! Finalmente uma aula feita para o meu cérebro.
:::

## 21.2 O programa: SQLite

::: {.caixa .palavra}
**📖 Palavra nova: SQLite**

**SQLite** é um **SGBD** (o "programa que é a Dona Íntegra", do capítulo 4) pequeno, gratuito e de domínio público. Ele guarda o banco inteiro num arquivo só e não precisa de servidor. Você viu nos capítulos 4 e 7 que ele está dentro de bilhões de aparelhos, inclusive, muito provavelmente, no seu celular.
:::

Escolhemos o SQLite por três motivos: é gratuito, fala SQL padrão e tem uma versão oficial que **roda dentro do navegador**, sem instalar nada.

## 21.3 O lugar: SQLite Fiddle

O próprio projeto SQLite mantém uma página chamada **SQLite Fiddle** ("fiddle" é algo como "mexer, brincar com"): [sqlite.org/fiddle](https://sqlite.org/fiddle). Ela é uma aplicação que roda, no navegador, o mesmo programa de linha de comando do SQLite, e funciona como ele.

**Como usar:**

1. Abra [sqlite.org/fiddle](https://sqlite.org/fiddle) num **computador** (veja o aviso abaixo).
2. Você vai ver duas áreas: uma para **escrever** os comandos (em cima) e outra onde aparecem as **respostas** (embaixo).
3. Escreva o comando na área de cima.
4. Clique no botão **Run** ("executar", em inglês).
5. Leia a resposta embaixo.

::: {.caixa .pegadinha}
**⚠️ Dois avisos importantes**

**Use um computador.** O SQLite Fiddle não foi pensado para celular. Os próprios participantes do fórum do SQLite relatam que, em alguns celulares, a página abre, mas os botões não funcionam.

**O banco some quando você fecha a página.** O banco do Fiddle fica só na memória, a não ser que você use uma opção de armazenamento permanente. Por isso, **guarde os seus comandos num arquivo de texto** (no Bloco de Notas, por exemplo). Para recomeçar, é só colar tudo de novo e clicar em Run. No capítulo 26, você vai receber o arquivo completo da Vira-Página, pronto para colar.
:::

## 21.4 Três linhas que vão em todo começo

Antes de qualquer coisa, cole estas três linhas e clique em Run:

```
.mode box
PRAGMA foreign_keys = ON;
SELECT 'Olá, Vira-Página!';
```

**Linha 1: `.mode box`.** Esta linha **não é SQL**: é um pedido ao programa (repare que ela começa com ponto e não termina com ponto e vírgula). Ela diz: "mostre as respostas desenhadas em caixinhas", como tabelas. Fica muito mais fácil de ler.

**Linha 2: `PRAGMA foreign_keys = ON;`.** Lembra da integridade referencial (capítulo 16), a regra que impede setinha apontando para o nada? No SQLite, essa conferência vem desligada de fábrica, por compatibilidade com versões antigas. Ela precisa ser ligada a cada conexão, com o comando PRAGMA foreign_keys = ON; Sem esta linha, a Dona Íntegra fica de folga e deixa passar setinhas para o nada.

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `PRAGMA` | (ajuste) | Palavra do SQLite para mudar uma configuração |
| `foreign_keys` | chaves estrangeiras | O nome da configuração |
| `=` | IGUAL A | Aqui quer dizer "passa a ser" |
| `ON` | LIGADO | O novo valor |
| `;` | (ponto final) | Fim do comando |

Frase literal: AJUSTE chaves estrangeiras IGUAL A LIGADO.

Em português do dia a dia: **Dona Íntegra, comece a conferir as setinhas.**

**Linha 3: o primeiro SELECT.** É o seu "alô" para o banco.

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | SELECIONE | Ordem para mostrar algo |
| `'Olá, Vira-Página!'` | (valor) | Um texto; as **aspas simples** dizem "isto é texto" |
| `;` | (ponto final) | Fim do comando |

Frase literal: SELECIONE 'Olá, Vira-Página!'.

Em português do dia a dia: **mostre este texto.**

Resposta:

| **'Olá, Vira-Página!'** |
| --- |
| Olá, Vira-Página! |

::: {.fala .integra}
Olá. Muito prazer. Agora, sim, estamos conversando.
:::

::: {.caixa .guarde}
**💡 Guarde isto: as aspas**

No SQL, **texto vai entre aspas simples**: 'Vila Nova', 'Ana Souza'. **Número vai sem aspas**: 1, 2019. Nomes de tabelas e colunas também vão **sem aspas**.
:::

## 21.5 Comentários: bilhetinhos que o banco ignora

::: {.caixa .palavra}
**📖 Palavra nova: comentário**

**Comentário** é um **bilhete para gente**, escrito no meio dos comandos, que o banco **ignora**. No SQL, ele começa com **dois tracinhos** ( `--` ) e vai até o fim da linha.
:::

```
-- Isto é um comentário. O banco não lê.
SELECT 'Olá de novo!'; -- comentário no fim da linha também vale
```

Use comentários à vontade para explicar o que cada comando faz. A pessoa que mais vai agradecer é você mesma, daqui a um mês.

## 21.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: esquecer o ponto e vírgula**

Sem ele, o banco acha que o comando ainda não acabou e fica esperando o resto. Se nada acontece quando você clica em Run, procure o ponto e vírgula que falta.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: aspas curvas**

Editores de texto como o Word trocam as aspas retas ( ' ) por aspas curvas ( ‘ ’ ), e o SQL não entende as curvas. Escreva os comandos no Bloco de Notas ou direto no Fiddle.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: esquecer o PRAGMA**

Sem `PRAGMA foreign_keys = ON;`, o SQLite aceita, sem reclamar, um empréstimo para um leitor que não existe. Ele vai na primeira linha. Sempre.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: maiúsculas e minúsculas**

As palavras do SQL funcionam tanto em maiúsculas quanto em minúsculas (`select` funciona igual a `SELECT`). Nesta apostila, escrevemos **as palavras do SQL em MAIÚSCULAS** e **os nossos nomes em minúsculas**, só para os olhos separarem uma coisa da outra.
:::

## 21.7 Exercícios

### Exercício 1 (resolvido: só acompanhe)

Comando: `SELECT 'Dado', 'Losângelo', 'Dona Íntegra';`

Leitura literal: SELECIONE 'Dado', 'Losângelo', 'Dona Íntegra'. Em português: mostre estes três textos. Resposta: uma linha com três colunas, uma para cada nome. A vírgula separa as coisas que se quer mostrar.

### Exercício 2 (meio resolvido: complete)

Comando: `SELECT 2 + 2;`

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | ________ | Ordem para mostrar algo |
| `2 + 2` | (valor) | Uma conta; sem aspas, porque é ________ |
| `;` | ________ | ________ |

Rode no Fiddle. Qual é a resposta?

### Exercício 3 (sozinho)

Rode estes dois comandos e explique por que as respostas são diferentes: `SELECT 2 + 2;` e `SELECT '2 + 2';`

### Exercício 4 (caça ao erro)

O Dado tentou: `SELECT ‘Olá’` e nada funcionou. Encontre os dois erros.

## 21.8 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que cada nome tem aspas simples próprias.

**Exercício 2:** SELECIONE; sem aspas porque é **número** (uma conta); (ponto final), fim do comando. Resposta: **4**.

**Exercício 3:** sem aspas, `2 + 2` é uma **conta**: o banco calcula e mostra **4**. Com aspas, `'2 + 2'` é **texto**: o banco mostra exatamente o que está escrito, "2 + 2". As aspas mudam tudo.

**Exercício 4:** 1) As aspas são **curvas** ( ‘ ’ ): troque por aspas retas ( ' ). 2) Falta o **ponto e vírgula** no fim.
:::

## O que você aprendeu

- **SQL** é a língua dos bancos relacionais, criada na IBM nos anos 1970 (primeiro como SEQUEL) e padronizada desde 1986.
- **Comando** é um pedido completo, sempre terminado em **ponto e vírgula**.
- **SQLite** é o SGBD gratuito que vamos usar, no navegador, pelo **SQLite Fiddle** ([sqlite.org/fiddle](https://sqlite.org/fiddle)), de preferência num computador.
- Toda sessão começa com `.mode box` e **`PRAGMA foreign_keys = ON;`** (que liga a conferência das setinhas).
- **Texto entre aspas simples; número sem aspas.**
- **Comentário** começa com `--` e o banco ignora.

## No próximo capítulo

O Fiddle está aberto e a Dona Íntegra está acordada. No **Capítulo 22: Criar as tabelas**, a planta do capítulo 20 vai virar oito tabelas de verdade, com chaves, setinhas e regras, usando o comando **CREATE TABLE**.

## Para saber mais

- **SQLITE.** *SQLite Fiddle*. A página oficial para rodar o SQLite no navegador. [Abrir o Fiddle](https://sqlite.org/fiddle) (em inglês).
- **SQLITE.** *SQLite Foreign Key Support*. Explica que a conferência das chaves estrangeiras vem desligada e como ligá-la. [Ler a documentação](https://www.sqlite.org/foreignkeys.html) (em inglês).
- **CHAMBERLIN, Donald D.; BOYCE, Raymond F.** SEQUEL: a structured English query language. In: *Proceedings of the 1974 ACM SIGFIDET Workshop on Data Description, Access and Control*. Ann Arbor: ACM, 1974. p. 249-264. O artigo que apresentou a língua que viria a ser o SQL.
- **INTERNATIONAL ORGANIZATION FOR STANDARDIZATION.** *ISO/IEC 9075: Information technology, Database languages SQL*. É a norma internacional que define o SQL.
