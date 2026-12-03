---
titulo: Entidades e atributos
parte: Parte 2 · Desenhar antes de construir
numero: Capítulo 8
arquivo: capitulo-8.html
anterior: capitulo-7.html|Para os curiosos
proximo: capitulo-9.html|Relacionamentos
---

Na Parte 1, você descobriu **por que** a biblioteca precisa de um banco de dados. Agora começa a parte boa: **desenhar** esse banco. Ainda sem computador, sem tabela, sem nada para instalar. Só papel, lápis e um pouco de atenção.

Lembra do capítulo 5? Antes de construir uma casa, alguém faz um **croqui**: um rascunho que mostra quais cômodos existem e como eles se ligam. Esta Parte 2 inteira é sobre fazer o croqui do banco de dados. E quem vai conduzir a aula é alguém que esperou muito por este momento.

::: {.fala .losangelo}
Senhoras e senhores, chegou a minha hora! Durante sete capítulos eu fiquei quietinho no canto. Agora o palco é meu. Eu sou o Losângelo, e o meu trabalho é **juntar as coisas que combinam**.
:::

::: {.fala .dado}
Ele ensaiou essa entrada a semana inteira. No espelho.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **3 palavras novas**: entidade, atributo e dicionário de dados. Também vai reencontrar uma palavra do capítulo 5: **ocorrência** (a ficha preenchida). Todas serão explicadas com calma, uma de cada vez.
:::

## 8.1 O desenho tem nome: MER

O croqui do banco de dados tem um nome técnico: **MER**, as iniciais de **Modelo Entidade-Relacionamento**. Ele foi criado por um pesquisador chamado **Peter Chen** e publicado em 1976, numa revista científica de computação. Quase cinquenta anos depois, continua sendo o jeito mais usado de desenhar um banco antes de construí-lo.

Quando o MER vira figura, com retângulos e losangos, ela também ganha um nome: **DER**, de **Diagrama Entidade-Relacionamento**. Na prática, muita gente usa as duas siglas como se fossem a mesma coisa. Sem problema: o **modelo** é a ideia, o **diagrama** é o desenho da ideia.

O MER tem só **quatro peças**. Aprenda estas quatro e você consegue ler qualquer croqui de banco de dados:

| **Peça** | **O que é** | **Como se desenha** | **Na Vira-Página** |
| --- | --- | --- | --- |
| Entidade | Uma coisa que a biblioteca precisa lembrar, com várias ocorrências | Retângulo | Leitor, Livro, Editora |
| Atributo | Uma informação que descreve a coisa | Bolinha presa por um traço | nome, telefone, título |
| Relacionamento | Uma ligação entre duas coisas | Losango | Leitor *pega emprestado* Livro |
| Cardinalidade | Quantos de um lado combinam com quantos do outro | Números entre parênteses nas linhas | Uma editora publica muitos livros |

::: {.fala .losangelo}
Repare na terceira linha. O losango sou eu! Eu sou, literalmente, a peça que une os casais.
:::

::: {.fala .integra}
Uma peça de quatro. Vinte e cinco por cento do desenho. Calma.
:::

Neste capítulo, ficamos com as duas primeiras peças: **entidade** e **atributo**. O relacionamento é o capítulo 9. A cardinalidade, o capítulo 10.

### A ferramenta que vamos usar

