---
titulo: Cardinalidade: as quatro perguntas
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 10
arquivo: capitulo-10.html
anterior: capitulo-9.html|Relacionamentos
proximo: capitulo-11.html|Tipos de atributo e a chave
---

Você já sabe desenhar as coisas (retângulos), as informações (bolinhas) e as ligações (losangos). Falta uma peça, a quarta do MER, e ela é a que mais confunde quem está começando. Por isso, este capítulo vai bem devagar, com um método que não tem como errar: **quatro perguntas**, sempre as mesmas, sempre na mesma ordem.

::: {.fala .dado}
Eu já sei a resposta de todas: 3, 4 ou 41!
:::

::: {.fala .integra}
Neste capítulo, as respostas possíveis são só três: zero, um e "muitos". E nenhuma delas é 41.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **4 palavras novas**: cardinalidade, cardinalidade mínima, cardinalidade máxima e o "n". Também vai aprender a dar nome aos três tipos de ligação: **um para um**, **um para muitos** e **muitos para muitos**.
:::

## 10.1 Quantos com quantos?

No capítulo 9, você viu a tabela dos pares do empréstimo: a Ana apareceu duas vezes, o Dom Casmurro também. A pergunta que ficou no ar foi: **pode?** Quantas vezes cada um pode aparecer?

Isso não é detalhe. Pense em três regras que a coordenação da Vira-Página poderia ter:

- "Cada livro vem de **uma** editora só."
- "Cada sala de leitura tem **um** voluntário coordenando, e cada voluntário coordena **no máximo uma** sala."
- "Um livro pode ter **vários** autores, e um autor pode ter escrito **vários** livros."

Repare nas palavras grifadas: uma, no máximo uma, vários. São **quantidades**. São regras sobre **quantos de um lado** podem se ligar a **quantos do outro lado**. Se o croqui não mostrar essas regras, quem construir o banco vai ter que adivinhar. E você já sabe, desde o capítulo 3, o que acontece quando cada um adivinha de um jeito.

::: {.caixa .palavra}
**📖 Palavra nova: cardinalidade**

**Cardinalidade** é a regra que diz **quantas ocorrências de uma entidade** podem se ligar a **uma ocorrência da outra**, através de um relacionamento.

Em português bem simples: **quantos com quantos**.

A palavra vem de **número cardinal**, o número que serve para contar (um, dois, três), aquele que você aprendeu na escola.
:::

## 10.2 O mínimo e o máximo

Cada regra de quantidade tem **duas partes**. Pense no elevador do prédio: a plaquinha diz "**mínimo** de 1 pessoa para funcionar, **máximo** de 8 pessoas". Duas informações: o piso e o teto.

Na cardinalidade é igual.

::: {.caixa .palavra}
**📖 Palavra nova: cardinalidade mínima**

**Cardinalidade mínima** é o **piso**: o menor número de ligações que uma ocorrência precisa ter. Ela só pode ser:

- **0** (zero): a ligação é **opcional**. A ocorrência pode existir sem nenhum par.
- **1** (um): a ligação é **obrigatória**. A ocorrência só existe se tiver pelo menos um par.
:::

::: {.caixa .palavra}
**📖 Palavra nova: cardinalidade máxima**

**Cardinalidade máxima** é o **teto**: o maior número de ligações que uma ocorrência pode ter. Ela só pode ser:

- **1** (um): no máximo um par.
- **n**: **muitos**, sem um limite fixo.
:::

::: {.caixa .palavra}
**📖 Palavra nova: o "n"**

A letrinha **n** quer dizer **"muitos"**, **"quantos forem"**, **"sem limite combinado"**. Pode ser 2, pode ser 50, pode ser 3.000. O croqui não diz o número exato porque ele não importa: importa saber que **pode ser mais de um**.

Alguns livros escrevem **N** maiúsculo, outros **M**, outros um asterisco (**\***). Todos querem dizer a mesma coisa: muitos.
:::

::: {.fala .dado}
Então o "n" pode ser 41!
:::

::: {.fala .integra}
Pode. Pode ser 3, pode ser 4, pode ser 41. Por isso ele se chama "n": para você parar de discutir o número.
:::

