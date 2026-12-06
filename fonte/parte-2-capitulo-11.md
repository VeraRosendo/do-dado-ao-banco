---
titulo: Tipos de atributo e a chave
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 11
arquivo: capitulo-11.html
anterior: capitulo-10.html|Cardinalidade: as quatro perguntas
proximo: capitulo-12.html|Quando a informação é da ligação
---

No capítulo 8, todos os atributos pareciam iguais: uma bolinha, um traço, um nome. Mas pense na ficha de um leitor de verdade. O nome todo mundo tem, e é um só. Telefone, tem gente que tem dois. Apelido, nem todo mundo tem. O endereço é feito de vários pedaços: rua, número, bairro. E a idade? Essa nem precisa ser anotada: dá para calcular.

Cada um desses casos é um **tipo de atributo**, e cada tipo tem o seu jeito de ser desenhado. No fim do capítulo, vem a bolinha mais importante de todas: a **chave**.

::: {.fala .integra}
Este é o meu capítulo preferido. Nele se decide quem é quem. Sem chave, eu não consigo trabalhar.
:::

::: {.fala .dado}
Ela fala de chave com o mesmo carinho que eu falo de pão de queijo.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **6 palavras novas**: atributo opcional, atributo multivalorado, atributo composto, atributo derivado, chave (ou identificador) e chave composta. Parece muito, mas cada uma é só um jeito diferente de preencher um campo da ficha.
:::

Veja, primeiro, a ficha completa do Leitor, com todos os tipos que vamos estudar:

![Retângulo Leitor com sete atributos: carteirinha (bolinha preta), nome, data de nascimento, telefone (1,n), apelido (0,1) e endereço (composto), que por sua vez tem três bolinhas próprias: rua, número e bairro](imagens/p2-tipos-atributo.png){width=95%}

Agora, um tipo de cada vez.

## 11.1 O atributo comum: um campo, um valor, sempre preenchido

O **nome** do leitor é o caso mais comum: todo leitor tem, e tem **um só**. Esse é o jeito "normal" de um atributo, e por isso o brModelo não escreve nada ao lado dele. Quando não há número ao lado da bolinha, leia assim: **obrigatório e um só**.

Se quiser usar a linguagem do capítulo 10: é como se ele tivesse cardinalidade **(1,1)**. Mínimo 1 (todo leitor tem nome), máximo 1 (um nome só). Como é o caso mais comum, não se escreve: fica subentendido.

::: {.fala .losangelo}
Atributo também tem cardinalidade? Eu sabia que o amor estava em toda parte!
:::

## 11.2 O atributo opcional: pode ficar em branco

Nem todo leitor tem **apelido**. A Ana é "Aninha", mas o Pedro é só Pedro. O campo apelido pode ficar **vazio** sem que a ficha esteja errada.

::: {.caixa .palavra}
**📖 Palavra nova: atributo opcional**

**Atributo opcional** é aquele que **pode ficar em branco**. No brModelo, ele leva o par **(0,1)** ao lado do nome: mínimo zero (pode não ter), máximo um (se tiver, é um só).

Na Vira-Página: **apelido (0,1)**.
:::

Pergunta para decidir: **"Existe algum leitor de verdade que não tem isso?"** Se existe, o atributo é opcional. Na dúvida, pergunte para a biblioteca: talvez ela **exija** o dado (o telefone, por exemplo, para avisar sobre atrasos).

## 11.3 O atributo multivalorado: pode ter vários

O **telefone** é diferente. Tem leitor com um telefone só, tem leitor com celular e telefone fixo, tem leitor que deixa o número da filha para recados. O mesmo leitor pode ter **vários** valores no mesmo campo.

::: {.caixa .palavra}
**📖 Palavra nova: atributo multivalorado**

**Atributo multivalorado** é aquele que **pode ter mais de um valor** para a mesma ocorrência. "Multi" quer dizer vários; "valorado", com valores.

No brModelo, ele leva um par com máximo **n**: **(1,n)** se for obrigatório ter pelo menos um, **(0,n)** se puder não ter nenhum.

Na Vira-Página: **telefone (1,n)**: todo leitor deixa pelo menos um, e pode deixar vários.
:::

Por que não criar, simplesmente, os campos "telefone 1" e "telefone 2"? Porque um dia vai aparecer alguém com **três** telefones, e não haverá onde anotar. Ou, ao contrário, a maioria das fichas terá o "telefone 2" vazio, desperdiçando espaço. Marcar o atributo como multivalorado deixa a decisão para a hora certa: na Parte 3, você vai ver que ele ganha uma **tabela só dele**, onde cabem quantos telefones forem.

