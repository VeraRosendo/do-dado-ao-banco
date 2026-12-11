---
titulo: A bibliotecária do banco
parte: Parte 1 · Antes das tabelas
numero: Capítulo 4
arquivo: capitulo-4.html
anterior: capitulo-3.html|Quando a planilha dá errado
proximo: capitulo-5.html|Croqui, planta e obra
---

Desde o capítulo 1, a Dona Íntegra anda pela biblioteca com o livro de regras debaixo do braço, dizendo que ninguém mexe nas estantes sem passar por ela. Chegou a hora de ela contar quem é de verdade.

::: {.fala .integra}
Eu sou um SGBD. E, antes que alguém pergunte, não é nome de remédio nem sigla de time de futebol.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **3 palavras novas**: **SGBD**, **integridade** e **transação**.

E vai entender por que a Dona Íntegra tem esse nome.
:::

## 4.1 A estante e a bibliotecária

Pense numa biblioteca de verdade. Ela tem duas partes bem diferentes:

- as **estantes**, onde ficam os livros guardados;
- a **bibliotecária**, que sabe onde está cada livro, empresta, recebe de volta, confere a carteirinha e não deixa ninguém bagunçar nada.

No computador acontece a mesma coisa:

- o **banco de dados** é a estante: o lugar onde os dados ficam guardados;
- o **SGBD** é a bibliotecária: o programa que cuida desses dados.

::: {.caixa .palavra}
**📖 Palavra nova: SGBD**

**SGBD** quer dizer **S**istema **G**erenciador de **B**anco de **D**ados. Vamos por partes:

- **Sistema**: um programa de computador.
- **Gerenciador**: que administra, que toma conta.
- **de Banco de Dados**: daquilo que já conhecemos.

Juntando: **SGBD é o programa que toma conta do banco de dados.** Ele guarda, encontra, confere e protege os dados.
:::

E aqui vai a regra mais importante da biblioteca: **ninguém mexe direto na estante**. Você não entra lá no fundo e pega o livro sozinho. Você vai ao balcão e **pede**. Quem busca é a bibliotecária.

Com o banco de dados é igual: ninguém mexe direto nos dados. Tudo passa pelo SGBD.

::: {.fala .dado}
Nem eu? Nem um pouquinho? Só uma espiadinha?
:::

::: {.fala .integra}
Nem você, Dado. Principalmente você.
:::

## 4.2 As seis tarefas da Dona Íntegra

Lembra dos quatro problemas da planilha no capítulo 3? A Dona Íntegra foi contratada justamente para resolvê-los. Ela tem seis tarefas:

### Tarefa 1: guardar e encontrar depressa

Você pede "os empréstimos da Maria", e ela traz em instantes, mesmo que a biblioteca tenha milhões de fichas. Você não precisa saber em que prateleira, gaveta ou parte do computador os dados estão. Só precisa pedir.

### Tarefa 2: conferir as regras

Lembra da planilha que aceitava "ontem" na coluna Data e "não tem" na coluna Telefone? Com a Dona Íntegra, isso acaba. Ela confere cada ficha antes de guardar e **recusa** o que estiver fora das regras:

- Data tem que ser data. "Ontem" não entra.
- Todo empréstimo precisa de uma carteirinha que **exista** na tabela de leitores. Carteirinha 99, se não há leitor 99, não entra.
- Telefone é obrigatório. Ficha sem telefone volta para quem mandou.

::: {.caixa .palavra}
**📖 Palavra nova: integridade**

**Integridade** é a qualidade de quem está **inteiro e correto**. Dados íntegros são dados completos, certos e sem contradição.

Agora você sabe de onde vem o nome da nossa bibliotecária: **Dona Íntegra** é a guardiã da integridade dos dados.
:::

### Tarefa 3: uma fila organizada

Lembra das três cópias da planilha (a do Dado, a do Losângelo e a "FINAL agora vai")? No banco de dados não existe isso. Existe **um banco só**, e todo mundo fala com ele pela mesma bibliotecária. Se o Dado e o Losângelo pedirem coisas ao mesmo tempo, ela organiza a fila e ninguém atropela o trabalho de ninguém.

