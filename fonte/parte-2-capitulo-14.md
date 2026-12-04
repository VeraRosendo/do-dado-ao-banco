---
titulo: Do texto ao diagrama
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 14
arquivo: capitulo-14.html
anterior: capitulo-13.html|Casos especiais
proximo: capitulo-15.html|Vocabulário novo para coisas conhecidas
---

Chegou o dia. Nos últimos seis capítulos, você aprendeu cada peça do croqui separadamente: entidade, atributo, relacionamento, cardinalidade, tipos de atributo, chave, atributo de relacionamento, entidade associativa, autorrelacionamento e especialização. Agora vai juntar tudo num trabalho só: transformar um **texto** contando como a Vira-Página funciona no **croqui completo** da biblioteca, com o **dicionário de dados** inteiro.

É assim que acontece no trabalho de verdade. Ninguém entrega uma lista de entidades: entregam uma conversa, um texto, um caderno. Quem desenha o banco garimpa.

::: {.fala .losangelo}
O grande baile de formatura! Todas as entidades, todos os losangos, todos os pares. Eu trouxe lenço. Vou chorar.
:::

::: {.fala .dado}
Eu trouxe pão de queijo. Para o caso de o baile demorar.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Este capítulo **não tem palavra nova**. Ele junta tudo o que você já sabe num **método de quatro passos**, mais uma **revisão final**. Se em algum momento uma palavra parecer estranha, volte ao capítulo dela: o número está sempre indicado.
:::

## 14.1 O texto da biblioteca

Depois de muitas conversas com a coordenação (lembra do capítulo 5? o croqui sempre começa por uma conversa), a Dona Íntegra passou tudo a limpo neste texto:

::: {.caixa .caderno}
**📒 Como funciona a Vira-Página**

A Biblioteca Comunitária Vira-Página quer organizar o seu acervo e os seus empréstimos.

Cada **livro** recebe um código, escrito numa etiqueta na lombada. A biblioteca anota o título e o ano de publicação. Todo livro vem de uma **editora**; da editora, a biblioteca guarda o CNPJ, o nome e a cidade. Algumas editoras ficam cadastradas mesmo sem nenhum livro na estante.

Cada livro é escrito por um ou mais **autores**. Cada autor recebe um código, e a biblioteca guarda o nome e a nacionalidade dele. Um autor pode ser cadastrado antes de chegar algum livro dele.

Os **leitores** recebem uma carteirinha numerada. Deles, a biblioteca guarda o nome, a data de nascimento, um ou mais telefones e o endereço (rua, número e bairro), porque organiza a entrega de livros em casa por bairro.

Um leitor pode pegar emprestados vários livros, e o mesmo livro, com o tempo, passa pela mão de muitos leitores. O mesmo leitor pode pegar o mesmo livro mais de uma vez. Para cada empréstimo, a biblioteca anota a data em que o livro saiu, a data prevista para a devolução e a data em que ele de fato voltou (que fica em branco enquanto o livro não volta).

Cada empréstimo é registrado por um **voluntário**. Do voluntário, a biblioteca guarda um código, o nome e o telefone.
:::

Parece muita coisa? Calma. Ninguém desenha isso de uma vez. Vamos em quatro passos, cada um com uma pergunta só.

## 14.2 Passo 1: quais são as coisas? (as entidades)

**Pergunta do passo:** que coisas a biblioteca precisa lembrar, com várias ocorrências e informações próprias?

**Como fazer** (capítulo 8): grife os substantivos e aplique o **teste da gaveta**. Tem várias informações próprias? Existem vários? É entidade.

| **Substantivo** | **Teste da gaveta** | **Decisão** |
| --- | --- | --- |
| biblioteca | Existe uma só: é a dona do banco | Não é entidade |
| acervo | É o conjunto de livros, não uma coisa à parte | Não é entidade |
| livro | Código, título, ano; são muitos | **Entidade Livro** |
| editora | CNPJ, nome, cidade; são várias | **Entidade Editora** |
| autor | Código, nome, nacionalidade; são vários | **Entidade Autor** |
| leitor | Carteirinha, nome, telefones...; são muitos | **Entidade Leitor** |
| empréstimo | Tem datas próprias, mas nasce da ligação entre leitor e livro | **Aguarde o passo 2** |
| voluntário | Código, nome, telefone; são vários | **Entidade Voluntário** |
| etiqueta, lombada, carteirinha | São onde o código está escrito, não coisas com ficha própria | Não são entidades |