::: {.fala .dado}
Eu tenho três telefones: um para cada número que eu posso ser. O do 3, o do 4 e o do 41.
:::

::: {.fala .integra}
Anotado como multivalorado. Não me peça para escolher o favorito.
:::

## 11.4 O atributo composto: feito de pedaços

O **endereço** é um atributo especial: ele é feito de **pedaços** que fazem sentido sozinhos. Rua, número, bairro. Se a Vira-Página quiser saber **quantos leitores moram na Vila Nova**, ela precisa olhar só o pedaço "bairro". Se o endereço estiver escrito tudo junto ("Rua das Flores, 10, Vila Nova"), essa conta fica difícil, e você já sabe do capítulo 3 o que acontece: cada um escreve de um jeito.

::: {.caixa .palavra}
**📖 Palavra nova: atributo composto**

**Atributo composto** é aquele **formado por outros atributos menores**, que fazem sentido sozinhos.

No brModelo, ele é desenhado como uma bolinha que tem as **suas próprias bolinhas** penduradas.

Na Vira-Página: **endereço**, composto por **rua**, **número** e **bairro**.
:::

Pergunta para decidir: **"Algum dia alguém vai precisar de um pedaço sozinho?"** Se a biblioteca nunca vai procurar por bairro, nem separar por rua, o endereço pode ser um atributo comum, escrito inteiro. Se vai, divida.

Outros exemplos do dia a dia: **nome completo** (nome e sobrenome, quando é preciso pôr em ordem alfabética pelo sobrenome), **data e hora** de um evento, **telefone** com DDD separado (para saber de que região é cada leitor).

## 11.5 O atributo derivado: o que se calcula

Lembra do capítulo 1? A Dona Íntegra cruzou os braços quando o Dado quis anotar a **idade** do leitor. A idade muda todo ano, e a ficha ficaria errada sem ninguém perceber. Ela pediu a **data de nascimento**, que nunca muda, e da qual se **calcula** a idade sempre que for preciso.

Agora essa esperteza ganha nome.

::: {.caixa .palavra}
**📖 Palavra nova: atributo derivado**

**Atributo derivado** é aquele cujo valor **pode ser calculado** a partir de outros atributos. Ele "deriva" (nasce) de outro dado.

Na Vira-Página: a **idade** é derivada da **data de nascimento**. A **quantidade de livros emprestados** de um leitor é derivada da contagem dos empréstimos dele.
:::

Regra de ouro: **guarde o dado de origem, calcule o derivado**. No croqui, a idade nem precisa aparecer. Se você quiser registrá-la para ninguém esquecer que ela existe, anote no dicionário de dados: "idade: **calculada** a partir da data de nascimento; não é guardada".

Alguns livros, como o de Elmasri e Navathe, desenham o atributo derivado com uma linha **tracejada**, para avisar que ele não é guardado. No brModelo, não encontrei um desenho próprio para isso; por isso, aqui a informação vai para o dicionário.

::: {.fala .integra}
Viu, Dado? Eu disse no capítulo 1 que isso ia voltar.
:::

::: {.fala .dado}
Ela guarda tudo. Até as broncas. Principalmente as broncas.
:::

## 11.6 A chave: o que diferencia uma ficha de todas as outras

Agora a bolinha preta. Imagine que a Vira-Página tem duas leitoras chamadas **Maria Silva**. As duas moram na Vila Nova. Uma delas devolveu o livro; a outra está com ele atrasado. Quando o voluntário for ligar cobrando, **qual Maria ele procura**?

Para isso existe a carteirinha. A primeira Maria Silva tem a carteirinha **12**; a segunda, a **47**. Pelo número, não tem confusão.

::: {.caixa .palavra}
**📖 Palavra nova: chave (ou identificador)**

**Chave** é o atributo cujo valor **nunca se repete** entre duas ocorrências da mesma entidade. Ele serve para **apontar uma ficha só**, sem chance de confusão.

Também se chama **identificador**, porque identifica cada ocorrência. No brModelo, ele é a **bolinha pintada de preto**.

Na Vira-Página: **carteirinha** (Leitor), **código** (Livro), **CNPJ** (Editora).
:::

### O teste das três perguntas

Para saber se um atributo serve como chave, faça três perguntas. Ele precisa passar nas três:

| **Pergunta** | **A chave precisa...** | **Por quê** |
| --- | --- | --- |
| 1. Pode **repetir**? | ...**nunca** repetir | Senão, duas fichas ficam com o mesmo número, e a confusão volta |
| 2. Pode **mudar**? | ...**quase nunca** mudar | Se ela mudar, todo lugar que a usava fica apontando para o nada |
| 3. Pode ficar **vazia**? | ...**nunca** ficar vazia | Uma ficha sem chave não pode ser apontada |

Veja os candidatos a chave do Leitor:

| **Candidato** | **Repete?** | **Muda?** | **Fica vazio?** | **Serve como chave?** |
| --- | --- | --- | --- | --- |
| nome | **Sim**: existem duas Marias Silva | Pode (casamento, nome social) | Não | **Não** |
| telefone | **Pode**: irmãos dividem o fixo de casa | **Sim**: troca-se de número | Não | **Não** |
| e-mail | Raramente | **Sim**: troca-se de e-mail | **Pode**: nem todo leitor tem | **Não** |
| carteirinha | **Nunca**: a biblioteca dá um número novo a cada leitor | **Nunca** | **Nunca** | **Sim** |

::: {.caixa .guarde}
**💡 Guarde isto**

**Nome nunca é uma boa chave.** Sempre existe outra Maria Silva.

Quando nenhum atributo natural passa no teste, **invente um número**: carteirinha, código, matrícula. É isso que as escolas, os hospitais e as bibliotecas fazem há muito tempo.
:::

### E o CPF?

O CPF passaria no teste das três perguntas: não repete, não muda, não fica vazio (para quem tem). Mas ele traz uma pergunta mais importante: **a biblioteca precisa mesmo dele?**

O CPF é um **dado pessoal** muito procurado por golpistas. A **Lei Geral de Proteção de Dados Pessoais (LGPD)**, a Lei nº 13.709, de 2018, tem um princípio chamado **necessidade**: só se deve tratar o **mínimo de dados pessoais necessário** para a finalidade. Uma biblioteca comunitária empresta livros: para isso, a carteirinha resolve, sem guardar um documento que, se vazar, pode causar prejuízo ao leitor.

::: {.fala .integra}
Dado que não precisa ser guardado não pode vazar. É a segurança mais barata que existe.
:::

### A pegadinha do ISBN

Todo livro publicado no Brasil costuma ter um **ISBN**: um número de 13 dígitos, atribuído pela Agência Brasileira do ISBN, que identifica **a edição** de uma obra (título, autor, país, editora e edição). Parece a chave perfeita para Livro, não parece?

Agora imagine que a Vira-Página recebeu de doação **dois exemplares** do mesmo Dom Casmurro, da mesma edição. Os dois têm **o mesmo ISBN**. A Ana pegou um; o outro está na estante. Se a chave fosse o ISBN, o banco não saberia **qual dos dois** está com a Ana.

Por isso, a Vira-Página usa o **código** da etiqueta colada na lombada: cada exemplar ganha o seu, mesmo que os dois sejam iguais por dentro. O ISBN pode continuar na ficha, como um atributo comum, mas **não serve como chave** para os exemplares.

::: {.fala .losangelo}
Gêmeos idênticos! Mesmo rosto, mesmo ISBN, destinos diferentes. Que drama!
:::

### Quando um atributo sozinho não basta: chave composta

Às vezes, nenhum atributo sozinho diferencia as fichas, mas **dois juntos** diferenciam. Pense nos apartamentos de um condomínio com vários blocos: existe o apartamento 101 do bloco A e o 101 do bloco B. O número sozinho repete; o bloco sozinho também. Mas **bloco + número** nunca repete.

::: {.caixa .palavra}
**📖 Palavra nova: chave composta**

**Chave composta** é uma chave formada por **dois ou mais atributos juntos**. Separados, eles podem repetir; juntos, nunca.

No brModelo, todos os atributos que fazem parte da chave ficam com a bolinha preta.
:::

Na prática, quando a chave composta fica complicada, muita gente prefere **inventar um código** simples, como a carteirinha. Os dois caminhos estão certos; o código costuma dar menos trabalho.

## 11.7 O dicionário de dados cresce

Com tantos tipos, o dicionário de dados ganha uma coluna nova: **Tipo**. Ela diz, em palavras, o que o desenho mostra com bolinhas e parênteses.

