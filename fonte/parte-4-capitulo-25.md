---
titulo: Trocar, apagar e o perigo do filtro esquecido
parte: Parte 4 · O banco ganha vida
numero: Capítulo 25
arquivo: capitulo-25.html
anterior: capitulo-24.html|Fazer perguntas ao banco
proximo: capitulo-26.html|A biblioteca funcionando
---

A vida da biblioteca não para. A Ana devolve O Cortiço. A Carla se muda para o Centro. O Pedro troca de telefone. Cada uma dessas mudanças precisa chegar ao banco, e para isso existem dois comandos: **UPDATE**, que troca, e **DELETE**, que apaga.

São comandos simples. E são, de longe, os mais perigosos do SQL. Este capítulo ensina os dois e, principalmente, **o hábito** que impede o desastre.

::: {.fala .integra}
Atenção total neste capítulo. Eu já vi bibliotecas inteiras sumirem por causa de uma palavra esquecida.
:::

::: {.fala .dado}
Uma palavra só? Qual?
:::

::: {.fala .integra}
WHERE.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **2 comandos novos**, **UPDATE** (atualize) e **DELETE** (apague), e **3 palavras** da rede de segurança: **BEGIN** (comece), **ROLLBACK** (desfaça) e **COMMIT** (confirme). Elas vêm da **transação** que você conheceu no capítulo 4.
:::

## 25.1 Trocar um valor: UPDATE

A Ana devolveu O Cortiço hoje. O empréstimo número 2 precisa ganhar a data de devolução.

```
UPDATE emprestimos SET data_devolucao = '2026-12-04' WHERE numero = 2;
```

**Passo 1: palavra por palavra**

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `UPDATE` | ATUALIZE | Ordem para trocar valores de linhas que já existem |
| `emprestimos` | (tabela) | Em qual tabela |
| `SET` | DEFINA | Avisa qual coluna vai receber valor novo |
| `data_devolucao` | (coluna) | A coluna que muda |
| `=` | IGUAL A | Aqui quer dizer "passa a ser" |
| `'2026-12-04'` | (valor) | O valor novo |
| `WHERE` | ONDE | "Somente nas linhas em que" |
| `numero` | (coluna) | A coluna que identifica a linha |
| `=` | IGUAL A | Comparação |
| `2` | (valor) | O número do empréstimo |
| `;` | (ponto final) | Fim do comando |

**Passo 2: a frase inteira, ao pé da letra**

> ATUALIZE emprestimos DEFINA data_devolucao IGUAL A '2026-12-04' ONDE numero IGUAL A 2.

**Passo 3: em português do dia a dia**

> No empréstimo número 2, anote que o livro voltou em 4 de dezembro de 2026.

Repare que o `=` aparece **duas vezes**, com dois trabalhos diferentes: depois do **SET**, ele quer dizer "passa a ser"; depois do **WHERE**, ele quer dizer "é igual a?". Leia com calma.

### Trocar mais de uma coluna

A Carla mudou de endereço. Várias colunas mudam de uma vez, separadas por vírgula:

```
UPDATE leitores
SET rua = 'Rua do Sol', numero = '120', bairro = 'Centro'
WHERE carteirinha = 3;
```

Em português: **na ficha da carteirinha 3, troque a rua, o número e o bairro.**

::: {.fala .losangelo}
A Carla se mudou! E o banco nem precisou de caminhão de mudança!
:::

## 25.2 O perigo do filtro esquecido

Agora olhe este comando com muita atenção:

```
UPDATE leitores SET bairro = 'Centro';
```

Frase literal: ATUALIZE leitores DEFINA bairro IGUAL A 'Centro'. **Não tem WHERE.** E, sem WHERE, não há filtro: o banco entende "em **todas** as linhas". A Ana, o Pedro, a Carla, todos os leitores do banco passam a morar no Centro. Num instante. Sem pedir confirmação. Sem mensagem de erro, porque o comando está **gramaticalmente perfeito**.