### Tarefa 4: quem pode o quê

Nem todo mundo pode fazer tudo. A Dona Íntegra tem uma lista:

- os voluntários podem registrar empréstimos;
- só a coordenação pode apagar um leitor;
- os leitores podem consultar os próprios empréstimos, mas não os dos outros.

### Tarefa 5: tudo ou nada

Emprestar um livro, na verdade, são **duas** anotações: registrar o empréstimo **e** marcar o livro como "fora da estante". Imagine que falta luz bem no meio, depois da primeira anotação e antes da segunda. O livro ficaria emprestado no papel, mas "na estante" no sistema. Uma bagunça.

A Dona Íntegra não deixa: ou ela faz **as duas** anotações, ou **nenhuma**. Se algo der errado no meio, ela desfaz tudo e volta ao jeito que estava.

::: {.caixa .palavra}
**📖 Palavra nova: transação**

**Transação** é um conjunto de tarefas que precisa acontecer **inteiro ou não acontecer**. É a regra do **tudo ou nada**.

Exemplo do dia a dia: numa transferência bancária, o dinheiro sai da sua conta **e** entra na outra. Se só a primeira parte acontecesse, o dinheiro sumiria no caminho.
:::

### Tarefa 6: cópia de segurança

De tempos em tempos, a Dona Íntegra faz uma cópia de segurança do banco inteiro e guarda em outro lugar. Se o computador quebrar, os dados não se perdem. (Lembra da pegadinha 1 do capítulo 3? Essa cópia é a boa: feita pela bibliotecária, de forma organizada, e não espalhada pelas linhas da tabela.)

::: {.caixa .guarde}
**💡 Guarde isto**

As seis tarefas do SGBD, na versão de bolso:

**guardar e achar · conferir regras · organizar a fila · controlar quem pode o quê · tudo ou nada · cópia de segurança**
:::

## 4.3 Você quase nunca fala direto com ela

Quando você usa o aplicativo do banco no celular, compra algo num site ou marca uma consulta no posto de saúde, existe um SGBD trabalhando por trás. Mas você não conversa com ele: você usa um **aplicativo**, e o aplicativo conversa com o SGBD por você.

Na Vira-Página é assim: o Dado usa uma telinha no computador do balcão, com botões como "Novo empréstimo". Quando ele clica, a telinha leva o pedido até a Dona Íntegra, que confere, guarda e responde.

| **Quem** | **Na biblioteca** | **No computador** |
| --- | --- | --- |
| Quem pede | O Dado, no balcão | Você, usando um aplicativo |
| Quem leva o pedido | O formulário de empréstimo | O aplicativo |
| Quem cuida | A Dona Íntegra | O SGBD |
| Onde fica guardado | As estantes | O banco de dados |

::: {.fala .dado}
Então eu sou só o mensageiro? Ah, mas o mensageiro é muito importante, viu.
:::

## 4.4 Como se fala com a Dona Íntegra

A Dona Íntegra entende uma língua própria, chamada **SQL** (fala-se "ésse-quê-éle", ou, à moda americana, "síquel"). É nela que os aplicativos fazem os pedidos. Só de curiosidade, o pedido "mostre os empréstimos da carteirinha 12" fica mais ou menos assim:

```
SELECT * FROM emprestimos WHERE carteirinha = 12;
```

Parece grego? Calma. Vamos ler esse pedido **palavra por palavra**, do jeitinho que ele está escrito. É assim que todos os comandos vão aparecer na apostila: primeiro a tradução de cada pedacinho, depois a frase inteira ao pé da letra e, por fim, em português do dia a dia.

**Passo 1: palavra por palavra**

| **Palavra** | **Tradução literal** | **Função** |
| --- | --- | --- |
| `SELECT` | SELECIONE | Ordem para buscar e mostrar dados |
| `*` | (tudo) | Todas as colunas da tabela |
| `FROM` | DE | Diz de qual tabela buscar |
| `emprestimos` | (tabela) | A tabela de empréstimos (nome que nós escolhemos) |
| `WHERE` | ONDE | Aqui significa "somente nas linhas em que" |
| `carteirinha` | (coluna) | A coluna carteirinha |
| `=` | IGUAL A | Sinal de comparação |
| `12` | (valor) | O número da carteirinha da Maria |
| `;` | (ponto final) | Fim do pedido |