Você pode desenhar o MER no papel, e no começo é até melhor. Mas, para deixar bonito e guardar, existe uma ferramenta gratuita feita no Brasil: o **brModelo**. Ele foi criado pelo Grupo de Banco de Dados da **Universidade Federal de Santa Catarina (UFSC)**, a partir de 2005, justamente para ajudar no ensino de modelagem. A versão atual, o **brModeloWeb**, funciona direto no navegador, sem instalar nada: [www.brmodeloweb.com](https://www.brmodeloweb.com).

Os desenhos desta apostila seguem o **mesmo estilo do brModelo**: retângulo para entidade, losango para relacionamento, bolinha para atributo. Assim, o que você vê aqui é o que vai ver lá.

## 8.2 Entidade: as coisas que a biblioteca precisa lembrar

Comece pelo dia a dia. Imagine que a Dona Íntegra pediu à coordenação uma lista das **coisas** que a Vira-Página precisa lembrar. A resposta veio assim:

> "Precisamos lembrar quem são os **leitores**, quais **livros** temos e de quais **editoras** eles vieram."

Leitores, livros, editoras. Cada uma dessas coisas tem três características em comum:

1. **Existe mais de uma.** Não é um leitor só: são dezenas. Não é um livro só: são centenas.
2. **Cada uma tem as suas informações.** Cada leitor tem o seu nome, o seu telefone. Cada livro tem o seu título.
3. **Dá para fazer uma pilha de fichas.** Uma ficha para cada leitor, uma ficha para cada livro, uma ficha para cada editora.

::: {.caixa .palavra}
**📖 Palavra nova: entidade**

**Entidade** é uma **coisa** sobre a qual queremos guardar informações, e que tem **várias ocorrências**. No croqui, ela é desenhada como um **retângulo** com o nome dentro.

Na Vira-Página: **Leitor**, **Livro** e **Editora** são entidades.

Truque para reconhecer: se dá para fazer **uma pilha de fichas** daquela coisa, uma ficha para cada uma, ela provavelmente é uma entidade.
:::

A entidade pode ser uma coisa que se pega com a mão (um livro, uma pessoa) ou uma coisa que não se pega, mas existe (um curso, um empréstimo, um departamento). O que importa é que a biblioteca precise **lembrar** dela.

### A ficha e a pilha de fichas

Agora a palavra que volta do capítulo 5. Quando você pensa em **Leitor**, está pensando no **tipo** de coisa: a pilha inteira. Quando você pensa na **Ana**, que mora na Vila Nova e tem a carteirinha número 1, está pensando numa **ficha** dessa pilha.

::: {.caixa .palavra}
**📖 Palavra que volta: ocorrência**

**Ocorrência** é **uma ficha preenchida** da pilha. A entidade é Leitor; a Ana é uma ocorrência de Leitor; o Pedro é outra.

Alguns livros chamam a ocorrência de **instância**, a mesma palavra que você viu no capítulo 5. É a mesma ideia: a entidade é o formulário em branco, a ocorrência é cada ficha preenchida.
:::

::: {.fala .dado}
Então eu sou uma ocorrência de Dado? Achei que eu era único.
:::

::: {.fala .integra}
Você é único. É o único que sai rolando pela biblioteca. Isso não te tira da pilha.
:::

### Como dar nome a uma entidade

Três costumes ajudam muito, e o brModelo segue todos:

- **No singular.** Escreve-se **Leitor**, e não "Leitores". O retângulo representa o tipo, e cada ficha é **um** leitor.
- **Com um substantivo.** Entidade é coisa, então o nome é de coisa: Livro, Editora, Sala. Verbo ("emprestar", "publicar") é sinal de que aquilo é uma ligação, assunto do capítulo 9.
- **Com a primeira letra maiúscula.** É só um costume, para o olho achar as entidades mais depressa no texto.

## 8.3 Atributo: o que se anota em cada ficha

Pegue a ficha de um leitor. O que está escrito nela? Nome, telefone, bairro, número da carteirinha. Cada um desses campos é uma **informação que descreve** o leitor.

::: {.caixa .palavra}
**📖 Palavra nova: atributo**

**Atributo** é **uma informação que descreve** uma entidade. É cada **campo** da ficha.

Na Vira-Página: **nome** e **telefone** são atributos de Leitor; **título** e **ano** são atributos de Livro.

No croqui do brModelo, o atributo é desenhado como uma **bolinha presa à entidade por um traço**, com o nome do lado. Parece um pirulito.
:::

Veja as três entidades da Vira-Página com alguns atributos:

![Três retângulos (Leitor, Livro e Editora), cada um com bolinhas presas por traços: Leitor tem carteirinha, nome e telefone; Livro tem código, título e ano; Editora tem CNPJ, nome e cidade](imagens/p2-entidades-atributos.png){width=95%}

Repare em duas coisas no desenho:

- Uma bolinha de cada entidade é **pintada de preto**. Ela é especial: é o atributo que **diferencia uma ficha de todas as outras**, como o número da carteirinha. Ela tem nome próprio, **chave**, e ganha um capítulo inteiro mais adiante (o 11). Por enquanto, basta saber que a bolinha preta existe e por quê.
- **Ainda não há linha ligando Leitor a Livro.** As entidades estão soltas, cada uma com as suas informações. A ligação entre elas é o assunto do próximo capítulo.

::: {.fala .losangelo}
Três solteiros num salão de baile, cada um com seus pirulitos. Ninguém conversa com ninguém. Por enquanto!
:::

### O atributo é a etiqueta, não o conteúdo

Volte ao capítulo 1: um dado sozinho, como "Vila Nova", não diz nada; ele precisa de uma **etiqueta** ("Bairro") para virar informação. No croqui, o **atributo é a etiqueta**. No desenho escreve-se **bairro**, e não "Vila Nova". O "Vila Nova" é o que vai ser escrito na ficha da Ana, lá na obra, quando o banco existir.

| **No croqui (atributo)** | **Na ficha da Ana (valor)** |
| --- | --- |
| carteirinha | 1 |
| nome | Ana Souza |
| telefone | (27) 99999-0001 |
| bairro | Vila Nova |

::: {.caixa .guarde}
**💡 Guarde isto**

**Entidade** é a pilha de fichas. **Ocorrência** é uma ficha. **Atributo** é um campo da ficha. **Valor** é o que está escrito no campo.

Leitor (entidade) → a ficha da Ana (ocorrência) → o campo bairro (atributo) → "Vila Nova" (valor).
:::

## 8.4 Como encontrar entidades e atributos num texto

No trabalho de verdade, ninguém entrega a lista pronta. O que chega é uma **conversa** (lembra do capítulo 5?) ou um texto contando como as coisas funcionam. O seu trabalho é garimpar esse texto. Existe um método simples, em três passos.

**Passo 1: grife os substantivos.** Entidades e atributos quase sempre são **substantivos** (palavras que dão nome às coisas). Grife todos.

**Passo 2: pergunte "tem informações próprias?".** Para cada substantivo grifado, pergunte: a biblioteca precisa guardar **várias informações sobre isso**, e existem **vários** desses? Se sim, é candidato a **entidade**. Se for só **uma informação sobre outra coisa**, é candidato a **atributo**.

**Passo 3: use a frase do "de".** Para confirmar que um atributo pertence a uma entidade, monte a frase "o ___ **do(a)** ___". Se ela fizer sentido, achou o dono. "O telefone **do** leitor": faz sentido, então telefone é atributo de Leitor. "O telefone **do** livro": não faz sentido, então telefone não mora em Livro.

Veja o método funcionando neste texto:

::: {.caixa .caderno}
**📒 No caderno da biblioteca**

A Vira-Página quer guardar o **nome** e o **telefone** de cada **leitor**. Cada **livro** tem um **título** e um **ano** de publicação. Os livros vêm de **editoras**, e a biblioteca quer saber o **nome** e a **cidade** de cada **editora**.
:::

| **Substantivo** | **Tem informações próprias? Existem vários?** | **Conclusão** |
| --- | --- | --- |
| leitor | Sim: nome e telefone. Sim, muitos leitores. | Entidade **Leitor** |
| nome (do leitor) | Não: é uma informação **sobre** o leitor | Atributo de Leitor |
| telefone | Não: "o telefone **do** leitor" | Atributo de Leitor |
| livro | Sim: título e ano. Sim, muitos livros. | Entidade **Livro** |
| título, ano | Não: "o título **do** livro" | Atributos de Livro |
| editora | Sim: nome e cidade. Sim, várias editoras. | Entidade **Editora** |
| nome (da editora), cidade | Não: "a cidade **da** editora" | Atributos de Editora |
| biblioteca | Existe uma só: a própria Vira-Página | **Nem uma coisa nem outra** (é o dono do banco inteiro) |

Repare na última linha. A palavra "biblioteca" aparece no texto, mas **não vira entidade**: só existe uma Vira-Página, e o banco inteiro é dela. Não faz sentido uma pilha de fichas com uma ficha só.

### O caso da editora: entidade ou atributo?

Às vezes, a mesma palavra pode ser entidade num banco e atributo em outro. Tudo depende do que se quer **guardar**.

- Se a Vira-Página quiser saber **só o nome** da editora, "editora" pode ser um simples **atributo de Livro**, como o título: "a editora **do** livro é a Moderna".
- Se ela quiser guardar **várias informações da editora** (nome, cidade, telefone, site), então Editora vira **entidade**, com os seus próprios atributos.

::: {.caixa .guarde}
**💡 Guarde isto: o teste da gaveta**

Se uma palavra tem **gaveta própria**, com várias informações dentro, ela é **entidade**. Se ela cabe inteira **num campo** da ficha de outra coisa, ela é **atributo**.

E tem mais um sinal forte: se a coisa precisa se **ligar a outras** (a editora publica livros, a editora tem representante), ela pede para ser entidade. Esse critério é ensinado, por exemplo, nas aulas de projeto de banco de dados da Universidade Federal de Pernambuco (veja em Para saber mais).
:::

::: {.fala .dado}
Então a mesma palavra pode ser duas coisas? Igual a mim, que posso ser 3, 4 ou 41?
:::

::: {.fala .integra}
Não. Você é um dado com problema de identidade. A editora depende do que a biblioteca quer guardar. São situações diferentes.
:::

## 8.5 O dicionário de dados

O desenho mostra **o que existe**. Mas um desenho sozinho deixa dúvidas: "ano" é o ano em que o livro foi publicado ou o ano em que chegou à biblioteca? "Código" é o código de barras ou o número escrito na lombada? Para não depender da memória de ninguém, o croqui vem acompanhado de uma tabela de explicações.

::: {.caixa .palavra}
**📖 Palavra nova: dicionário de dados**

**Dicionário de dados** é uma tabela que **explica cada atributo** do desenho: o que ele significa e um exemplo de valor. É a **legenda** do croqui.

Ele é tão importante quanto o desenho. Um desenho sem dicionário é um mapa sem legenda: bonito, mas cheio de dúvidas.
:::

Nesta Parte 2, o dicionário terá **quatro colunas**. Mais adiante, na Parte 3, ele vai ganhar outras (o tipo de dado e as regras).

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Leitor | carteirinha | Número único da carteirinha do leitor | 1 |
| Leitor | nome | Nome completo do leitor | Ana Souza |
| Leitor | telefone | Telefone para avisar sobre devoluções | (27) 99999-0001 |
| Livro | código | Número escrito na etiqueta da lombada | 1024 |
| Livro | título | Título como aparece na capa | Dom Casmurro |
| Livro | ano | Ano de publicação da edição que a biblioteca tem | 2019 |
| Editora | CNPJ | Número de registro da editora na Receita Federal | 00.000.000/0001-00 |
| Editora | nome | Nome da editora | Editora Exemplo |
| Editora | cidade | Cidade onde fica a sede da editora | São Paulo |

Repare na linha do **ano**: a coluna "O que significa" tirou a dúvida. É o ano **de publicação**, e não o de chegada. Sem o dicionário, cada voluntário da biblioteca poderia preencher de um jeito, e você já sabe, desde o capítulo 3, aonde isso leva: **inconsistência**.

::: {.fala .integra}
Dicionário de dados é a minha leitura de cabeceira. Nada me tranquiliza mais do que um campo bem explicado.
:::

::: {.caixa .suavez}
**✏️ Sua vez**

Pense na sua própria geladeira. Escolha uma coisa que você poderia controlar com um banco de dados (por exemplo, **Alimento**). Escreva três atributos dela e preencha uma linha do dicionário de dados para cada um.
:::

## 8.6 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "Ana é uma entidade"**

Não é. **Leitor** é a entidade; a **Ana** é uma **ocorrência** (uma ficha). Se você desenhar um retângulo chamado "Ana", vai precisar de outro chamado "Pedro", outro "Carla"... e o croqui vira uma lista telefônica. No desenho só entram **tipos** de coisas, nunca pessoas ou objetos específicos.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: escrever o valor no lugar do atributo**

No croqui, escreve-se **bairro**, e não "Vila Nova". Escreve-se **título**, e não "Dom Casmurro". O atributo é a etiqueta do campo; o valor é o que alguém vai escrever no campo depois. Os valores só aparecem no dicionário, na coluna **Exemplo**.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 3: todo substantivo vira entidade**

Não vira. "Biblioteca", no texto da Vira-Página, é a dona do banco inteiro: existe uma só. "Nome", "título" e "cidade" são substantivos, mas são informações **sobre** outras coisas: atributos. Grifar os substantivos é só o **primeiro** passo; os passos 2 e 3 é que decidem.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 4: nome de entidade no plural**

"Leitores", "Livros", "Editoras": evite. A entidade representa o **tipo**, e cada ficha é **um** leitor. No singular, a leitura do desenho fica natural: "**um** Leitor pega emprestado **um** Livro".
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 5: atributo solto no desenho**

Toda bolinha precisa estar **presa a alguém** por um traço. Um atributo sozinho, sem dono, é como um campo de formulário caído no chão: ninguém sabe de que ficha ele é. Use a frase do "de" para achar o dono.
:::

## 8.7 Exercícios

Os exercícios vão do mais guiado ao mais livre. No primeiro, você só acompanha a resolução. No segundo, completa o que falta. Do terceiro em diante, faz sozinho. Tente **antes** de abrir o gabarito: errar aqui é barato e ensina muito.

### Exercício 1 (resolvido: só acompanhe)

> "A Padaria Pão Quentinho quer guardar o **nome** e o **preço** de cada **pão** que vende, e o **nome** e o **telefone** de cada **cliente** que faz encomenda."

**Passo 1 (grifar):** padaria, nome, preço, pão, nome, telefone, cliente, encomenda.

**Passo 2 (tem informações próprias?):** pão tem nome e preço, e são vários pães: **entidade Pão**. Cliente tem nome e telefone, e são vários: **entidade Cliente**. "Padaria" existe uma só: não vira entidade. "Encomenda" é uma **ação** que liga cliente e pão: fica para o capítulo 9.

**Passo 3 (frase do "de"):** "o preço **do** pão", "o telefone **do** cliente".

**Dicionário de dados:**

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Pão | nome | Nome do pão no cardápio | Pão de queijo |
| Pão | preço | Preço de uma unidade, em reais | 2,50 |
| Cliente | nome | Nome de quem encomenda | Bruno Lima |
| Cliente | telefone | Telefone para avisar que a encomenda está pronta | (27) 98888-0002 |

### Exercício 2 (meio resolvido: complete)

> "Uma escola de música quer guardar o **nome** e a **data de nascimento** de cada **aluno**, e o **nome** e o **tipo** de cada **instrumento** (corda, sopro ou percussão). Cada aluno estuda um instrumento."

Os dois primeiros passos já estão feitos: as entidades são **Aluno** e **Instrumento**. Complete o dicionário de dados:

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Aluno | nome | Nome completo do aluno | Carla Dias |
| Aluno | ________ | ________ | ________ |
| Instrumento | ________ | Nome do instrumento | ________ |
| Instrumento | tipo | ________ | ________ |

### Exercício 3 (sozinho: duas entidades e uma ligação)

> "Um condomínio quer controlar as suas **vagas** de garagem. Cada vaga tem um **número** e fica num **andar** da garagem. Cada **morador** tem **nome**, **apartamento** e **telefone**. Cada morador aluga uma vaga."

a) Quais são as entidades?