Resultado do passo 1: **Livro, Editora, Autor, Leitor e Voluntário**. E uma dúvida anotada: **empréstimo**.

::: {.fala .integra}
Anotar a dúvida, em vez de decidir no chute. Muito bem.
:::

## 14.3 Passo 2: como as coisas se ligam? (os relacionamentos)

**Pergunta do passo:** quais verbos ligam duas entidades?

**Como fazer** (capítulo 9): grife os verbos e veja se há entidades dos dois lados. Leia cada ligação nos dois sentidos.

| **Trecho do texto** | **Ligação** | **Leitura nos dois sentidos** |
| --- | --- | --- |
| "Todo livro **vem de** uma editora" | Editora **publica** Livro | Uma editora publica livros; um livro é publicado por uma editora |
| "Cada livro **é escrito por** um ou mais autores" | Livro **é escrito por** Autor | Um livro é escrito por autores; um autor escreve livros |
| "Um leitor pode **pegar emprestados** vários livros" | Leitor **pega emprestado** Livro | Um leitor pega livros; um livro é emprestado a leitores |
| "Cada empréstimo **é registrado por** um voluntário" | ? **registra** ? | Um voluntário registra... o quê? |

A última linha resolve a dúvida do passo 1. O voluntário registra **o empréstimo**, e o empréstimo é a ligação entre Leitor e Livro. Uma ligação que precisa se ligar a outra entidade. Além disso, "o mesmo leitor pode pegar o mesmo livro mais de uma vez": o par se repete.

São os **dois sinais** do capítulo 12. **Empréstimo vira entidade associativa**: um losango dentro de um retângulo, ligado a Leitor e a Livro, e ligado a Voluntário pelo losango **registra**.

::: {.fala .losangelo}
O empréstimo foi promovido! De losango a losango-com-retângulo! Que orgulho!
:::

## 14.4 Passo 3: quantos com quantos? (a cardinalidade)

**Pergunta do passo:** para cada ligação, quantos de um lado combinam com quantos do outro?

**Como fazer** (capítulo 10): as quatro perguntas, a partir de **uma** ocorrência de cada lado. Cada resposta vem de uma frase do texto.

**Editora publica Livro**

- Um livro pode não ter editora? "**Todo** livro vem de uma editora" → não → 1. Mais de uma? "uma editora" → não → 1. **(1,1) ao lado de Editora**.
- Uma editora pode não ter livro? "Algumas editoras ficam cadastradas **mesmo sem nenhum livro**" → sim → 0. Vários? Sim → n. **(0,n) ao lado de Livro**.
- Tipo: **1:N**.

**Livro é escrito por Autor**

- Um livro pode não ter autor? "**um ou mais** autores" → não → 1. Vários? "ou mais" → n. **(1,n) ao lado de Autor**.
- Um autor pode não ter livro? "pode ser cadastrado **antes de chegar algum livro dele**" → sim → 0. Vários? Sim → n. **(0,n) ao lado de Livro**.
- Tipo: **N:N**.

**Empréstimo (entre Leitor e Livro)**

- Um livro pode nunca ter sido emprestado? Sim (chegou agora) → 0. Vários leitores? "passa pela mão de **muitos** leitores" → n. **(0,n) ao lado de Leitor**.
- Um leitor pode nunca ter pegado nada? Sim (acabou de se cadastrar) → 0. Vários livros? "**vários** livros" → n. **(0,n) ao lado de Livro**.
- Tipo: **N:N**.

**Voluntário registra Empréstimo**

