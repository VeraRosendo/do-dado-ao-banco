---
titulo: Relacionamentos
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 9
arquivo: capitulo-9.html
anterior: capitulo-8.html|Entidades e atributos
proximo: capitulo-10.html|Cardinalidade: as quatro perguntas
---

No capítulo anterior, as entidades chegaram ao salão: Leitor, Livro e Editora, cada uma com os seus atributos. Mas ficaram paradas, cada uma no seu canto. Um banco de dados onde nada se liga a nada é como uma agenda de telefones sem nenhum telefone: tem nomes, mas não serve para ligar para ninguém.

Neste capítulo, as entidades vão se conhecer.

::: {.fala .losangelo}
Este é o capítulo mais importante da apostila inteira.
:::

::: {.fala .integra}
Ele disse isso de todos os capítulos em que aparece.
:::

::: {.fala .losangelo}
E sempre foi verdade!
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **2 palavras novas**: relacionamento e ocorrência de relacionamento. Também vai aprender a **ler** uma ligação em voz alta, nos dois sentidos, e a achar num texto a palavra que denuncia uma ligação.
:::

## 9.1 Ligações do dia a dia

Pense nas frases que você fala sem perceber:

- "A Ana **pegou emprestado** o Dom Casmurro."
- "A Editora Exemplo **publicou** esse livro."
- "O Bruno **coordena** a sala de leitura."

Em cada frase, há **duas coisas** e uma **ação** que liga uma à outra. A Ana e o livro, ligados por "pegou emprestado". A editora e o livro, ligados por "publicou". A ação é a cola.

No banco de dados é igual. Não basta saber quem são os leitores e quais são os livros: a biblioteca precisa saber **quem pegou qual livro**. Essa cola tem nome.

::: {.caixa .palavra}
**📖 Palavra nova: relacionamento**

**Relacionamento** é uma **ligação** entre entidades, que a biblioteca precisa lembrar. Ele quase sempre nasce de um **verbo**: publica, pega emprestado, coordena, escreve.

No croqui, o relacionamento é desenhado como um **losango**, com o verbo dentro, ligado por linhas às entidades que ele une.
:::

## 9.2 Desenhando o primeiro losango

Comece pela ligação mais simples da Vira-Página: **as editoras publicam livros**.

![Retângulo Editora ligado por uma linha a um losango com a palavra publica, que por sua vez se liga ao retângulo Livro. Embaixo, a frase: Lê-se: uma Editora publica um Livro (e o Livro é publicado pela Editora)](imagens/p2-relacionamento.png){width=95%}

Repare na construção:

1. As duas entidades continuam sendo retângulos, como no capítulo 8.
2. Entre elas, um **losango** com o verbo **publica**.
3. Uma **linha** liga a Editora ao losango; outra linha liga o losango ao Livro.

::: {.caixa .guarde}
**💡 Guarde isto: a regra do sanduíche**

No croqui, uma entidade **nunca se liga direto** a outra entidade. Entre dois retângulos sempre existe um losango, como o recheio de um sanduíche:

**retângulo → losango → retângulo**

O losango é quem diz **qual é** a ligação. Sem ele, a linha não conta nada: as duas coisas se conhecem, mas ninguém sabe de onde.
:::

::: {.fala .losangelo}
Viram? Ninguém se casa sem padrinho. O padrinho sou eu.
:::

## 9.3 Ler em voz alta, nos dois sentidos

Um relacionamento se lê como uma frase, da esquerda para a direita: **"Editora publica Livro"**. Mas ele também vale **ao contrário**: **"Livro é publicado por Editora"**. As duas frases dizem a mesma coisa, só que vista de cada lado.

Ler nos dois sentidos não é enfeite: é a melhor forma de conferir se o losango está certo. Faça sempre o teste:

| **Ligação** | **Da esquerda para a direita** | **Da direita para a esquerda** |
| --- | --- | --- |
| Editora ◇ Livro | Uma editora **publica** livros | Um livro **é publicado por** uma editora |
| Leitor ◇ Livro | Um leitor **pega emprestado** livros | Um livro **é emprestado a** leitores |
| Voluntário ◇ Sala | Um voluntário **coordena** uma sala | Uma sala **é coordenada por** um voluntário |

Se, ao ler de algum lado, a frase soar estranha ou mentirosa, desconfie: talvez a ligação esteja entre as entidades erradas, ou o verbo não seja bem esse.

### Como escolher o verbo

- **Use um verbo que conte a história.** "publica", "pega emprestado", "coordena". Evite verbos vagos, como "tem" ou "possui", que servem para tudo e não explicam nada. "Editora **tem** Livro" é verdade, mas esconde se ela publica, vende ou guarda.
- **Pode ser mais de uma palavra.** "pega emprestado", "é escrito por" são ótimos nomes.
- **Escolha um sentido e mantenha.** No brModelo, o nome do losango é lido na direção que você escolheu. O outro sentido fica para a leitura em voz alta.

::: {.fala .dado}
E se eu escrever só "liga"? Editora liga Livro. Leitor liga Livro. Tudo liga tudo!
:::

::: {.fala .integra}
Então o seu croqui vai dizer que tudo tem a ver com tudo, e não vai dizer nada. Verbo vago é ficha sem etiqueta.
:::

## 9.4 Cada ligação de verdade é uma ocorrência

No capítulo 8, você viu que a entidade Leitor é a pilha de fichas, e a Ana é uma ficha (uma ocorrência). Com o relacionamento acontece a mesma coisa.

O losango **pega emprestado** representa o **tipo** de ligação. Cada vez que um leitor de verdade pega um livro de verdade, nasce uma **ocorrência** desse relacionamento: um **par**.

| **Leitor** | **Livro** |
| --- | --- |
| Ana | Dom Casmurro |
| Ana | O Cortiço |
| Pedro | Dom Casmurro |

Cada linha desta tabela é uma ocorrência do relacionamento: o par (Ana, Dom Casmurro), o par (Ana, O Cortiço), o par (Pedro, Dom Casmurro).

::: {.caixa .palavra}
**📖 Palavra nova: ocorrência de relacionamento**

**Ocorrência de relacionamento** é **um par de ligação de verdade**: uma ocorrência de uma entidade ligada a uma ocorrência da outra. "A Ana pegou o Dom Casmurro" é uma ocorrência do relacionamento **pega emprestado**.

O losango é o tipo de ligação. Cada par é uma ocorrência.
:::

Olhe de novo a tabela dos pares. A Ana aparece **duas vezes**. O Dom Casmurro também. Isso é normal: uma leitora pode pegar vários livros, e um livro pode passar pela mão de vários leitores. **Quantas vezes** cada um pode aparecer é exatamente a pergunta do próximo capítulo, a **cardinalidade**.

## 9.5 Como achar relacionamentos num texto

No capítulo 8, você grifou os **substantivos** para achar entidades e atributos. Agora, grife os **verbos** que ligam duas entidades.

**Passo 1: grife os verbos.** Use uma cor diferente da dos substantivos.

**Passo 2: veja quem está de cada lado.** Para cada verbo, pergunte: **quem** faz? **o quê** recebe? Se dos dois lados houver **entidades**, você achou um relacionamento.

**Passo 3: leia nos dois sentidos.** Monte as duas frases e confira se fazem sentido.

::: {.caixa .caderno}
**📒 No caderno da biblioteca**

Cada **livro** é publicado por uma **editora**. Os **leitores** pegam livros emprestados. Cada **sala** de leitura é coordenada por um **voluntário**.
:::

| **Verbo grifado** | **Quem está de cada lado** | **Relacionamento** |
| --- | --- | --- |
| é publicado por | Livro e Editora | Editora **publica** Livro |
| pegam emprestados | Leitor e Livro | Leitor **pega emprestado** Livro |
| é coordenada por | Sala e Voluntário | Voluntário **coordena** Sala |