No croqui, o mínimo e o máximo são escritos **juntos**, entre parênteses, separados por vírgula: **(mínimo, máximo)**. Só existem **quatro combinações** possíveis:

| **Par** | **Como se lê** | **Exemplo do dia a dia** |
| --- | --- | --- |
| (0,1) | nenhum ou um | Uma pessoa e o seu passaporte: pode não ter; se tiver, é um só (válido). |
| (1,1) | exatamente um | Uma pessoa e o seu CPF: tem, e é um só. |
| (0,n) | nenhum ou muitos | Uma pessoa e os seus netos: pode não ter nenhum, pode ter vários. |
| (1,n) | um ou muitos | Um livro e os seus autores: tem pelo menos um, pode ter vários. |

## 10.3 As quatro perguntas

Agora o método. Para cada relacionamento entre duas entidades, que vamos chamar de **A** e **B**, faça **quatro perguntas**, sempre nesta ordem. Use a ligação mais simples da Vira-Página: **Editora publica Livro**.

Antes de começar, um truque: em cada pergunta, **escolha UMA ocorrência** de um lado (um livro qualquer, uma editora qualquer) e pergunte quantas do **outro** lado ela pode ter. Pensar em **uma só** é o segredo para não se perder.

### As duas primeiras perguntas: olhando a partir de um livro

Pegue **um** livro qualquer da estante. Por exemplo, o Dom Casmurro.

**Pergunta 1: "Um livro pode existir sem nenhuma editora?"** Na Vira-Página, todo livro cadastrado tem editora. Então **não pode**: o mínimo é **1**.

**Pergunta 2: "Um livro pode ter mais de uma editora?"** Pela regra da coordenação, não: cada livro vem de uma editora só. O máximo é **1**.

Resposta das duas: **(1,1)**. Esse par conta **quantas editoras** cada livro tem, então ele é escrito **ao lado de Editora**.

### As duas últimas perguntas: olhando a partir de uma editora

Agora pegue **uma** editora qualquer do cadastro.

**Pergunta 3: "Uma editora pode estar cadastrada sem nenhum livro?"** Pode: às vezes a biblioteca cadastra a editora antes de o livro chegar, ou o único livro dela foi doado para outra biblioteca. O mínimo é **0**.

**Pergunta 4: "Uma editora pode ter muitos livros?"** Claro, uma editora publica muitos livros. O máximo é **n**.

Resposta das duas: **(0,n)**. Esse par conta **quantos livros** cada editora tem, então ele é escrito **ao lado de Livro**.

![Editora ligada ao losango publica, ligado a Livro. Ao lado de Editora está escrito (1,1); ao lado de Livro, (0,n). Embaixo: Tipo 1:N](imagens/p2-card-1-n.png){width=95%}

::: {.caixa .guarde}
**💡 Guarde isto: o par fica ao lado de quem está sendo contado**

Nesta apostila, como no livro de Carlos Heuser e no brModelo, cada par fica **perto da entidade que está sendo contada**.

- O **(1,1)** ao lado de Editora conta **editoras**: "cada livro tem de 1 a 1 editora".
- O **(0,n)** ao lado de Livro conta **livros**: "cada editora tem de 0 a n livros".

Para ler, olhe o par e diga o nome da entidade que está **colada nele**: (1,1) **Editora** quer dizer "uma editora, exatamente".
:::

### A leitura completa, em voz alta

Depois das quatro perguntas, escreva as duas frases da ligação. É a prova dos nove:

- "Cada **livro** é publicado por **exatamente uma** editora."
- "Cada **editora** publica **de zero a muitos** livros."

Se as duas frases forem verdadeiras para a biblioteca, a cardinalidade está certa.

::: {.fala .losangelo}
Que lindo! Uma editora, muitos livros. Uma família numerosa, todos com o mesmo sobrenome.
:::

### O roteiro das quatro perguntas

Guarde este roteiro. Ele funciona para **qualquer** relacionamento:

| **Pergunta** | **A partir de** | **O que pergunta** | **A resposta vai** |
| --- | --- | --- | --- |
| 1 | uma ocorrência de B | Pode existir sem nenhum A? (0 ou 1) | mínimo, ao lado de **A** |
| 2 | uma ocorrência de B | Pode ter mais de um A? (1 ou n) | máximo, ao lado de **A** |
| 3 | uma ocorrência de A | Pode existir sem nenhum B? (0 ou 1) | mínimo, ao lado de **B** |
| 4 | uma ocorrência de A | Pode ter mais de um B? (1 ou n) | máximo, ao lado de **B** |

Se pode existir sem: **0**. Se não pode: **1**. Se pode ter mais de um: **n**. Se não pode: **1**.

## 10.4 Os três tipos de ligação

Depois de escrever os quatro números, olhe **só para os máximos** (o segundo número de cada par). Eles dão o **apelido** da ligação.

### Um para um (1:1)

Os **dois máximos são 1**. Cada um de um lado se liga a, no máximo, um do outro lado.

Na Vira-Página: cada sala de leitura é coordenada por **um** voluntário, e cada voluntário coordena **no máximo uma** sala (há voluntários que não coordenam sala nenhuma: eles ajudam no balcão).

![Sala ligada ao losango é coordenada por, ligado a Voluntário. Ao lado de Sala, (0,1); ao lado de Voluntário, (1,1). Embaixo: Tipo 1:1](imagens/p2-card-1-1.png){width=95%}

Leitura: "Cada **sala** é coordenada por **exatamente um** voluntário" (o (1,1) ao lado de Voluntário). "Cada **voluntário** coordena **nenhuma ou uma** sala" (o (0,1) ao lado de Sala).

### Um para muitos (1:N)

Um máximo é **1** e o outro é **n**. É o tipo mais comum de todos.

Na Vira-Página: **Editora publica Livro**, que você acabou de ver. Uma editora, muitos livros; cada livro, uma editora só.

### Muitos para muitos (N:N)

Os **dois máximos são n**. Muitos de um lado se ligam a muitos do outro.

Na Vira-Página: um livro pode ter **vários** autores (pense num livro de contos escrito por cinco pessoas), e um autor pode ter escrito **vários** livros.

![Livro ligado ao losango é escrito por, ligado a Autor. Ao lado de Livro, (0,n); ao lado de Autor, (1,n). Embaixo: Tipo N:N](imagens/p2-card-n-n.png){width=95%}

Leitura: "Cada **livro** é escrito por **um ou muitos** autores" (o (1,n) ao lado de Autor). "Cada **autor** escreveu **de zero a muitos** livros do acervo" (o (0,n) ao lado de Livro). O zero está ali porque a biblioteca pode cadastrar um autor antes de chegar algum livro dele.

::: {.caixa .guarde}
**💡 Guarde isto**

O **tipo** da ligação vem só dos **máximos**:

- 1 e 1 → **um para um** (1:1)
- 1 e n → **um para muitos** (1:N)
- n e n → **muitos para muitos** (N:N)

Os **mínimos** (0 ou 1) não mudam o tipo. Eles dizem se a ligação é **opcional** ou **obrigatória**.
:::

::: {.fala .losangelo}
Monogamia, família numerosa e... bom, o terceiro tipo é uma festa. Todo mundo dança com todo mundo.
:::

## 10.5 Quem decide os números?

Esta é a parte que surpreende: **não existe cardinalidade certa no abstrato**. Ela depende das **regras de quem usa o banco**. A mesma ligação pode ter números diferentes em lugares diferentes.

Veja **Editora publica Livro**:

- Na Vira-Página, a coordenação decidiu: "cada livro, uma editora". Então é (1,1) ao lado de Editora.
- Numa livraria especializada em livros raros, pode existir **coedição** (dois editores lançando o mesmo livro juntos). Lá, a regra seria (1,n) ao lado de Editora, e a ligação viraria muitos para muitos.

Nenhuma das duas está errada. Cada uma está certa **para o seu lugar**. Por isso, as quatro perguntas são feitas **para as pessoas** que vão usar o banco, na conversa do capítulo 5, e não respondidas de cabeça por quem desenha.

::: {.fala .integra}
Quando eu não sei a regra, eu não chuto. Eu pergunto. Depois eu exijo que cumpram.
:::