b) Quais são os atributos de cada uma?

c) Qual palavra do texto indica a **ligação** entre as entidades? (Você vai desenhar essa ligação no próximo capítulo. Por enquanto, só aponte a palavra.)

d) Monte o dicionário de dados.

### Exercício 4 (entidade, atributo ou nenhum dos dois?)

Para cada palavra destacada, diga se, no banco descrito, ela é **entidade**, **atributo** ou **nenhum dos dois**:

> "A **Clínica Bem-Estar** quer guardar o **nome** e o **CRM** de cada **médico**, e o **nome**, o **CPF** e o **plano de saúde** de cada **paciente**. Do plano de saúde, a clínica só precisa saber o nome."

### Exercício 5 (o mesmo substantivo, dois bancos)

Na clínica do exercício 4, o plano de saúde era só um nome. Agora imagine que a clínica mudou de ideia e quer guardar, de cada plano, o **nome**, o **telefone da central** e a **porcentagem de desconto**. O que muda no seu croqui? Explique com o teste da gaveta.

### Exercício 6 (caça ao erro)

O Dado fez este croqui da Vira-Página e entregou todo orgulhoso. Encontre **quatro** erros:

- Um retângulo chamado **Leitores**.
- Um retângulo chamado **Ana**.
- Uma bolinha chamada **Dom Casmurro**, presa ao retângulo Livro.
- Uma bolinha chamada **telefone**, sem traço, sozinha no canto da folha.