- Um empréstimo pode não ter voluntário? "**Cada** empréstimo é registrado por **um** voluntário" → não → 1. Mais de um? Não → 1. **(1,1) ao lado de Voluntário**.
- Um voluntário pode não ter registrado nenhum? Sim (voluntário novo) → 0. Vários? Sim → n. **(0,n) ao lado de Empréstimo**.
- Tipo: **1:N**.

## 14.5 Passo 4: o que se anota em cada ficha? (atributos e chaves)

**Pergunta do passo:** quais informações descrevem cada coisa e cada ligação? Qual delas é a chave?

**Como fazer** (capítulos 8, 11 e 12): use a **frase do "de"** para achar o dono; o **teste do fixa e varia** para as informações das ligações; os **tipos** para desenhar cada bolinha do jeito certo; e o **teste das três perguntas** para escolher a chave.

| **Dono** | **Atributos** | **Observações** |
| --- | --- | --- |
| Livro | **código** (chave), título, ano | O código da etiqueta é a chave, e não o título (títulos se repetem) |
| Editora | **CNPJ** (chave), nome, cidade | O CNPJ é único para cada empresa |
| Autor | **código** (chave), nome, nacionalidade | Nome não serve de chave |
| Leitor | **carteirinha** (chave), nome, data de nascimento, telefone **(1,n)**, endereço **composto** (rua, número, bairro) | Telefone: "um ou mais". Endereço dividido porque as entregas são organizadas por bairro. A idade não é guardada: é derivada |
| Voluntário | **código** (chave), nome, telefone | |
| Empréstimo | data de saída, data prevista de devolução, data de devolução **(0,1)** | Fixa e varia: as datas mudam com o leitor e com o livro; são do empréstimo. A data de devolução é opcional: fica em branco enquanto o livro não volta |

E aqui está o croqui da Vira-Página, com todas as entidades e ligações:

![O croqui completo: Editora (1,1) ligada a publica, ligada a Livro (0,n). Livro (0,n) ligado a é escrito por, ligado a Autor (1,n). Livro (0,n) ligado à entidade associativa Empréstimo, que se liga a Leitor (0,n). Empréstimo (0,n) ligado a registra, ligado a Voluntário (1,1)](imagens/p2-viragina-completo.png){width=100%}

Os atributos ficaram de fora do desenho para não poluir: eles estão todos no dicionário de dados, logo abaixo. No brModelo, você pode desenhá-los todos; o desenho só fica mais cheio.

::: {.fala .integra}
Cinco retângulos, três losangos e uma associativa. Nenhum retângulo ligado direto a outro. Nenhum nome no plural. Eu aprovo.
:::

::: {.fala .dado}
Ela disse "eu aprovo"! Alguém grava isso!
:::

## 14.6 O dicionário de dados completo

| **Entidade ou relacionamento** | **Atributo** | **Tipo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- | --- |
| Livro | código | Chave | Número da etiqueta na lombada; cada exemplar tem o seu | 1024 |
| Livro | título | Comum | Título como aparece na capa | Dom Casmurro |
| Livro | ano | Comum | Ano de publicação da edição que a biblioteca tem | 2019 |
| Editora | CNPJ | Chave | Número de registro da editora na Receita Federal | 00.000.000/0001-00 |
| Editora | nome | Comum | Nome da editora | Editora Exemplo |
| Editora | cidade | Comum | Cidade da sede da editora | São Paulo |
| Autor | código | Chave | Número dado pela biblioteca a cada autor | 77 |
| Autor | nome | Comum | Nome do autor como aparece nos livros | Machado de Assis |
| Autor | nacionalidade | Comum | País de origem do autor | Brasil |
| Leitor | carteirinha | Chave | Número único dado a cada leitor | 12 |
| Leitor | nome | Comum | Nome completo | Maria Silva |
| Leitor | data de nascimento | Comum | Dia, mês e ano de nascimento; a idade é calculada a partir dela | 15/03/1990 |
| Leitor | telefone | Multivalorado (1,n) | Telefones para contato; pelo menos um | (27) 99999-0001 |
| Leitor | endereço | Composto | Formado por rua, número e bairro | ver as partes |
| Leitor | rua | Parte de endereço | Nome da rua | Rua das Flores |
| Leitor | número | Parte de endereço | Número da casa ou do prédio | 10 |
| Leitor | bairro | Parte de endereço | Bairro, usado para organizar as entregas | Vila Nova |
| Voluntário | código | Chave | Número dado a cada voluntário | 5 |
| Voluntário | nome | Comum | Nome completo | Bruno Lima |
| Voluntário | telefone | Comum | Telefone para contato | (27) 98888-0002 |
| Empréstimo | data de saída | Comum | Dia em que o livro saiu da biblioteca | 03/03/2026 |
| Empréstimo | data prevista | Comum | Dia combinado para a devolução | 17/03/2026 |
| Empréstimo | data de devolução | Opcional (0,1) | Dia em que o livro voltou; em branco enquanto não volta | 15/03/2026 |