| **Entidade** | **Atributo** | **Tipo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- | --- |
| Leitor | carteirinha | Chave | Número único dado pela biblioteca a cada leitor | 12 |
| Leitor | nome | Comum | Nome completo do leitor | Maria Silva |
| Leitor | data de nascimento | Comum | Dia, mês e ano de nascimento (a idade é calculada a partir dela) | 15/03/1990 |
| Leitor | telefone | Multivalorado (1,n) | Telefones para contato; pelo menos um | (27) 99999-0001 |
| Leitor | apelido | Opcional (0,1) | Como o leitor gosta de ser chamado | Aninha |
| Leitor | endereço | Composto | Onde o leitor mora, dividido em rua, número e bairro | ver abaixo |
| Leitor | rua | Parte de endereço | Nome da rua | Rua das Flores |
| Leitor | número | Parte de endereço | Número da casa ou do prédio | 10 |
| Leitor | bairro | Parte de endereço | Bairro, escrito sempre do mesmo jeito | Vila Nova |
| Leitor | idade | Derivado | Calculada a partir da data de nascimento; **não é guardada** | 36 |

## 11.8 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: o nome como chave**

É a mais comum de todas. "Ninguém aqui tem o mesmo nome." Por enquanto. Numa cidade inteira, sempre aparece outra Maria Silva, outro José Santos. E nome muda: casamento, divórcio, nome social. Nome é para chamar a pessoa, não para identificar a ficha.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: telefone 1, telefone 2, telefone 3**

Criar vários campos numerados para o mesmo tipo de informação é o sinal clássico de um **atributo multivalorado disfarçado**. Desenhe um atributo só, com **(1,n)** ou **(0,n)**, e deixe a solução para a Parte 3.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: guardar a idade**

Já caiu no capítulo 1, e cai de novo. Idade, tempo de casa, quantidade de empréstimos: tudo isso **se calcula**. Guarde a origem (data de nascimento, data de entrada, os empréstimos) e calcule na hora.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: ISBN como chave do exemplar**

O ISBN identifica a **edição**, não o **exemplar**. Dois livros iguais na estante têm o mesmo ISBN. Se a biblioteca precisa saber qual exemplar está com quem, a chave é o código da etiqueta.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 5: dividir tudo em pedaços**

Composto é útil quando **alguém vai usar o pedaço**. Dividir o nome em "primeiro nome", "nome do meio", "último sobrenome" sem que ninguém precise disso só complica o preenchimento. Pergunte antes: alguém vai procurar, ordenar ou contar por esse pedaço?
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 6: guardar documento que não precisa**

Pedir CPF, RG e data de nascimento "porque sempre pediram" não é boa prática. A LGPD pede o mínimo necessário. Antes de criar um atributo com dado pessoal, pergunte: **para que** a biblioteca precisa disso?
:::

## 11.9 Exercícios

### Exercício 1 (resolvido: só acompanhe)

> "A escola de música quer guardar, de cada **aluno**: a matrícula (número dado pela escola), o nome, a data de nascimento, os telefones dos responsáveis (pelo menos um), o nome social (se o aluno usar) e o endereço, porque organiza caronas por bairro."

| **Atributo** | **Tipo** | **Por quê** |
| --- | --- | --- |
| matrícula | Chave | Número dado pela escola: não repete, não muda, nunca fica vazio |
| nome | Comum | Todo aluno tem um nome |
| data de nascimento | Comum | Todo aluno tem; a idade será calculada (derivada) |
| telefone do responsável | Multivalorado (1,n) | "Pelo menos um", e podem ser vários |
| nome social | Opcional (0,1) | "Se o aluno usar": pode ficar vazio |
| endereço | Composto (rua, número, bairro) | A escola organiza caronas **por bairro**: precisa do pedaço |

### Exercício 2 (meio resolvido: complete)

> "Uma clínica veterinária guarda, de cada **animal**: um código dado pela clínica, o nome, a espécie, a data de nascimento (quando o tutor sabe), as vacinas já tomadas (pode ser nenhuma, pode ser várias) e o peso de hoje."

| **Atributo** | **Tipo** |
| --- | --- |
| código | ________ |
| nome | Comum |
| espécie | ________ |
| data de nascimento | ________ |
| vacina | ________ |
| peso | Comum |

### Exercício 3 (sozinho: duas entidades, um relacionamento e os tipos)