## 8.8 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que "encomenda" **não** virou entidade nem atributo: é uma ação que liga Cliente e Pão. Ações costumam virar **relacionamentos**, o assunto do capítulo 9.

**Exercício 2:** uma resposta possível:

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Aluno | nome | Nome completo do aluno | Carla Dias |
| Aluno | data de nascimento | Dia, mês e ano em que o aluno nasceu | 15/03/2012 |
| Instrumento | nome | Nome do instrumento | Violão |
| Instrumento | tipo | Família do instrumento: corda, sopro ou percussão | corda |

Repare: a escola guarda a **data de nascimento**, e não a idade. Lembra do capítulo 1? A data não muda; a idade muda todo ano.

**Exercício 3:** a) **Vaga** e **Morador**. b) Vaga: número e andar. Morador: nome, apartamento e telefone. c) A palavra é **aluga**: "cada morador **aluga** uma vaga". d) Uma resposta possível:

| **Entidade** | **Atributo** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- |
| Vaga | número | Número pintado no chão da vaga | 17 |
| Vaga | andar | Andar da garagem onde fica a vaga | Subsolo 1 |
| Morador | nome | Nome completo do morador | Bruno Lima |
| Morador | apartamento | Número do apartamento onde mora | 302 |
| Morador | telefone | Telefone para contato | (27) 98888-0002 |