**Passo 2: a frase inteira, ao pé da letra**

> SELECIONE tudo DE emprestimos ONDE carteirinha é IGUAL A 12.

**Passo 3: em português do dia a dia**

> Mostre todos os empréstimos da Maria.

::: {.fala .dado}
Ué, mas é só isso? Eu achei que ia precisar de calculadora!
:::

Pois é. A língua da Dona Íntegra é feita de palavras em inglês bem simples, e cada uma tem um trabalho só. A Parte 4 inteirinha vai ser dedicada a ela, sempre com esta mesma leitura em três passos.

## 4.5 A Dona Íntegra tem colegas famosos

No mundo real existem vários SGBDs, cada um com seu nome. Alguns são gratuitos, outros são pagos:

- **Gratuitos:** PostgreSQL, MySQL e SQLite.
- **Pagos:** Oracle e SQL Server, da Microsoft, entre outros.

O **SQLite** merece uma menção especial. Ele é tão pequeno que cabe dentro de outros programas, e por isso está em toda parte: os próprios criadores dizem que ele está em todo celular Android, na maioria das televisões e nos sistemas multimídia da maioria dos carros. Ou seja: é bem provável que exista uma "Dona Íntegra" morando no seu bolso agora mesmo.

## 4.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "Banco de dados e SGBD são a mesma coisa"**

No dia a dia, muita gente usa as duas expressões como se fossem iguais, e tudo bem conversar assim. Mas, para entender o assunto, separe: **banco de dados** são os dados guardados (a estante); **SGBD** é o programa que cuida deles (a bibliotecária).
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: "O SGBD é o aplicativo que eu uso"**

Não. O aplicativo do banco, o site de compras, a telinha do balcão: tudo isso são **aplicativos**. O SGBD fica escondido atrás deles, recebendo os pedidos. Você quase nunca vê a Dona Íntegra; vê só o balcão.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: "Com um SGBD, nunca mais tem erro"**

A Dona Íntegra só confere as regras que **alguém ensinou** a ela. Se ninguém criou a regra "telefone é obrigatório", ela aceita ficha sem telefone. E, se a Maria disser o número errado no balcão, mas o número tiver o formato certo, ela também aceita: a Dona Íntegra é rigorosa, mas não lê pensamentos.
:::

::: {.fala .integra}
Rigorosa, sim. Vidente, não.
:::

## 4.7 Exercícios

### Exercício 1 (estante ou bibliotecária?)

Diga se cada item é parte do **banco de dados** (a estante) ou do **SGBD** (a bibliotecária):

- a) A lista de leitores com nome e telefone.
- b) O programa que recusa uma data escrita "ontem".
- c) Os registros de empréstimos do mês.
- d) O programa que faz a cópia de segurança toda noite.

### Exercício 2 (qual tarefa?)

Qual das seis tarefas da Dona Íntegra resolve cada situação?

- a) O Losângelo e o Dado registram empréstimos ao mesmo tempo, e nenhum dos dois perde o que fez.
- b) Um leitor tenta ver os empréstimos de outro leitor e recebe "acesso negado".
- c) Alguém tenta registrar o empréstimo para a carteirinha 99, que não existe.
- d) O computador queimou, mas no dia seguinte os dados estavam de volta.

### Exercício 3 (quem é quem)

Numa farmácia, a atendente digita seu CPF na tela do caixa, e aparecem seus remédios comprados antes. Nessa história, quem é:

- a) o aplicativo?
- b) o SGBD?
- c) o banco de dados?

### Exercício 4 (ensinar regras)

Invente **duas regras** que a Dona Íntegra deveria conferir no banco de dados de uma pizzaria. Dica: pense no que não pode faltar num pedido e no que não faz sentido aceitar.

### Exercício 5 (tudo ou nada)