> "Uma feira de artesanato quer controlar as suas **barracas** e os **artesãos**. Cada barraca tem um número pintado no chão e um tamanho. Cada artesão tem um código dado pela feira, nome, um ou mais telefones, o perfil numa rede social (se tiver) e o endereço completo, porque a feira manda convites pelo correio separados por cidade. Cada barraca é ocupada por um artesão; cada artesão ocupa no máximo uma barraca, e há artesãos na lista de espera, sem barraca."

a) Quais são as entidades e o relacionamento?

b) Escreva a cardinalidade (as quatro perguntas).

c) Classifique cada atributo (comum, chave, opcional, multivalorado, composto).

d) Qual é a chave de cada entidade?

e) Monte o dicionário de dados com a coluna **Tipo**.

### Exercício 4 (serve como chave?)

Para cada caso, diga se o atributo serve como chave e por quê, usando o teste das três perguntas:

a) A **placa** de um carro, para a entidade Carro de um estacionamento.

b) O **e-mail** de um cliente de uma loja virtual que exige e-mail para comprar.

c) O **nome do prato** num cardápio de restaurante.

d) O **número da mesa** de um restaurante, para a entidade Mesa.

### Exercício 5 (derivado ou não?)

Quais destes atributos são **derivados**? De onde eles podem ser calculados?

a) Valor total de um pedido (o pedido tem os itens com preço e quantidade).

b) Data de nascimento de um cliente.

c) Quantidade de alunos numa turma.

d) Tempo de casa de um funcionário (a empresa guarda a data de admissão).

### Exercício 6 (caça ao erro)

O Dado montou a ficha de Livro assim:

- **título** com bolinha preta (é a chave).
- **autor 1**, **autor 2** e **autor 3**.
- **idade do livro** (quantos anos desde a publicação).
- **ISBN** como chave, no lugar do título, "para resolver".

Encontre os problemas e diga como corrigir cada um.

## 11.10 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare como cada palavra do texto entregou o tipo: "número dado pela escola" → chave; "pelo menos um" → (1,n); "se o aluno usar" → opcional; "organiza caronas por bairro" → composto.

**Exercício 2:** código: **chave** (dado pela clínica). Espécie: **comum** (todo animal tem uma). Data de nascimento: **opcional (0,1)** ("quando o tutor sabe": pode ficar vazia). Vacina: **multivalorado (0,n)** ("pode ser nenhuma, pode ser várias"). Uma observação sobre o peso: "peso de hoje" é comum, mas, se a clínica quiser acompanhar a **evolução** do peso ao longo do tempo, ele vai precisar de outra solução. Guarde essa ideia para o capítulo 12.

**Exercício 3:** a) Entidades: **Barraca** e **Artesão**. Relacionamento: Artesão **ocupa** Barraca. b) Pergunta 1 (a partir de uma barraca): pode existir sem artesão? O texto diz que cada barraca é ocupada por um artesão → 1. Pergunta 2: mais de um? Não → 1. Par **(1,1)** ao lado de **Artesão**. Pergunta 3 (a partir de um artesão): pode existir sem barraca? Sim, lista de espera → 0. Pergunta 4: mais de uma? Não, no máximo uma → 1. Par **(0,1)** ao lado de **Barraca**. Tipo: **1:1**. c) Barraca: número (chave), tamanho (comum). Artesão: código (chave), nome (comum), telefone (multivalorado **(1,n)**), perfil na rede social (opcional **(0,1)**), endereço (composto: rua, número, bairro, **cidade**, CEP). d) Barraca: **número**. Artesão: **código**. e) Uma resposta possível:

| **Entidade** | **Atributo** | **Tipo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- | --- |
| Barraca | número | Chave | Número pintado no chão | 14 |
| Barraca | tamanho | Comum | Medida da barraca, em metros | 2 x 2 |
| Artesão | código | Chave | Número dado pela feira | 230 |
| Artesão | nome | Comum | Nome completo | Rosa Lima |
| Artesão | telefone | Multivalorado (1,n) | Telefones de contato | (27) 96666-0004 |
| Artesão | rede social | Opcional (0,1) | Endereço do perfil, se tiver | @rosaartes |
| Artesão | endereço | Composto | Rua, número, bairro, cidade e CEP | ver as partes |
| Artesão | cidade | Parte de endereço | Cidade onde mora (usada para separar os convites) | Vila Velha |

O endereço foi dividido porque a feira separa os convites **por cidade**: alguém vai usar o pedaço.