Se você pensou em "garagem" como entidade, boa pergunta! Mas o texto não pede nenhuma informação **sobre** a garagem (ela é uma só, como a biblioteca). O andar é uma informação sobre a vaga.

**Exercício 4:** Clínica Bem-Estar: **nenhum dos dois** (é a dona do banco, existe uma só). Médico: **entidade**. Nome e CRM: **atributos de Médico**. Paciente: **entidade**. Nome, CPF e plano de saúde: **atributos de Paciente**. O plano de saúde é atributo porque o texto diz que a clínica só precisa do nome dele: cabe num campo da ficha do paciente.

**Exercício 5:** o plano de saúde agora tem **gaveta própria**, com três informações dentro (nome, telefone da central e porcentagem de desconto). Pelo teste da gaveta, ele **vira entidade**: **Plano de Saúde**, com esses três atributos. Na ficha do paciente, o atributo "plano de saúde" sai, e no lugar dele vai existir uma **ligação** entre Paciente e Plano de Saúde (como desenhar essa ligação é o capítulo 9). Se você respondeu isso, entendeu o ponto mais difícil do capítulo.

**Exercício 6:** 1) **Leitores** está no plural: o certo é **Leitor**. 2) **Ana** é uma ocorrência, não uma entidade: ela é uma ficha da pilha Leitor. 3) **Dom Casmurro** é um valor: o atributo é **título**. 4) A bolinha **telefone** está solta: precisa de um traço até o seu dono (Leitor). Se achou os quatro, a Dona Íntegra aprovaria.
:::