## 10.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: escrever o par do lado errado**

É o erro número um. Lembre: o par fica **ao lado da entidade que está sendo contada**. "Cada livro tem uma editora" conta **editoras**, então o (1,1) vai **ao lado de Editora**, mesmo que a pergunta tenha começado olhando para o livro.

Um aviso honesto: **outros livros e ferramentas** usam o costume contrário, ou desenham "pés de galinha" no lugar dos números. Não é que um esteja certo e outro errado: são convenções diferentes, como dirigir do lado direito ou do esquerdo. Nesta apostila seguimos sempre a de Heuser e do brModelo. Quando ler outro material, procure a legenda antes de ler os números.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: olhar para a pilha inteira**

"Uma editora pode ter um livro?" Pensando na pilha inteira de editoras, alguma tem um livro só, outra tem cinquenta... e a cabeça dá nó. Em cada pergunta, pense em **uma ocorrência só**: **esta** editora aqui, a que eu estou segurando. Quantos livros **ela** pode ter?
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: "n é um número grande"**

Não é. **n** quer dizer **mais de um, sem limite combinado**. Se um leitor pode pegar no máximo 3 livros, o croqui ainda diz **n**: o limite de 3 é uma regra que entra mais adiante, no dicionário ou na construção do banco. O croqui só quer saber: é **um** ou é **mais de um**?
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: confundir o mínimo com o tipo**

"Tem um zero, então é zero para muitos?" Não existe esse tipo. O tipo vem **só dos máximos**. (0,1) e (1,n) é um para muitos, do mesmo jeito que (1,1) e (0,n). O zero só diz que a ligação é opcional daquele lado.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 5: chutar a regra**

"Acho que cada voluntário coordena uma sala só." Acha ou sabe? Cardinalidade é regra da biblioteca. Na dúvida, **pergunte** e anote a resposta no dicionário de dados. Uma cardinalidade chutada vira uma regra errada que o banco vai cobrar de todo mundo, todos os dias.
:::

## 10.7 Exercícios

### Exercício 1 (resolvido: só acompanhe)

> "Na academia, cada **aluno** tem **um** armário só dele, e cada **armário** é de **no máximo um** aluno. Há armários vagos, e todo aluno tem armário."

Relacionamento: Aluno **usa** Armário.

- **Pergunta 1** (a partir de um armário): pode existir sem aluno? **Sim**, há armários vagos: **0**.
- **Pergunta 2** (a partir de um armário): pode ter mais de um aluno? **Não**: **1**. Par **(0,1)**, ao lado de **Aluno**.
- **Pergunta 3** (a partir de um aluno): pode existir sem armário? **Não**, todo aluno tem: **1**.
- **Pergunta 4** (a partir de um aluno): pode ter mais de um armário? **Não**: **1**. Par **(1,1)**, ao lado de **Armário**.

Desenho: **Aluno (0,1)** ◇ usa ◇ **(1,1) Armário**. Máximos 1 e 1: **um para um**.

Leitura: "Cada aluno usa exatamente um armário. Cada armário é usado por nenhum ou um aluno."

### Exercício 2 (meio resolvido: complete)

> "No pet shop, cada **animal** pertence a **um** tutor. Um **tutor** pode ter **vários** animais, e só é cadastrado quando traz pelo menos um."

Relacionamento: Tutor **cuida de** Animal.

- **Pergunta 1** (a partir de um animal): pode existir sem tutor? ____ → mínimo ____.
- **Pergunta 2** (a partir de um animal): pode ter mais de um tutor? ____ → máximo ____. Par ________, ao lado de ________.
- **Pergunta 3** (a partir de um tutor): pode existir sem animal? ____ → mínimo ____.
- **Pergunta 4** (a partir de um tutor): pode ter mais de um animal? ____ → máximo ____. Par ________, ao lado de ________.
- Tipo da ligação: ________.

### Exercício 3 (sozinho: duas entidades, um relacionamento, a cardinalidade)

> "Uma escola de idiomas guarda o nome e o e-mail de cada **professor**, e o idioma e o horário de cada **turma**. Cada turma tem **um** professor responsável. Um professor pode ser responsável por **várias** turmas, mas alguns professores só dão aulas particulares e não têm turma nenhuma."