**Exercício 4:** a) **Sim**, em geral: a placa não repete, quase nunca muda e todo carro tem. (Se o estacionamento atender carros sem placa, como veículos novos, ela falharia na terceira pergunta.) b) **Pode servir**, mas com cuidado: não repete e não fica vazio (a loja exige), mas **muda** quando o cliente troca de e-mail. Muitas lojas preferem um código de cliente. c) **Não**: um restaurante pode ter "Salada da casa" no almoço e no jantar com preços diferentes, e o nome pode mudar no cardápio novo. d) **Sim**: cada mesa tem um número só, que não muda e não fica vazio.

**Exercício 5:** a) **Derivado**: soma de preço vezes quantidade de cada item. b) **Não** é derivado: é o dado de origem (dela se calcula a idade). c) **Derivado**: contagem dos alunos ligados à turma. d) **Derivado**: diferença entre hoje e a data de admissão.

**Exercício 6:** 1) **Título como chave**: títulos repetem (existem vários livros chamados "Poemas") e dois exemplares do mesmo livro têm o mesmo título. Use o **código** da etiqueta. 2) **autor 1, autor 2, autor 3**: atributo multivalorado disfarçado. Desenhe um só, **autor (1,n)**. Melhor ainda: como o autor tem informações próprias (nome, nacionalidade), ele vira **entidade**, ligada a Livro (você viu esse N:N no capítulo 10). 3) **Idade do livro**: é derivada. Guarde o **ano de publicação** e calcule. 4) **ISBN como chave**: identifica a edição, não o exemplar; dois Dom Casmurros iguais teriam o mesmo ISBN. O ISBN pode ficar como atributo comum; a chave é o código.
:::

## O que você aprendeu

- **Comum:** um valor, sempre preenchido. Não leva número ao lado.
- **Opcional (0,1):** pode ficar em branco. Ex.: apelido.
- **Multivalorado (1,n) ou (0,n):** pode ter vários valores. Ex.: telefone. Nunca crie "telefone 1, telefone 2".
- **Composto:** feito de pedaços úteis sozinhos. Ex.: endereço (rua, número, bairro).
- **Derivado:** se calcula a partir de outro. Ex.: idade. Guarde a origem, calcule o derivado.
- **Chave (identificador):** nunca repete, quase nunca muda, nunca fica vazia. Bolinha **preta**. Nome **nunca** é boa chave.
- **Chave composta:** dois ou mais atributos que, juntos, nunca repetem.
- O **ISBN** identifica a edição, não o exemplar. O **CPF** só deve ser pedido se for necessário (princípio da necessidade, LGPD).

## No próximo capítulo

Tem uma informação que ficou sem casa até agora: a **data do empréstimo**. Ela não é do leitor (a Ana pegou vários livros, em datas diferentes). Também não é do livro (o Dom Casmurro foi emprestado várias vezes). Então, de quem é? No **Capítulo 12: Quando a informação é da ligação**, você vai descobrir que algumas informações moram **no losango**, e que, às vezes, o losango cresce tanto que vira uma entidade.

::: {.fala .losangelo}
Uma informação que pertence ao casal, e não a nenhum dos dois sozinho. Que romântico!
:::

## Para saber mais

Os tipos de atributo e o identificador estão em todos os livros de modelagem. A notação com pares ao lado do atributo é a de Heuser e do brModelo.

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 2 apresenta atributo opcional, multivalorado, composto e o identificador de entidade, com a notação do brModelo.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 3 apresenta os atributos compostos, multivalorados e derivados, com o exemplo clássico da idade calculada a partir da data de nascimento, e a chave de entidade.
- **UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO (Ufes), Departamento de Informática.** *Banco de dados: modelagem conceitual*, slides de Vítor E. Silva Souza. Mostra o atributo multivalorado com cardinalidade e o identificador de entidade. [Abrir os slides](https://www.inf.ufes.br/~vitorsouza/archive/2020/wp-content/uploads/academia-br-bdep-modelagem.pdf).
- **BRASIL.** Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). O artigo 6º, inciso III, define o princípio da **necessidade**: limitar o tratamento ao mínimo necessário para a finalidade. [Ler a lei no site do Planalto](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm).
- **CÂMARA BRASILEIRA DO LIVRO (CBL), Agência Brasileira do ISBN.** *Manual do usuário ISBN*. São Paulo, 2020. Explica que o ISBN tem 13 números, que indicam o título, o autor, o país, a editora e a edição de uma obra. [Abrir o manual](https://www.cblservicos.org.br/isbn/manual/manual-ISBN.pdf).