## O que você aprendeu

- O croqui do banco se chama **MER** (Modelo Entidade-Relacionamento), criado por **Peter Chen** em 1976. O desenho dele é o **DER**.
- O MER tem **quatro peças**: entidade, atributo, relacionamento e cardinalidade.
- **Entidade** é uma coisa sobre a qual se guardam informações, com várias ocorrências. Desenho: **retângulo**. Nome no **singular**.
- **Ocorrência** é uma ficha da pilha: a Ana é uma ocorrência de Leitor.
- **Atributo** é uma informação que descreve a entidade, um campo da ficha. Desenho no brModelo: **bolinha presa por um traço**.
- Para garimpar um texto: **grife os substantivos**, pergunte **"tem informações próprias?"** e confirme com a **frase do "de"**.
- **Teste da gaveta:** se tem várias informações próprias, é entidade; se cabe num campo, é atributo.
- O **dicionário de dados** é a legenda do croqui: explica cada atributo, com um exemplo.

## No próximo capítulo

As entidades estão no salão, cada uma com os seus pirulitos, mas ninguém se conhece. No **Capítulo 9: Relacionamentos**, o Losângelo finalmente entra em ação: você vai aprender a desenhar a **ligação** entre as entidades, a ler essa ligação nos dois sentidos e a descobrir, num texto, a palavra que denuncia um relacionamento.