Repare que **Empréstimo** não tem uma chave própria no dicionário. Como ela nasceu da ligação entre Leitor e Livro, cada empréstimo é reconhecido pelo **leitor**, pelo **livro** e pela **data de saída** juntos (capítulo 12). Na Parte 3, quando o croqui virar tabelas, você vai ver como isso se escreve, e vai poder decidir se prefere dar a cada empréstimo um **número** próprio, como a carteirinha.

## 14.7 A revisão final: a lista da Dona Íntegra

Antes de entregar qualquer croqui, a Dona Íntegra passa esta lista. Use sempre:

| **Verificação** | **Capítulo** |
| --- | --- |
| Toda entidade está no **singular** e tem nome de **coisa** | 8 |
| Não há **pessoas ou objetos específicos** como entidade (Ana, Dom Casmurro) | 8 |
| Todo atributo está **preso a alguém** (retângulo ou losango) | 8 |
| Nenhum **retângulo** está ligado direto a outro retângulo | 9 |
| Nenhum **losango** está ligado a outro losango | 9 e 12 |
| Todo losango tem um **verbo** que conta a história (nada de "tem", "possui") | 9 |
| Toda linha de relacionamento tem o seu **par (mín, máx)**, do lado certo | 10 |
| Cada par foi conferido com a **leitura em voz alta** | 10 |
| Toda entidade tem uma **chave** (bolinha preta), e nenhuma chave é o nome | 11 |
| Os atributos **multivalorados** e **opcionais** estão marcados | 11 |
| Nenhum **derivado** está sendo guardado (idade, totais, "último") | 11 |
| As informações **da ligação** estão na ligação (fixa e varia) | 12 |
| Os **autorrelacionamentos** têm **papéis** | 13 |
| O **dicionário de dados** explica cada atributo, com um exemplo | 8 a 14 |

::: {.fala .losangelo}
Catorze verificações. Uma para cada capítulo. Coincidência? Eu não acredito em coincidências. Só em destino.
:::

::: {.fala .integra}
São catorze linhas porque eu queria catorze linhas.
:::

## 14.8 Desenhando no brModeloWeb