### Verbo que não é relacionamento

Nem todo verbo vira losango. Veja esta frase:

> "A biblioteca **quer guardar** o telefone de cada leitor."

"Quer guardar" é um verbo, mas não liga duas entidades: ele só conta **o que** a biblioteca deseja. De um lado está a biblioteca (que não é entidade, lembra?) e do outro um atributo (telefone). Não há losango aqui.

::: {.caixa .guarde}
**💡 Guarde isto**

**Substantivos** apontam para entidades e atributos. **Verbos entre duas entidades** apontam para relacionamentos. Verbos que só falam do desejo de guardar ("quer saber", "precisa registrar") **não** viram losango.
:::

## 9.6 Duas ligações entre as mesmas entidades

Duas entidades podem ter **mais de um** relacionamento entre elas, cada um com o seu sentido. Imagine que a Vira-Página também deixe o leitor **reservar** um livro que está emprestado para outra pessoa:

- Leitor **pega emprestado** Livro: o livro já está na mão do leitor.
- Leitor **reserva** Livro: o leitor está na fila, esperando.

São dois losangos diferentes, ligando os mesmos dois retângulos. Não dá para juntar em um só, porque contam histórias diferentes: a Ana pode ter reservado o Dom Casmurro sem nunca tê-lo pego.

::: {.fala .losangelo}
É como ser padrinho de casamento e padrinho de batizado da mesma pessoa. Dois papéis, duas cerimônias!
:::

## 9.7 Uma curiosidade: ligações de três

Quase todos os relacionamentos que você vai desenhar ligam **duas** entidades. Eles se chamam **binários** (de "dois"). Mas existem, mais raramente, ligações que precisam de **três** entidades ao mesmo tempo, chamadas **ternárias**. Exemplo: "um professor ensina uma disciplina numa sala". O losango fica no meio, com três linhas.

Nesta apostila, vamos ficar com as ligações de dois. Quando parecer que uma ligação precisa de três, o capítulo 12 mostra uma saída mais simples: a **entidade associativa**.

## 9.8 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: ligar retângulo com retângulo**

Uma linha direto de Editora até Livro, sem losango no meio. Parece economia, mas é erro: a linha não diz **qual** é a ligação. Regra do sanduíche: sempre retângulo, losango, retângulo.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: losango com nome de coisa**

Um losango escrito **Empréstimo** (um substantivo). O losango guarda **ações**, então o nome é verbo: **pega emprestado**. "Empréstimo" vira assunto especial no capítulo 12, quando você vai descobrir que, às vezes, uma ligação precisa virar coisa. Até lá: losango é verbo.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: "tem", "possui", "relaciona"**

Verbos vagos passam no teste da gramática, mas reprovam no teste da clareza. "Leitor **tem** Livro" pode significar que ele pegou emprestado, que reservou, que doou ou que é o dono. Escolha o verbo que conta a história.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: ligar o losango a um atributo**

As linhas do losango só vão até **retângulos**. Nunca até uma bolinha. "Leitor mora no bairro" não vira losango ligando Leitor a "bairro": bairro é atributo, e atributo se pendura na entidade com um traço, como no capítulo 8.
:::

## 9.9 Exercícios

### Exercício 1 (resolvido: só acompanhe)

> "Uma academia quer guardar o nome e o telefone de cada **aluno**, e o nome e o horário de cada **turma**. Os alunos **se matriculam** nas turmas."

- **Entidades:** Aluno e Turma.
- **Verbo entre as duas:** "se matriculam".
- **Relacionamento:** Aluno **se matricula em** Turma.
- **Leitura nos dois sentidos:** "um aluno se matricula em turmas" e "uma turma recebe a matrícula de alunos". As duas fazem sentido.
- **Desenho:** retângulo Aluno, losango **se matricula em**, retângulo Turma, com os atributos pendurados em cada retângulo.