::: {.fala .losangelo}
Preparem os corações. E os losangos.
:::

## Para saber mais

As quatro peças do MER, os critérios para separar entidade de atributo e o estilo de desenho usado aqui vêm do artigo original de Chen, do livro mais adotado nas universidades brasileiras e de materiais abertos de universidades públicas.

- **CHEN, Peter Pin-Shan.** The entity-relationship model: toward a unified view of data. *ACM Transactions on Database Systems*, v. 1, n. 1, p. 9-36, mar. 1976. É o artigo que criou o MER. [Ler o artigo no site do autor](https://www.csc.lsu.edu/~chen/pdf/erd-5-pages.pdf) (em inglês).
- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. (Série Livros Didáticos Informática UFRGS, v. 4). O capítulo 2 apresenta a abordagem entidade-relacionamento com a notação usada no brModelo.
- **MELLO, Ronaldo dos Santos; CÂNDIDO, Carlos Henrique; NETO, Milton Bittencourt S.** brModelo: an initiative for aiding database design. *Journal of Information and Data Management*, v. 12, n. 2, 2021. Conta a história e os objetivos da ferramenta, feita pelo Grupo de Banco de Dados da UFSC. [Ler o artigo](https://journals-sol.sbc.org.br/index.php/jidm/article/download/1983/1810/7461) (em inglês). A ferramenta: [www.brmodeloweb.com](https://www.brmodeloweb.com).
- **UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO (Ufes), Departamento de Informática.** *Banco de dados: modelagem conceitual*, slides de Vítor E. Silva Souza, adaptados do livro de Heuser. Usa justamente o exemplo de uma biblioteca, com livros, autores e usuários. [Abrir os slides](https://www.inf.ufes.br/~vitorsouza/archive/2020/wp-content/uploads/academia-br-bdep-modelagem.pdf).
- **UNIVERSIDADE FEDERAL DE PERNAMBUCO (UFPE), Centro de Informática.** *Construção de diagramas ER*. Discute "atributo ou entidade?" com o critério: se a coisa se liga a outras, é entidade; senão, atributo. [Abrir os slides](https://www.cin.ufpe.br/~if685/ConstrucaoDiagramaER.pdf).