::: {.caixa .pegadinha}
**⚠️ O perigo do filtro esquecido**

**UPDATE sem WHERE muda todas as linhas. DELETE sem WHERE apaga todas as linhas.**

O banco não pergunta "tem certeza?". Ele obedece. É o erro mais famoso de quem trabalha com banco de dados, e acontece com gente experiente, num dia de pressa.
:::

::: {.fala .dado}
E agora? Como eu descubro onde cada um morava?
:::

::: {.fala .integra}
Se não houver cópia de segurança, não descobre. Por isso a gente aprende o hábito antes do desastre, e não depois.
:::

### O hábito: perguntar antes de mexer

Antes de qualquer UPDATE ou DELETE, faça **um SELECT com o mesmo WHERE**. Ele mostra **exatamente** as linhas que vão ser mexidas.

**1. Pergunte:**

```
SELECT * FROM leitores WHERE carteirinha = 3;
```

**2. Confira:** apareceu só a Carla? Uma linha só? Era essa mesma?

**3. Só então troque**, copiando o **mesmo** WHERE:

```
UPDATE leitores SET bairro = 'Centro' WHERE carteirinha = 3;
```

::: {.caixa .guarde}
**💡 Guarde isto: o hábito em três passos**

1. **SELECT** com o WHERE.
2. **Confira** as linhas que apareceram.
3. **UPDATE ou DELETE** com o **mesmo** WHERE, copiado e colado.

Um truque a mais: escreva **o WHERE primeiro** e o resto do comando depois. Assim, ele nunca é esquecido.
:::

## 25.3 Apagar linhas: DELETE

O Pedro trocou de telefone. O número antigo sai, o novo entra. O novo entra com INSERT (capítulo 23); o antigo sai com DELETE:

```
DELETE FROM telefones WHERE carteirinha = 2 AND telefone = '(27) 98888-0002';
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `DELETE` | APAGUE | Ordem para apagar linhas inteiras |
| `FROM` | DE | De qual tabela |
| `telefones` | (tabela) | A tabela de telefones |
| `WHERE` | ONDE | "Somente nas linhas em que" |
| `carteirinha = 2` | (condição) | A carteirinha é 2 |
| `AND` | E | As duas condições precisam valer |
| `telefone = '(27) 98888-0002'` | (condição) | O telefone é este |
| `;` | (ponto final) | Fim do comando |

Frase literal: APAGUE DE telefones ONDE carteirinha IGUAL A 2 E telefone IGUAL A '(27) 98888-0002'.

Em português: **apague o telefone antigo do Pedro.**

Repare que o DELETE apaga **linhas inteiras**, por isso ele não tem lista de colunas. Para esvaziar **uma célula** só, não se usa DELETE: usa-se UPDATE com NULL (`SET telefone = NULL`).

## 25.4 A Dona Íntegra protege as setinhas

E se alguém tentar apagar a **Ana** do cadastro?

```
DELETE FROM leitores WHERE carteirinha = 1;
```

Resposta: `FOREIGN KEY constraint failed`. **Recusado.** A Ana tem empréstimos e telefones apontando para ela. Se ela sumisse, essas setinhas apontariam para o nada. É a integridade referencial (capítulo 16), trabalhando de verdade.

Para tirar uma leitora do banco, seria preciso, primeiro, apagar (ou passar para outra pessoa) tudo o que aponta para ela. Na prática, muitas bibliotecas **não apagam** leitores antigos: preferem acrescentar uma coluna como **ativo** ("sim" ou "não") e marcar quem saiu. Assim, o histórico de empréstimos continua inteiro.

::: {.fala .integra}
Ninguém sai da minha biblioteca deixando livro para trás.
:::

## 25.5 A rede de segurança: a transação

No capítulo 4, você conheceu a **transação**: um conjunto de mudanças que acontece **inteiro ou não acontece**. Ela também serve como rede de segurança. Funciona assim:

```
BEGIN;
UPDATE leitores SET bairro = 'Centro' WHERE carteirinha = 3;
SELECT * FROM leitores;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `BEGIN` | COMECE | Abre uma transação: as mudanças daqui em diante ficam "a lápis" |