a) Quais são as entidades e os seus atributos?

b) Qual é o relacionamento?

c) Faça as quatro perguntas e escreva as respostas.

d) Desenhe o croqui com a cardinalidade.

e) Escreva a leitura em voz alta, nos dois sentidos.

f) Qual é o tipo da ligação?

g) Monte o dicionário de dados.

### Exercício 4 (muitos para muitos)

> "Numa faculdade, cada **aluno** se matricula em **uma ou mais** disciplinas. Cada **disciplina** pode ter **muitos** alunos, mas pode acontecer de uma disciplina nova ainda não ter nenhum aluno matriculado."

Faça as quatro perguntas, escreva os pares no lugar certo e diga o tipo.

### Exercício 5 (só o tipo)

Diga apenas o tipo (1:1, 1:N ou N:N) de cada ligação, pensando no mundo real:

a) País **tem como capital** Cidade.

b) Mãe **deu à luz** Filho. (Pense em mãe biológica.)

c) Ator **atua em** Filme.

d) Carro **tem** Placa (a placa em uso hoje).

### Exercício 6 (caça ao erro)

O Dado desenhou: **Editora (0,n)** ◇ publica ◇ **(1,1) Livro**, e leu em voz alta: "cada editora publica muitos livros". A Dona Íntegra devolveu o desenho com um bilhete: "A leitura está certa. O desenho, não." Explique o que o Dado errou e como fica o desenho correto.

## 10.8 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que a regra "há armários vagos" deu o **zero**, e a regra "todo aluno tem armário" deu o **um**. Cada frase da regra vira um número.

**Exercício 2:** Pergunta 1: **não** pode existir sem tutor → mínimo **1**. Pergunta 2: **não** pode ter mais de um → máximo **1**. Par **(1,1)**, ao lado de **Tutor**. Pergunta 3: **não**, o tutor só é cadastrado quando traz um animal → mínimo **1**. Pergunta 4: **sim**, vários animais → máximo **n**. Par **(1,n)**, ao lado de **Animal**. Tipo: **um para muitos** (1:N).

**Exercício 3:** a) **Professor**: nome e e-mail. **Turma**: idioma e horário. b) Professor **é responsável por** Turma. c) Pergunta 1 (a partir de uma turma): pode existir sem professor? Não → 1. Pergunta 2: pode ter mais de um? Não → 1. Par **(1,1)** ao lado de **Professor**. Pergunta 3 (a partir de um professor): pode existir sem turma? Sim (os que só dão aula particular) → 0. Pergunta 4: pode ter várias? Sim → n. Par **(0,n)** ao lado de **Turma**. d) **Professor (1,1)** ◇ é responsável por ◇ **(0,n) Turma**. e) "Cada turma tem exatamente um professor responsável. Cada professor é responsável por nenhuma ou muitas turmas." f) **Um para muitos** (1:N). g) Uma resposta possível:

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Professor | nome | Nome completo do professor | Lúcia Prado |
| Professor | e-mail | Endereço de e-mail para contato | lucia@escola.exemplo |
| Turma | idioma | Idioma ensinado na turma | Espanhol |
| Turma | horário | Dia da semana e hora da aula | Terça, 19h |

Se você quis anotar a regra "cada turma tem um professor responsável" no dicionário, excelente ideia: na Parte 3 o dicionário ganha um espaço para as regras.

**Exercício 4:** Pergunta 1 (a partir de uma disciplina): pode existir sem aluno? Sim (disciplina nova) → 0. Pergunta 2: pode ter vários alunos? Sim → n. Par **(0,n)** ao lado de **Aluno**. Pergunta 3 (a partir de um aluno): pode existir sem disciplina? Não ("uma ou mais") → 1. Pergunta 4: pode ter várias? Sim → n. Par **(1,n)** ao lado de **Disciplina**. Desenho: **Aluno (0,n)** ◇ se matricula em ◇ **(1,n) Disciplina**. Tipo: **muitos para muitos** (N:N).