Quando quiser passar o croqui do papel para a tela, use o **brModeloWeb**, em [www.brmodeloweb.com](https://www.brmodeloweb.com). Ele é gratuito, funciona no navegador e foi feito pelo Grupo de Banco de Dados da UFSC para o ensino. Um caminho que funciona:

1. **Crie um modelo conceitual** (é o croqui; o lógico é a planta, assunto da Parte 3).
2. **Coloque primeiro os retângulos**, um para cada entidade do passo 1.
3. **Coloque os losangos** do passo 2, ligando cada um às suas entidades. Para a entidade associativa, use a peça própria da ferramenta.
4. **Escreva as cardinalidades** do passo 3 em cada linha.
5. **Pendure os atributos** do passo 4 e marque as chaves.
6. **Passe a lista da Dona Íntegra** no desenho pronto.

Os nomes dos botões podem mudar de uma versão para outra. A documentação oficial, com as instruções atualizadas, fica em [docs.brmodeloweb.com](https://docs.brmodeloweb.com).

## 14.9 Exercícios

Estes exercícios são **projetos completos**, do texto ao croqui. Faça com calma, um passo de cada vez, e só depois confira.

### Exercício 1 (guiado: os quatro passos com dicas)

> "A Horta Comunitária Raiz quer organizar os seus **canteiros** e **voluntários**. Cada canteiro tem um número, um tamanho em metros quadrados e o tipo de planta (hortaliça, erva ou flor). Cada voluntário tem um código, o nome e um ou mais telefones. Cada canteiro é cuidado por um ou mais voluntários, e cada voluntário pode cuidar de vários canteiros; há voluntários novos que ainda não cuidam de nenhum. A horta quer saber, para cada voluntário em cada canteiro, o dia da semana em que ele rega."

**Dicas:** Passo 1: duas entidades. Passo 2: um verbo. Passo 3: o texto diz "um ou mais" de um lado e "há voluntários novos que ainda não cuidam de nenhum" do outro. Passo 4: o dia da rega passa no fixa e varia?

Entregue: o croqui (desenhado no papel ou no brModelo) e o dicionário de dados.

### Exercício 2 (sozinho: três entidades)

> "O Clube de Corrida Pé na Estrada quer controlar as **provas** de que os seus **atletas** participam. Cada atleta tem um número de inscrição no clube, nome, data de nascimento e e-mail (se tiver). Cada prova tem um código, nome, data e distância em quilômetros. Cada prova é organizada por uma **empresa**, da qual o clube guarda o CNPJ, o nome e o telefone; uma empresa pode organizar várias provas. Um atleta pode correr várias provas, e uma prova tem vários atletas do clube (ou nenhum). Para cada atleta em cada prova, o clube anota o tempo de chegada."

Entregue: os quatro passos, o croqui e o dicionário de dados. Depois, passe a lista da Dona Íntegra.

### Exercício 3 (caça ao erro num croqui completo)

O Dado fez o croqui de uma pizzaria e entregou. Encontre **seis** erros:

- Retângulo **Clientes**, com as bolinhas nome, telefone 1 e telefone 2.
- Retângulo **Pizza**, com a bolinha **nome** pintada de preto, e a bolinha **preço**.
- Retângulo **Pedido**, ligado **direto** ao retângulo Pizza, sem losango.
- Losango **tem**, entre Clientes e Pedido, com **(1,1)** ao lado de Pedido e **(0,n)** ao lado de Clientes. (Regra da pizzaria: cada pedido é de um cliente só; cada cliente pode fazer vários pedidos.)
- Bolinha **idade do cliente** presa ao retângulo Clientes.

### Exercício 4 (desafio: com autorrelacionamento e especialização)

> "Uma escola de dança guarda, de cada **pessoa**, um código, o nome e o telefone. Toda pessoa é **aluna** ou **professora** (nunca as duas). Das alunas, a escola guarda a data de matrícula; das professoras, o valor da hora-aula. Cada **turma** tem um código, um estilo (forró, samba, salsa) e um horário. Cada turma é dada por uma professora; cada professora pode dar várias turmas ou nenhuma. As alunas se matriculam em turmas (uma ou mais), e uma turma pode ter muitas alunas, ou nenhuma, quando acaba de abrir. Algumas alunas foram indicadas por outras alunas; cada aluna é indicada por no máximo uma."

Entregue o croqui completo e diga: onde está a especialização? onde está o autorrelacionamento? A especialização é total ou parcial? Exclusiva ou compartilhada?

## 14.10 Gabarito comentado

::: gabarito
**Exercício 1:** Passo 1: **Canteiro** e **Voluntário**. Passo 2: Voluntário **cuida de** Canteiro. Passo 3: um canteiro é cuidado por **um ou mais** voluntários → **(1,n) ao lado de Voluntário**; um voluntário cuida de **nenhum** (os novos) **ou vários** canteiros → **(0,n) ao lado de Canteiro**. Tipo: **N:N**. Passo 4: Canteiro: **número** (chave), tamanho, tipo de planta. Voluntário: **código** (chave), nome, telefone **(1,n)**. O **dia da rega**: fixando o voluntário, muda (ele rega o canteiro 1 na segunda e o 2 na quinta); fixando o canteiro, muda (cada voluntário rega num dia); fixando os dois, é um só. É **atributo do relacionamento** cuida de.

| **Entidade ou relacionamento** | **Atributo** | **Tipo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- | --- |
| Canteiro | número | Chave | Número da placa do canteiro | 3 |
| Canteiro | tamanho | Comum | Área, em metros quadrados | 6 |
| Canteiro | tipo de planta | Comum | Hortaliça, erva ou flor | erva |
| Voluntário | código | Chave | Número dado pela horta | 21 |
| Voluntário | nome | Comum | Nome completo | Carla Dias |
| Voluntário | telefone | Multivalorado (1,n) | Telefones de contato | (27) 97777-0003 |
| cuida de | dia da rega | Comum | Dia da semana em que aquele voluntário rega aquele canteiro | segunda-feira |

Se você pensou em "tipo de planta" como especialização, boa pergunta! Mas os tipos não têm atributos nem ligações próprias: basta um atributo (capítulo 13).

**Exercício 2:** Passo 1: **Atleta**, **Prova** e **Empresa**. Passo 2: Atleta **corre** Prova; Empresa **organiza** Prova. Passo 3: **Empresa organiza Prova**: cada prova tem uma empresa (o texto diz "organizada por uma empresa") → **(1,1) ao lado de Empresa**; cada empresa organiza várias provas (e o texto não proíbe zero; se for perguntar ao clube, vale anotar) → **(0,n) ou (1,n) ao lado de Prova**. **Atleta corre Prova**: uma prova tem **vários ou nenhum** atleta do clube → **(0,n) ao lado de Atleta**; um atleta corre várias provas (e pode ter acabado de entrar no clube) → **(0,n) ao lado de Prova**. Tipo: **N:N**. Passo 4: Atleta: **número de inscrição** (chave), nome, data de nascimento, e-mail **(0,1)**. Prova: **código** (chave), nome, data, distância. Empresa: **CNPJ** (chave), nome, telefone. **Tempo de chegada**: fixa e varia mostra que é **da ligação corre**. Se o mesmo atleta pudesse correr a mesma prova duas vezes (não pode: cada prova acontece numa data), seria caso de entidade associativa. Revisão: nenhum nome no plural, nenhuma idade guardada, todas as chaves marcadas.

**Exercício 3:** 1) **Clientes** no plural: o certo é **Cliente**. 2) **telefone 1 e telefone 2**: multivalorado disfarçado; o certo é **telefone (1,n)**. 3) **Nome como chave** da Pizza: pode repetir (pizza "Especial" média e grande) e pode mudar; use um **código**. 4) **Pedido ligado direto a Pizza**: falta o losango (por exemplo, Pedido **inclui** Pizza), e provavelmente com a **quantidade** como atributo da ligação. 5) **Losango "tem"** é vago (use **faz**: Cliente faz Pedido) e as **cardinalidades estão trocadas**: "cada pedido é de um cliente" conta clientes, então **(1,1) vai ao lado de Cliente**; "cada cliente faz vários pedidos" conta pedidos, então **(0,n) vai ao lado de Pedido**. 6) **Idade do cliente** é derivada: guarde a data de nascimento (se a pizzaria precisar dela; se não, nem isso, pela LGPD).

