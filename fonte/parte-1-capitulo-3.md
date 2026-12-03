---
titulo: Quando a planilha dá errado
parte: Parte 1 · Antes das tabelas
numero: Capítulo 3
arquivo: capitulo-3.html
anterior: capitulo-2.html|Do caderno à planilha
proximo: capitulo-4.html|A bibliotecária do banco
---

No capítulo 2, o caderno bagunçado virou uma planilha arrumada. Tudo lindo. Agora vamos ver o que acontece quando a planilha **cresce**, quando **várias pessoas** mexem nela e quando o tempo passa.

Spoiler: o Dado vai suar.

::: {.fala .dado}
Eu? Suar? Imagina... *(já suando)*
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **2 palavras novas**: **redundância** e **inconsistência**.

São palavras compridas, mas a ideia é simples. Prometo.
:::

## 3.1 A planilha de empréstimos

A Biblioteca Vira-Página começou a anotar os empréstimos numa planilha. Cada vez que alguém leva um livro, o Dado escreve uma linha nova:

| **Nome** | **Telefone** | **Bairro** | **Livro** | **Data** |
| --- | --- | --- | --- | --- |
| Maria | 9999-1234 | Centro | Dom Casmurro | 03/02 |
| João | 8888-5678 | Vila Nova | O Cortiço | 05/02 |
| Maria | 9999-1234 | Centro | Iracema | 20/02 |
| Maria | 9999-1234 | Centro | O Guarani | 11/03 |

Parece tudo certo, não parece? Ela até segue as três regras de ouro do capítulo 2. Mas repare na Maria: ela pegou três livros, e o **telefone e o bairro dela foram escritos três vezes**.

Com quatro linhas, ninguém se incomoda. Com quatro mil, o problema aparece. Vamos ver por quê.

## 3.2 Problema 1: a repetição

Escrever a mesma coisa várias vezes dá trabalho, ocupa espaço e, principalmente, **abre a porta para o erro**. Toda vez que alguém digita de novo, pode digitar diferente.

::: {.caixa .palavra}
**📖 Palavra nova: redundância**

**Redundância** é guardar **o mesmo dado em mais de um lugar**.

No dia a dia: é como anotar o aniversário da sua irmã na agenda, no calendário da geladeira e no celular. Se ela mudar a festa de dia, você precisa lembrar de corrigir nos três.
:::

Na nossa planilha, o telefone da Maria é redundante: ele está em três linhas, e bastaria estar em uma.

## 3.3 Problema 2: a contradição

Um dia a Maria trocou de telefone. O número novo é 9999-0000. O Dado, todo prestativo, abriu a planilha e corrigiu... **só a primeira linha**.

| **Nome** | **Telefone** | **Bairro** | **Livro** | **Data** |
| --- | --- | --- | --- | --- |
| Maria | [9999-0000]{.destaque} | Centro | Dom Casmurro | 03/02 |
| João | 8888-5678 | Vila Nova | O Cortiço | 05/02 |
| Maria | [9999-1234]{.destaque} | Centro | Iracema | 20/02 |
| Maria | [9999-1234]{.destaque} | Centro | O Guarani | 11/03 |

E agora? Qual é o telefone da Maria? A planilha diz duas coisas diferentes **ao mesmo tempo**. Quem for ligar para ela tem 50% de chance de errar.

::: {.fala .dado}
Ih... É igual ao meu chapéu, que diz 3, enquanto a placa diz 4. E o bolso diz 4. E a placa às vezes diz 41.
:::

Exatamente, Dado. Lembra do capítulo 1? Era essa a dúvida que ficou guardada. Agora ela tem nome:

::: {.caixa .palavra}
**📖 Palavra nova: inconsistência**

**Inconsistência** é quando o mesmo dado aparece com **valores diferentes** em lugares diferentes, e ninguém sabe qual é o certo.

É a filha da redundância: **onde tem repetição, cedo ou tarde aparece contradição.**
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Redundância é **repetir**. Inconsistência é **contradizer**.

Uma puxa a outra: quem repete, um dia esquece de corrigir uma das cópias.
:::

## 3.4 Problema 3: cada um escreve de um jeito

A planilha aceita **qualquer coisa** que você digitar. Ela não reclama. Veja o que aconteceu na coluna Bairro depois de um mês, com três voluntários anotando:

| **Nome** | **Bairro** |
| --- | --- |
| João | Vila Nova |
| Ana | vila nova |
| Pedro | V. Nova |
| Rita | Vila Nva |

Para uma pessoa, é tudo o mesmo bairro. Para o computador, são **quatro bairros diferentes**. Se você pedir para a planilha contar "quantos leitores moram na Vila Nova?", ela responde **1**. A resposta certa é 4.

E não é só o bairro. Na coluna Data, alguém escreveu "ontem". Na coluna Telefone, alguém escreveu "não tem". A planilha aceitou tudo, sem piscar.

::: {.fala .integra}
Na minha biblioteca, ficha mal preenchida não entra. Nem uma.
:::

Guarde essa fala da Dona Íntegra. Ela é a pista do próximo capítulo.

## 3.5 Problema 4: muitas mãos, muitas cópias

A biblioteca tem dois voluntários: o Dado e o Losângelo. Cada um levou uma cópia da planilha para casa, para adiantar o trabalho no fim de semana.

- O Dado registrou dois empréstimos novos na cópia dele.
- O Losângelo corrigiu o telefone da Maria na cópia dele.

Na segunda-feira, a biblioteca tinha três arquivos:

::: {.caixa .caderno}
**📁 Na pasta da biblioteca**

emprestimos.xlsx

emprestimos_dado.xlsx

emprestimos_FINAL_agora_vai_losangelo.xlsx
:::

Qual é o verdadeiro? **Nenhum** está completo. Cada um tem um pedaço da verdade.

::: {.fala .losangelo}
Eu sugiro juntar os três num só, com muito amor e carinho.
:::

::: {.fala .integra}
Com amor, carinho e uma tarde inteira comparando linha por linha. Losângelo, isso não é um método.
:::

Esse é um problema clássico: quando várias pessoas mexem nos mesmos dados, cada uma na sua cópia, as cópias **se separam** e ninguém sabe mais qual é a versão certa.

## 3.6 A ideia que resolve: cada dado num lugar só

Os três primeiros problemas têm a mesma raiz: **o telefone da Maria estava em vários lugares**. Então a solução é... guardá-lo em **um lugar só**.

Em vez de uma tabela grande, a Dona Íntegra separou em **duas tabelas pequenas**. Uma só para os leitores, outra só para os empréstimos. Cada leitor ganhou um **número de carteirinha**:

**Tabela de leitores**

| **Carteirinha** | **Nome** | **Telefone** | **Bairro** |
| --- | --- | --- | --- |
| 1 | Maria | 9999-0000 | Centro |
| 2 | João | 8888-5678 | Vila Nova |

**Tabela de empréstimos**

| **Carteirinha** | **Livro** | **Data** |
| --- | --- | --- |
| 1 | Dom Casmurro | 03/02 |
| 2 | O Cortiço | 05/02 |
| 1 | Iracema | 20/02 |
| 1 | O Guarani | 11/03 |

Agora repare:

- O telefone da Maria aparece **uma vez só**.
- Na tabela de empréstimos, no lugar de repetir nome, telefone e bairro, basta o número da carteirinha: **1**. Quem quiser saber quem é o 1, olha na tabela de leitores.
- Se a Maria trocar de telefone de novo, corrige-se **um lugar só**. Não tem como ficar contraditório.

::: {.fala .dado}
Ah, é como a carteirinha da biblioteca de verdade! A moça do balcão não pede meu endereço toda vez que eu pego um livro. Só o número.
:::

Isso mesmo. E essa ideia simples, separar as coisas e ligar uma à outra por um número, é o coração de tudo o que vem pela frente na apostila. Ela tem nome técnico (chave), mas esse nome fica para a Parte 3. Por enquanto, basta a carteirinha.

## 3.7 Então planilha é ruim?

Não! Planilha é ótima para muita coisa: a lista de compras, o orçamento da casa, o controle de uma turma pequena. A planilha começa a sofrer quando aparecem, juntos:

1. **muitos dados** (centenas, milhares de linhas);
2. **muitas pessoas** mexendo ao mesmo tempo;
3. **regras** que precisam ser obedecidas (como "todo empréstimo precisa de um leitor cadastrado").

Para esses casos existe uma ferramenta feita sob medida, com uma guardiã que não deixa nada sair do lugar. Você já conhece essa guardiã de vista.

::: {.caixa .guarde}
**💡 Guarde isto**

Planilha é **caderno quadriculado**: ótima para listas pessoais e pequenas.