**Exercício 5:** a) **1:1**: cada país tem uma capital, e cada cidade é capital de no máximo um país. b) **1:N**: uma mãe pode ter vários filhos; cada filho tem uma mãe biológica. c) **N:N**: um ator atua em vários filmes; um filme tem vários atores. d) **1:1**: cada carro tem uma placa em uso, e cada placa está em um carro só. Se em alguma você pensou diferente e soube explicar a regra que imaginou, ótimo: lembre que a cardinalidade depende da regra.

**Exercício 6:** o Dado trocou os lados. A frase "cada editora publica muitos livros" conta **livros**, então o **(0,n)** tem que ficar ao lado de **Livro**. E "cada livro tem uma editora" conta **editoras**, então o **(1,1)** fica ao lado de **Editora**. Correto: **Editora (1,1)** ◇ publica ◇ **(0,n) Livro**. Do jeito que o Dado desenhou, o croqui diria que cada livro tem muitas editoras e cada editora publica exatamente um livro: o contrário da regra.
:::

## O que você aprendeu

- **Cardinalidade** é a regra de **quantos com quantos** numa ligação.
- Ela tem duas partes: **mínimo** (0 = opcional, 1 = obrigatório) e **máximo** (1 ou **n**, que quer dizer muitos).
- Escreve-se **(mínimo, máximo)**: só existem quatro pares, (0,1), (1,1), (0,n) e (1,n).
- **As quatro perguntas:** a partir de **uma** ocorrência de cada lado, pergunte "pode existir sem?" e "pode ter mais de um?".
- Nesta apostila (como em Heuser e no brModelo), **o par fica ao lado da entidade que está sendo contada**.
- O **tipo** vem só dos máximos: **1:1**, **1:N** ou **N:N**.
- A cardinalidade **depende das regras de quem usa o banco**. Na dúvida, pergunte.

## No próximo capítulo

Lembra das bolinhas pretas do capítulo 8? Elas ficaram esperando explicação. No **Capítulo 11: Tipos de atributo e a chave**, você vai descobrir que nem todo atributo é igual: há os que se dividem em pedaços, os que podem ter vários valores, os que podem ficar vazios, os que se calculam sozinhos. E vai conhecer a bolinha mais importante de todas: a **chave**, que impede que duas fichas se confundam.

::: {.fala .integra}
A chave. Finalmente alguém vai falar da minha ferramenta de trabalho favorita.
:::

## Para saber mais

A ideia de cardinalidade com mínimo e máximo, e o costume de escrever o par ao lado da entidade contada, seguem o livro de Heuser, que é a base da notação do brModelo. Os materiais abaixo mostram o assunto com outros exemplos.

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 2 apresenta a cardinalidade máxima e a mínima, com a notação (mínimo, máximo) usada nesta apostila.
- **UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO (Ufes), Departamento de Informática.** *Banco de dados: modelagem conceitual*, slides de Vítor E. Silva Souza, adaptados de Heuser. Define a cardinalidade como o número de ocorrências de uma entidade que podem estar associadas por um relacionamento, e explica que o mínimo é 0 (opcional) ou 1 (obrigatório). [Abrir os slides](https://www.inf.ufes.br/~vitorsouza/archive/2020/wp-content/uploads/academia-br-bdep-modelagem.pdf).
- **UNIVERSIDADE DE SÃO PAULO (USP), e-Disciplinas.** *Engenharia de Software, aula 7: diagrama entidade-relacionamento*. Mostra os relacionamentos 1:1, 1:N e N:N com pares como (1,1) e (0,1). [Abrir a aula](https://edisciplinas.usp.br/pluginfile.php/5769869/mod_resource/content/1/ENGSOFT_Aula_07.pdf).
- **UNIVERSIDADE FEDERAL DE PERNAMBUCO (UFPE), Centro de Informática.** *Modelagem conceitual*. Apresenta a cardinalidade como a quantidade mínima e máxima de ocorrências numa ligação, e lembra que a representação pode variar entre autores. [Abrir os slides](https://www.cin.ufpe.br/~asf2/gdi/material/ModelagemConceitual_if685.pdf).
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 3 apresenta as mesmas ideias com outra convenção de desenho. Bom para comparar e treinar a leitura das legendas.