### Exercício 2 (meio resolvido: complete)

> "Um pet shop guarda o nome e a raça de cada **animal**, e o nome e o telefone de cada **tutor**. Cada animal pertence a um tutor."

- **Entidades:** Animal e Tutor.
- **Verbo entre as duas:** ________
- **Relacionamento:** Tutor ________ Animal.
- **Leitura da esquerda para a direita:** "um tutor ________ animais".
- **Leitura da direita para a esquerda:** "um animal ________ um tutor".

### Exercício 3 (sozinho: duas entidades e um relacionamento)

> "Uma horta comunitária quer guardar o nome e o tamanho (em metros quadrados) de cada **canteiro**, e o nome e o telefone de cada **voluntário**. Cada voluntário cuida de canteiros."

a) Quais são as entidades e os seus atributos?

b) Qual é o relacionamento?

c) Escreva a leitura nos dois sentidos.

d) Desenhe o croqui no papel (ou no brModelo), com os atributos.

e) Monte o dicionário de dados (Entidade, Atributo, O que significa, Exemplo).

### Exercício 4 (três entidades, dois relacionamentos)

> "Um cinema de bairro guarda o título e a duração de cada **filme**, o número e a quantidade de lugares de cada **sala**, e o nome de cada **funcionário**. Cada sala exibe filmes. Cada funcionário limpa salas."

a) Quais são as entidades?

b) Quais são os dois relacionamentos? Escreva cada um no formato **Entidade verbo Entidade**.

c) Qual entidade aparece nos dois relacionamentos?

### Exercício 5 (relacionamento ou não?)

Para cada frase, diga se ela gera um relacionamento. Se gerar, escreva qual.

a) "Cada médico atende pacientes."

b) "A clínica quer saber o telefone de cada paciente."

c) "Cada paciente mora num bairro." (O bairro é só um nome escrito na ficha do paciente.)

d) "Cada receita é assinada por um médico."

### Exercício 6 (caça ao erro)

O Dado fez o croqui de uma escola. Encontre os **três** erros:

- Uma linha ligando direto o retângulo **Aluno** ao retângulo **Turma**.
- Um losango escrito **Matrícula** entre Aluno e Disciplina.
- Um losango escrito **tem** entre Professor e Disciplina.

## 9.10 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que o verbo "se matriculam" estava no plural no texto, e no losango virou **se matricula em**, no singular. É o mesmo costume do capítulo 8: lemos "**um** aluno se matricula em turmas".

**Exercício 2:** verbo: **pertence**. Relacionamento: Tutor **cuida de** Animal (ou Tutor **é dono de** Animal; ou, no outro sentido, Animal **pertence a** Tutor). Leitura: "um tutor **cuida de** animais" e "um animal **pertence a** um tutor". Qualquer verbo que conte essa história está certo.

**Exercício 3:** a) **Canteiro**: nome e tamanho. **Voluntário**: nome e telefone. b) Voluntário **cuida de** Canteiro. c) "Um voluntário cuida de canteiros" e "um canteiro é cuidado por voluntários". d) Retângulo Voluntário, losango **cuida de**, retângulo Canteiro, com os atributos pendurados. e) Uma resposta possível:

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Canteiro | nome | Nome dado ao canteiro na horta | Canteiro das ervas |
| Canteiro | tamanho | Área do canteiro, em metros quadrados | 6 |
| Voluntário | nome | Nome completo do voluntário | Carla Dias |
| Voluntário | telefone | Telefone para combinar os dias de rega | (27) 97777-0003 |

**Exercício 4:** a) **Filme**, **Sala** e **Funcionário**. b) Sala **exibe** Filme; Funcionário **limpa** Sala. c) **Sala**: ela está nas duas ligações. Uma entidade pode participar de quantos relacionamentos for preciso.