**Exercício 4:** **Especialização:** Pessoa (código, nome, telefone) no alto; triângulo **é um tipo de**; Aluna (data de matrícula) e Professora (valor da hora-aula). É **total** ("toda pessoa é aluna ou professora") e **exclusiva** ("nunca as duas"). **Relacionamentos:** Professora **dá** Turma: **(1,1) ao lado de Professora**, **(0,n) ao lado de Turma**. Aluna **se matricula em** Turma: **(0,n) ao lado de Aluna** (turma recém-aberta pode estar vazia), **(1,n) ao lado de Turma** (aluna se matricula em uma ou mais). **Autorrelacionamento:** Aluna **indica** Aluna, com os papéis **quem indicou (0,1)** e **indicada (0,n)**. Repare que os relacionamentos se ligam às entidades **específicas** (Professora, Aluna), e não a Pessoa: só professoras dão turmas, só alunas se matriculam. É para isso que a especialização serve.
:::

## O que você aprendeu na Parte 2

- O croqui do banco é o **MER**, criado por **Peter Chen** em 1976. Ele tem quatro peças: **entidade** (retângulo), **atributo** (bolinha), **relacionamento** (losango) e **cardinalidade** (os pares).
- Os **quatro passos**: 1) as coisas (entidades); 2) as ligações (relacionamentos); 3) quantos com quantos (cardinalidade); 4) o que se anota (atributos e chaves).
- As ferramentas de cada passo: **teste da gaveta**, **leitura nos dois sentidos**, **as quatro perguntas**, **frase do "de"**, **fixa e varia** e **teste das três perguntas** da chave.
- Os casos especiais: **entidade associativa**, **autorrelacionamento** com papéis e **especialização** com herança.
- O **dicionário de dados** é a legenda do croqui, e cresce a cada capítulo.
- Antes de entregar, passe a **lista da Dona Íntegra**.