Banco de dados é **biblioteca com bibliotecária**: feito para muitos dados, muitas pessoas e regras.
:::

## 3.8 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "Repetir é mais seguro"**

O Dado pensou: "Se eu escrever o telefone da Maria em todas as linhas, nunca vou perder o número". Parece prudente, mas é o contrário: cada cópia é uma chance a mais de ficar diferente das outras.

Cuidado para não confundir com a **cópia de segurança** (o famoso backup), que é guardar o arquivo inteiro em outro lugar, para o caso de o computador quebrar. Isso é bom e recomendado. O problema é repetir o mesmo dado **dentro** da mesma planilha, em várias linhas.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: "É só tomar cuidado que não erro"**

Todo mundo erra digitando, até gente muito experiente. Quando pesquisadores examinaram 54 planilhas grandes, usadas de verdade em empresas, encontraram erros importantes em 49 delas. É uma amostra pequena demais para dizer que "quase toda planilha do mundo tem erro", mas é suficiente para acender o alerta (a fonte está no fim do capítulo). A saída não é prometer cuidado: é organizar os dados de um jeito que **diminua as chances** de erro, como guardar cada dado num lugar só.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: "Banco de dados é só uma planilha bem grande"**

Não. O tamanho não é o principal. A diferença está na **organização** (cada dado num lugar só, tabelas ligadas entre si) e nas **regras** (o banco recusa o que estiver errado). Uma planilha enorme continua sendo uma planilha. Um banco de dados pequenininho continua sendo um banco de dados.
:::

## 3.9 Exercícios

Comece pelo primeiro e vá subindo. Tente antes de abrir o gabarito.

### Exercício 1 (achar a repetição)

Nesta planilha de uma pizzaria, que dado está repetido?

| **Cliente** | **Endereço** | **Pizza** |
| --- | --- | --- |
| Carla | Rua das Flores, 10 | Calabresa |
| Carla | Rua das Flores, 10 | Marguerita |
| Bruno | Rua do Sol, 25 | Calabresa |

### Exercício 2 (achar a contradição)

Na mesma pizzaria, depois de um tempo:

| **Cliente** | **Endereço** | **Pizza** |
| --- | --- | --- |
| Carla | Rua das Flores, 10 | Calabresa |
| Carla | Rua das Flores, 100 | Marguerita |

- a) Onde está a inconsistência?
- b) Dá para saber, olhando só a planilha, qual endereço é o certo?

### Exercício 3 (contar direito)

Numa planilha de uma horta comunitária, a coluna Verdura tem: Alface, alface, ALFACE, Couve, Alfaçe.

- a) Para uma pessoa, quantas verduras diferentes existem aí?
- b) Para o computador, quantas?
- c) Qual problema do capítulo é esse?

### Exercício 4 (separar em duas tabelas)

Separe a planilha da pizzaria do exercício 1 em duas tabelas, como a Dona Íntegra fez na seção 3.6. Dica: dê um número para cada cliente.

- Tabela de clientes: Número, Cliente, Endereço
- Tabela de pedidos: Número do cliente, Pizza

### Exercício 5 (planilha ou banco?)

Para cada caso, o que você usaria: planilha ou banco de dados? Explique em uma frase.

- a) A lista de presentes do seu aniversário.
- b) O cadastro de pacientes de um posto de saúde, usado por dez funcionários ao mesmo tempo.
- c) O controle de gastos da sua casa no mês.

## 3.10 Gabarito comentado

::: gabarito
**Exercício 1:** o **endereço da Carla** (e o nome dela) está repetido nas duas primeiras linhas. É redundância.

**Exercício 2:** a) O endereço da Carla aparece como "Rua das Flores, 10" numa linha e "Rua das Flores, 100" na outra. b) Não. A planilha não tem como dizer qual está certo: só perguntando para a Carla. É exatamente por isso que a inconsistência é perigosa.

**Exercício 3:** a) Duas: alface e couve. b) Cinco: o computador vê "Alface", "alface", "ALFACE" e "Alfaçe" como coisas diferentes, mais a Couve. c) É o problema 3: cada um escreve de um jeito, e a planilha aceita tudo.

**Exercício 4:** uma resposta possível:

**Tabela de clientes**

| **Número** | **Cliente** | **Endereço** |
| --- | --- | --- |
| 1 | Carla | Rua das Flores, 10 |
| 2 | Bruno | Rua do Sol, 25 |