Olhe o resultado do SELECT. Ficou como você queria? Então **confirme**:

```
COMMIT;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `COMMIT` | CONFIRME | Passa as mudanças "a caneta": agora valem |

Deu errado? **Desfaça**, e tudo volta a ser como era antes do BEGIN:

```
ROLLBACK;
```

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `ROLLBACK` | DESFAÇA | Apaga tudo o que foi feito a lápis desde o BEGIN |

::: {.caixa .guarde}
**💡 Guarde isto: lápis e caneta**

**BEGIN** pega o lápis. Tudo o que você fizer depois fica a lápis. **COMMIT** passa a caneta. **ROLLBACK** apaga o lápis.

Com o BEGIN, até o filtro esquecido tem conserto: se você rodar um UPDATE sem WHERE, é só fazer ROLLBACK antes do COMMIT.
:::

::: {.fala .dado}
Eu quero viver a vida inteira com BEGIN na frente.
:::

## 25.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: WHERE pelo nome**

`UPDATE leitores SET bairro = 'Centro' WHERE nome = 'Maria Silva';` Lembra das duas Marias Silva (capítulo 11)? As duas se mudariam. No WHERE de um UPDATE ou DELETE, use a **chave primária**: ela garante uma linha só.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: DELETE para esvaziar uma célula**

`DELETE telefone FROM leitores...` não existe. DELETE apaga a **linha inteira**. Para esvaziar uma célula, `UPDATE ... SET coluna = NULL WHERE ...`.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: esquecer o COMMIT**

Depois de um BEGIN, enquanto não houver COMMIT, as mudanças estão a lápis. Se a página do Fiddle for fechada, elas se perdem. Abriu com BEGIN, feche com COMMIT ou ROLLBACK.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: trocar a chave primária**

`UPDATE leitores SET carteirinha = 10 WHERE carteirinha = 1;` Com empréstimos apontando para a carteirinha 1, a Dona Íntegra recusa: as setinhas ficariam apontando para o nada. Chave primária não se troca (capítulo 16: por isso preferimos chaves que nunca mudam).
:::

## 25.7 Exercícios

### Exercício 1 (resolvido: só acompanhe)

A Carla devolveu Contos da Vila (empréstimo 4) hoje.

1. Pergunte: `SELECT * FROM emprestimos WHERE numero = 4;` (aparece uma linha, a da Carla, com a devolução vazia).
2. Troque: `UPDATE emprestimos SET data_devolucao = '2026-12-04' WHERE numero = 4;`
3. Confira: `SELECT * FROM emprestimos WHERE numero = 4;` (agora a devolução está preenchida).

### Exercício 2 (meio resolvido: complete)

A Editora Aurora mudou para Niterói.

```
SELECT * FROM editoras WHERE cnpj = ________;
UPDATE ________ SET ________ = 'Niterói' WHERE cnpj = '33.333.333/0001-33';
```

### Exercício 3 (sozinho)

a) O Pedro ganhou um telefone novo, (27) 92222-0002, e o antigo, (27) 98888-0002, deve sair. Escreva os comandos, com o hábito do SELECT antes.

b) A biblioteca prorrogou o empréstimo 5 por mais uma semana: a data prevista passa a ser 2026-10-22. Escreva os comandos.

### Exercício 4 (o que acontece?)

Diga o que cada comando faz. Não rode os perigosos fora de uma transação!

a) `DELETE FROM emprestimos WHERE data_devolucao IS NOT NULL;`

b) `UPDATE livros SET ano = 2020;`

c) `DELETE FROM editoras WHERE cnpj = '11.111.111/0001-11';`

d) `DELETE FROM autorias;`

### Exercício 5 (a rede de segurança)

Escreva a sequência de comandos para: abrir uma transação, apagar **todos** os telefones, conferir que a tabela ficou vazia, e desfazer tudo. Depois, confira que os telefones voltaram.

## 25.8 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que o SELECT foi feito **antes e depois**: antes para conferir a linha, depois para conferir a mudança.

**Exercício 2:** `SELECT * FROM editoras WHERE cnpj = '33.333.333/0001-33';` e `UPDATE editoras SET cidade = 'Niterói' WHERE cnpj = '33.333.333/0001-33';`

**Exercício 3:**

a)

```
SELECT * FROM telefones WHERE carteirinha = 2;
INSERT INTO telefones (carteirinha, telefone) VALUES (2, '(27) 92222-0002');
DELETE FROM telefones WHERE carteirinha = 2 AND telefone = '(27) 98888-0002';
SELECT * FROM telefones WHERE carteirinha = 2;
```

O novo entrou **antes** de o antigo sair: assim, em nenhum momento o Pedro ficou sem telefone (lembra da regra "pelo menos um telefone"?).

b)

```
SELECT * FROM emprestimos WHERE numero = 5;
UPDATE emprestimos SET data_prevista = '2026-10-22' WHERE numero = 5;
```

**Exercício 4:** a) Apaga **todos os empréstimos já devolvidos**: perde o histórico. Raramente é uma boa ideia. b) **Filtro esquecido!** Todos os livros passam a ser de 2020. c) **Recusado** pela Dona Íntegra: há livros (os Dom Casmurros) apontando para essa editora. d) **Filtro esquecido!** Apaga todas as autorias: os livros perdem todos os autores (os livros e os autores continuam existindo, só a ligação some).

**Exercício 5:**

```
BEGIN;
DELETE FROM telefones;
SELECT COUNT(*) FROM telefones;
ROLLBACK;
SELECT COUNT(*) FROM telefones;
```

O primeiro COUNT responde **0**; o segundo, depois do ROLLBACK, responde **4** (ou mais, se você guardou telefones nos exercícios). O lápis foi apagado.
:::

## O que você aprendeu

- **UPDATE tabela SET coluna = valor WHERE ...;** troca valores de linhas que já existem.
- **DELETE FROM tabela WHERE ...;** apaga linhas inteiras.
- **Sem WHERE, UPDATE muda tudo e DELETE apaga tudo**, sem pedir confirmação. É o perigo do filtro esquecido.
- O hábito: **SELECT com o mesmo WHERE antes**; use a **chave primária** no WHERE.
- A Dona Íntegra recusa apagar o que tem setinhas apontando para ele.
- **BEGIN** (lápis), **COMMIT** (caneta), **ROLLBACK** (borracha): a rede de segurança.

## No próximo capítulo

O último capítulo da apostila. No **Capítulo 26: A biblioteca funcionando**, você vai montar o banco completo da Vira-Página com um arquivo só, ensinar à Dona Íntegra a regra mais esperta da biblioteca (o mesmo livro não pode sair duas vezes ao mesmo tempo) e fazer as perguntas que a coordenação faz todo dia: quem está atrasado? Qual livro é o mais pedido? Quantos anos tem cada leitor?

## Para saber mais

- **SQLITE.** *UPDATE*. [Ler a documentação](https://www.sqlite.org/lang_update.html) (em inglês).
- **SQLITE.** *DELETE*. A documentação avisa que, sem WHERE, todas as linhas da tabela são apagadas. [Ler a documentação](https://www.sqlite.org/lang_delete.html) (em inglês).
- **SQLITE.** *BEGIN TRANSACTION*. Explica o BEGIN, o COMMIT e o ROLLBACK. [Ler a documentação](https://www.sqlite.org/lang_transaction.html) (em inglês).