## Na próxima parte

O croqui está pronto. Mas o computador não entende retângulos e losangos: ele entende **tabelas**. Na **Parte 3: Do desenho às tabelas**, você vai aprender a **receita de tradução**: cada retângulo vira uma tabela, cada bolinha vira uma coluna, cada chave ganha um papel especial, e cada losango, dependendo da cardinalidade, vira uma coluna ou uma tabela nova. É a **planta** da casa, a etapa lógica do capítulo 5.

::: {.fala .integra}
Tabelas. Finalmente, o meu idioma nativo.
:::

::: {.fala .losangelo}
E eu? O que acontece comigo nas tabelas?
:::

::: {.fala .integra}
Você vira uma coluna, Losângelo. Às vezes, uma tabela inteira. Depende da cardinalidade.
:::

::: {.fala .losangelo}
Uma tabela inteira só para mim? Eu vou ser homenageado!
:::

## Para saber mais

O método de partir de um texto ("descrição do domínio" ou "requisitos") para chegar ao diagrama, passo a passo, é ensinado em todos os cursos de banco de dados. Estas são boas fontes para continuar praticando.

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 3 trata da construção do modelo entidade-relacionamento a partir da descrição do problema, e traz muitos exercícios.
- **UNIVERSIDADE FEDERAL DE PERNAMBUCO (UFPE), Centro de Informática.** *Construção de diagramas ER*. Reúne critérios práticos para decidir entre atributo e entidade, entre atributo e especialização, e entre relacionamento e entidade associativa. [Abrir os slides](https://www.cin.ufpe.br/~if685/ConstrucaoDiagramaER.pdf).
- **UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO (Ufes), Departamento de Informática.** *Banco de dados: modelagem conceitual*, slides de Vítor E. Silva Souza. Partem do exemplo de uma biblioteca, com livros, autores e usuários, para mostrar o caminho dos requisitos ao modelo conceitual. [Abrir os slides](https://www.inf.ufes.br/~vitorsouza/archive/2020/wp-content/uploads/academia-br-bdep-modelagem.pdf).
- **MELLO, Ronaldo dos Santos; CÂNDIDO, Carlos Henrique; NETO, Milton Bittencourt S.** brModelo: an initiative for aiding database design. *Journal of Information and Data Management*, v. 12, n. 2, 2021. [Ler o artigo](https://journals-sol.sbc.org.br/index.php/jidm/article/download/1983/1810/7461) (em inglês). Ferramenta: [www.brmodeloweb.com](https://www.brmodeloweb.com). Documentação: [docs.brmodeloweb.com](https://docs.brmodeloweb.com).
- **CHEN, Peter Pin-Shan.** The entity-relationship model: toward a unified view of data. *ACM Transactions on Database Systems*, v. 1, n. 1, p. 9-36, mar. 1976. [Ler o artigo no site do autor](https://www.csc.lsu.edu/~chen/pdf/erd-5-pages.pdf) (em inglês).