**Tabela de pedidos**

| **Número do cliente** | **Pizza** |
| --- | --- |
| 1 | Calabresa |
| 1 | Marguerita |
| 2 | Calabresa |

Agora o endereço da Carla está em um lugar só. Se ela se mudar, corrige-se uma linha.

**Exercício 5:** a) Planilha: é uma lista pequena e pessoal. b) Banco de dados: muitos dados, muitas pessoas ao mesmo tempo e regras importantes (são dados de saúde). c) Planilha: é pequena, pessoal e você é a única pessoa que mexe. Se você respondeu diferente e soube explicar o porquê, ótimo: o importante é pensar nos três sinais (muitos dados, muitas pessoas, regras).
:::

## O que você aprendeu

- **Redundância** é guardar o mesmo dado em mais de um lugar.
- **Inconsistência** é quando as cópias do mesmo dado ficam diferentes, e ninguém sabe qual é a certa.
- A planilha **aceita qualquer coisa**: "Vila Nova", "vila nova" e "V. Nova" viram três bairros.
- Quando várias pessoas trabalham em **cópias** diferentes, as cópias se separam.
- A solução começa com uma ideia simples: **cada dado num lugar só**, com as tabelas ligadas por um número (como a carteirinha).
- Planilha é ótima para coisas pequenas e pessoais. Muitos dados, muitas pessoas e regras pedem um **banco de dados**.

## No próximo capítulo

Lembra da Dona Íntegra dizendo que ficha mal preenchida não entra? No **Capítulo 4: A bibliotecária do banco**, você vai descobrir que ela não é só uma personagem: ela representa um programa de verdade, que fica de guarda na porta do banco de dados, recusando o que está errado e organizando tudo o que entra e sai.

::: {.fala .integra}
Finalmente, um capítulo sobre mim. Já não era sem tempo.
:::

## Para saber mais

As ideias deste capítulo (redundância, inconsistência e a vantagem de guardar cada dado num lugar só) aparecem nos livros clássicos e em aulas abertas de universidades públicas.

- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 1 compara o uso de arquivos soltos com o uso de um banco de dados e explica por que controlar a redundância é uma das maiores vantagens do banco.
- **UNIVERSIDADE ESTADUAL DE CAMPINAS (Unicamp), Instituto de Computação.** *Arquiteturas de banco de dados*, slides de André Santanchè, 2019. Usa justamente o exemplo de uma biblioteca, com cadastro de membros e de livros, para mostrar a repetição e a inconsistência. [Abrir os slides](https://ic.unicamp.br/~santanch/classic/teaching/db/2019-2/slides/bd01b-arquiteturas-v03.pdf).
- **UNIVERSIDADE FEDERAL DE SANTA CATARINA (UFSC).** Aula sobre sistemas de arquivos e bancos de dados, do professor Alexandre Gonçalves Silva. Mostra que a redundância não controlada leva à inconsistência, à redigitação de informações e à dificuldade de extrair informações. [Abrir a aula](https://www.inf.ufsc.br/~alexandre.goncalves.silva/courses/15s1/ine5223/slides/aula0602.pdf).
- **UNIVERSIDADE DE SÃO PAULO (Escola Politécnica).** Aula 9 de Engenharia de Software e Banco de Dados, da professora Solange N. Alves de Souza. Explica a diferença entre redundância **controlada** (gerenciada pelo programa, como num backup) e **não controlada** (gerenciada pelas pessoas, que leva à inconsistência). [Abrir a aula](https://edisciplinas.usp.br/mod/resource/view.php?id=2307288).
- **PANKO, Raymond R.** What we know about spreadsheet errors. *Journal of Organizational and End User Computing*, v. 10, n. 2, p. 15-21, 1998. [Ver a referência](https://doi.org/10.4018/joeuc.1998040102). O pesquisador reuniu auditorias de planilhas usadas em empresas: em 54 planilhas examinadas entre 1997 e 2000, 49 tinham erros importantes, ou seja, 91%. Atenção ao tamanho da conta: eram planilhas grandes, de empresas, e 54 é uma amostra pequena demais para generalizar. Outras estimativas falam em 20% a 40% das planilhas com erro. Mesmo assim, o número basta para acender o alerta. [Ler a reportagem com o número](https://www.computerworld.com/article/1704893/sidebar-oops.html) (em inglês).