Na hora de vender uma pizza, a pizzaria faz duas coisas: registra o pedido **e** dá baixa de uma massa no estoque. Explique, com suas palavras, o que poderia dar errado se só a primeira coisa acontecesse. Qual palavra nova deste capítulo resolve isso?

## 4.8 Gabarito comentado

::: gabarito
**Exercício 1:** a) Banco de dados: são dados guardados. b) SGBD: é quem confere as regras. c) Banco de dados. d) SGBD: fazer cópia de segurança é uma das tarefas dela.

**Exercício 2:** a) Tarefa 3: a fila organizada. b) Tarefa 4: quem pode o quê. c) Tarefa 2: conferir as regras (a carteirinha precisa existir). d) Tarefa 6: a cópia de segurança.

**Exercício 3:** a) O programa da tela do caixa. b) O programa escondido que recebe o pedido da tela e busca os dados (você não o vê). c) Os registros guardados das suas compras e dos clientes.

**Exercício 4:** há muitas respostas certas. Exemplos: "todo pedido precisa ter pelo menos uma pizza"; "a quantidade não pode ser zero nem negativa"; "o sabor precisa existir no cardápio"; "todo pedido precisa de um endereço ou da marcação 'retirar no balcão'". Se a sua regra impede um erro que faria sentido acontecer, está ótima.

**Exercício 5:** o sistema diria que a pizza foi vendida, mas o estoque continuaria contando aquela massa como se ela ainda estivesse lá. Com o tempo, a pizzaria acharia que tem mais massa do que tem de verdade. A palavra é **transação**: as duas coisas acontecem juntas, ou nenhuma acontece.
:::

## O que você aprendeu

- O **banco de dados** é onde os dados ficam guardados (a estante).
- O **SGBD**, Sistema Gerenciador de Banco de Dados, é o programa que cuida deles (a bibliotecária). Ninguém mexe direto na estante: tudo passa por ele.
- As seis tarefas do SGBD: guardar e achar, conferir regras, organizar a fila, controlar quem pode o quê, tudo ou nada e cópia de segurança.
- **Integridade** é o dado estar inteiro e correto. É daí que vem o nome da Dona Íntegra.
- **Transação** é a regra do tudo ou nada.
- Você quase nunca fala direto com o SGBD: um **aplicativo** faz os pedidos por você, numa língua chamada **SQL**.

## No próximo capítulo

Já sabemos quem cuida da biblioteca. Mas, antes de guardar qualquer coisa, alguém precisa **planejar** como ela vai ser organizada. No **Capítulo 5: Croqui, planta e obra**, o Losângelo finalmente pega o lápis, e você vai ver que construir um banco de dados se parece muito com construir uma casa.

::: {.fala .losangelo}
Até que enfim! Alguém disse "desenhar"?
:::

## Para saber mais

- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. Os capítulos 1 e 2 apresentam o SGBD e suas vantagens: controle de redundância, restrições de integridade, controle de acesso, acesso simultâneo de vários usuários e cópia de segurança e recuperação.
- **FERNEDA, Edberto.** *Aspectos básicos de banco de dados*. Marília: Unesp. Apostila gratuita que define o SGBD como o programa que permite a definição, a construção e a manipulação do banco de dados para diversas aplicações. [Abrir a apostila](https://www.marilia.unesp.br/Home/Instituicao/Docentes/EdbertoFerneda/BD%20-%20Aspectos%20Basicos.pdf).
- **UNIVERSIDADE ESTADUAL DE CAMPINAS (Unicamp), Instituto de Computação.** *Arquiteturas de banco de dados*, slides de André Santanchè, 2019. Mostra, com o exemplo de uma biblioteca, o SGBD como um programa de uso geral que atende vários aplicativos ao mesmo tempo. [Abrir os slides](https://ic.unicamp.br/~santanch/classic/teaching/db/2019-2/slides/bd01b-arquiteturas-v03.pdf).
- **SQLITE.** *Most widely deployed and used database engine*. Página oficial (em inglês) que lista onde o SQLite está presente, como em todo aparelho Android, na maioria das televisões e nos sistemas multimídia da maioria dos carros. [Abrir a página](https://sqlite.org/mostdeployed.html).