**Exercício 5:** a) **Sim**: Médico **atende** Paciente. b) **Não**: "quer saber" só conta o desejo da clínica; telefone é atributo de Paciente. c) **Não**: o bairro é só um nome na ficha, então é atributo de Paciente. (Se a clínica quisesse guardar várias informações de cada bairro, o bairro viraria entidade, e aí sim haveria um relacionamento. É o teste da gaveta do capítulo 8.) d) **Sim**, se Receita for uma entidade (com data, medicamentos e outras informações): Médico **assina** Receita.

**Exercício 6:** 1) Linha direto de Aluno a Turma: falta o losango no meio (regra do sanduíche). 2) **Matrícula** é substantivo: o losango deve ter um verbo, como **se matricula em**. 3) **tem** é verbo vago: Professor **ensina** Disciplina conta a história. Se achou os três, o Losângelo vai querer você de madrinha.
:::

## O que você aprendeu

- **Relacionamento** é uma ligação entre entidades. Nasce de um **verbo**. Desenho: **losango** com o verbo dentro.
- **Regra do sanduíche:** entre dois retângulos sempre há um losango. Retângulo nunca se liga direto a retângulo.
- Todo relacionamento se **lê nos dois sentidos**: "Editora publica Livro" e "Livro é publicado por Editora".
- Prefira **verbos que contam a história**. Evite "tem", "possui", "relaciona".
- **Ocorrência de relacionamento** é um par de verdade: (Ana, Dom Casmurro).
- Para achar relacionamentos: grife os **verbos** e veja se há **entidades dos dois lados**.
- Duas entidades podem ter **mais de um** relacionamento entre elas (pega emprestado e reserva).

## No próximo capítulo

Na tabela dos pares, a Ana apareceu duas vezes, e o Dom Casmurro também. Será que pode? Quantos livros um leitor pode pegar? Um livro pode ter duas editoras? Uma editora pode existir sem nenhum livro? No **Capítulo 10: Cardinalidade, as quatro perguntas**, você vai aprender a fazer as quatro perguntas certas e a escrever as respostas no desenho com dois numerozinhos.

::: {.fala .dado}
Números! Finalmente uma coisa da minha área!
:::

## Para saber mais

O losango como símbolo do relacionamento, a leitura nos dois sentidos e a ideia de ocorrência como "par" vêm do artigo de Chen e estão em todos os livros de projeto de banco de dados.

- **CHEN, Peter Pin-Shan.** The entity-relationship model: toward a unified view of data. *ACM Transactions on Database Systems*, v. 1, n. 1, p. 9-36, mar. 1976. Na seção que define o relacionamento, Chen o descreve como uma associação entre entidades, e cada ocorrência como uma lista com uma entidade de cada lado. [Ler o artigo no site do autor](https://www.csc.lsu.edu/~chen/pdf/erd-5-pages.pdf) (em inglês).
- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. O capítulo 2 explica o relacionamento, a ocorrência de relacionamento e o autorrelacionamento, com diagramas no estilo do brModelo.
- **UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO (Ufes), Departamento de Informática.** *Banco de dados: modelagem conceitual*, slides de Vítor E. Silva Souza. Os slides sobre relacionamento usam o exemplo de uma biblioteca. [Abrir os slides](https://www.inf.ufes.br/~vitorsouza/archive/2020/wp-content/uploads/academia-br-bdep-modelagem.pdf).
- **UNIVERSIDADE DE SÃO PAULO (USP), e-Disciplinas.** *Engenharia de Software, aula 7: diagrama entidade-relacionamento*. Mostra o relacionamento como losango identificado por um verbo, com o exemplo "Usuário retira Livro", de um sistema de biblioteca. [Abrir a aula](https://edisciplinas.usp.br/pluginfile.php/5769869/mod_resource/content/1/ENGSOFT_Aula_07.pdf).
- **brModeloWeb**, ferramenta gratuita do Grupo de Banco de Dados da UFSC, para desenhar e testar os seus próprios croquis: [www.brmodeloweb.com](https://www.brmodeloweb.com).
