---
titulo: E quando a tabela não basta?
parte: Epílogo · Além das tabelas
numero: Epílogo
arquivo: epilogo.html
anterior: capitulo-26.html|A biblioteca funcionando
proximo: |Fim da apostila. Obrigada pela companhia!
---

A Vira-Página cresceu. Agora ela grava as **contações de histórias** de sábado, recebe **fotos** dos livros doados, guarda os **áudios** que os leitores mandam pelo celular e tem um sensor na porta que conta quantas pessoas entram por hora. Nada disso cabe direito numa tabela com colunas certinhas. Este epílogo é um passeio, sem exercícios, pelo mundo que começa onde a tabela termina: **big data**, **data lake** e os bancos **NoSQL**.

::: {.fala .dado}
Dados que não cabem em tabela? Finalmente alguém igual a mim!
:::

::: {.fala .integra}
Calma. Não caber na tabela não quer dizer bagunça. Quer dizer outro tipo de arrumação.
:::

## Três jeitos de um dado chegar

Nem todo dado chega arrumado. Os livros costumam separar três jeitos:

- **Estruturado:** já vem em linhas e colunas, com tipo definido. A tabela de empréstimos da Vira-Página.
- **Semiestruturado:** tem etiquetas, mas cada registro pode ter etiquetas diferentes. Uma mensagem do celular com remetente, hora e, às vezes, uma foto, às vezes, uma localização.
- **Não estruturado:** não tem campos. O áudio da contação, a foto da capa, um texto livre.

O banco relacional, o das Partes 3 e 4, foi pensado principalmente para o primeiro tipo. Os outros dois pedem outras ferramentas.

## Big data: quando o problema muda de tamanho

**Big data** é o nome dado aos conjuntos de dados tão grandes, variados ou rápidos que as ferramentas tradicionais não dão conta. Em 2001, o analista Doug Laney descreveu esse desafio em **três dimensões**, que ficaram conhecidas como os **3 Vs**:

| **V** | **O que quer dizer** | **Na Vira-Página, se ela fosse gigante** |
| --- | --- | --- |
| **Volume** | A quantidade de dados | Milhões de empréstimos de todas as bibliotecas do país |
| **Variedade** | Os tipos diferentes de dados | Tabelas, fotos, áudios, mensagens e leituras do sensor |
| **Velocidade** | A rapidez com que os dados chegam e precisam ser usados | O sensor da porta mandando um número a cada segundo |

Rosangela Marquesone, no livro que é referência em português sobre o tema, chama atenção para um detalhe importante: o que define se um volume é "big" não é um número fixo de gigabytes, mas **o limite das ferramentas tradicionais** para lidar com ele. Ela também lembra que muitos autores somam mais dois Vs: **valor** (o dado precisa servir para alguma coisa) e **veracidade** (o dado precisa ser confiável).

::: {.fala .integra}
Veracidade. Eu sabia que um dia o mundo ia dar razão às minhas conferências.
:::

## Data lake: o lago antes do engarrafamento

Para guardar dados variados sem precisar arrumar tudo antes, surgiu o **data lake** ("lago de dados"): um grande repositório que recebe os dados **no formato em que chegam**, estruturados ou não, para serem analisados depois.

O nome foi criado em 2010 por James Dixon, da empresa Pentaho, com uma imagem do cotidiano. Um conjunto de dados já tratado é como **água engarrafada**: limpa, embalada e pronta para beber. O data lake é **o lago**: a água em estado natural, que chega de várias fontes, onde cada um pode mergulhar, colher amostras e tratar o que precisar.

O lago tem um risco conhecido: sem catálogo, sem dono e sem regras, ele vira um **pântano de dados** (em inglês, *data swamp*), onde ninguém acha mais nada. Ou seja: até no lago, alguém precisa fazer o papel da Dona Íntegra.

## NoSQL: outros jeitos de guardar

**NoSQL** é o nome dado, em conjunto, aos bancos que **não usam o modelo de tabelas** de Codd (o nome costuma ser lido como "não só SQL"). Você já foi apresentada a eles no capítulo 7. Agora dá para entender **por que** eles existem.

### Primeiro, lembrar o ACID

No capítulo 4 e no capítulo 25, você viu a **transação**: mudanças que acontecem inteiras ou não acontecem. Os bancos relacionais garantem quatro propriedades para as transações, conhecidas pela sigla **ACID**, criada em 1983 por Theo Härder e Andreas Reuter:

| **Letra** | **Propriedade** | **Em português do dia a dia** |
| --- | --- | --- |
| **A** | Atomicidade | Tudo ou nada: o lápis vira caneta inteiro ou é apagado inteiro |
| **C** | **Consistência** | O banco sai de um estado correto e chega a outro estado correto: nenhuma regra (chave, setinha, CHECK) fica quebrada |
| **I** | Isolamento | Duas pessoas mexendo ao mesmo tempo não atrapalham uma à outra |
| **D** | Durabilidade | Depois do COMMIT, nem uma queda de energia apaga a mudança |

::: {.caixa .pegadinha}
**⚠️ Pegadinha: o C é de Consistência**

Em alguns materiais aparece "Constância" no lugar do C. Não é. O artigo original de Härder e Reuter fala em *consistency*: **consistência**, a garantia de que as regras do banco continuam valendo depois de cada transação.
:::

### O preço da escala

Garantir o ACID tem um custo. Quando os dados são gigantes, uma solução comum é espalhar o banco por **muitos computadores** trabalhando juntos. Os livros chamam isso de **escalar horizontalmente**: em vez de trocar o carro da biblioteca por um caminhão (escalar verticalmente), compra-se uma frota de carros. Só que manter tudo perfeitamente sincronizado entre muitos computadores, o tempo todo, fica caro e lento.

Por isso, muitos bancos NoSQL **abrem mão de parte das garantias ACID** (por exemplo, aceitando que uma cópia demore alguns instantes para ficar igual às outras) em troca de **desempenho e escala**. Não é defeito: é uma escolha, que faz sentido para alguns problemas e não para outros.

::: {.fala .losangelo}
É como casamento à distância: dá certo, mas às vezes a notícia chega atrasada para um dos lados!
:::

## Os quatro tipos de NoSQL, no cotidiano

### Chave-valor: o guarda-volumes

**Como guarda:** pares "chave → valor". Você dá a chave, recebe o valor.

**No cotidiano:** o **guarda-volumes** do supermercado. Você entrega a ficha número 27 e recebe a sua sacola, sem ninguém abrir para ver o que tem dentro. É o tipo mais simples e um dos mais rápidos.

**Exemplos de programas:** Redis, Amazon DynamoDB.

### Documento: fichas com campos diferentes

**Como guarda:** cada registro é um "documento" com os seus próprios campos, que podem variar de um para outro.

**No cotidiano:** **fichas com campos diferentes**, todas na mesma gaveta. A ficha de um leitor tem apelido; a de outro, não; a de um terceiro tem três telefones e o nome da escola.

**Exemplos de programas:** MongoDB, CouchDB.

### Colunas: a pasta sanfonada

**Como guarda:** cada linha tem grupos fixos de colunas (as **famílias de colunas**), mas, dentro de cada grupo, as colunas variam de linha para linha, e cada valor guarda a data em que foi gravado.

**No cotidiano:** a **pasta sanfonada com divisórias**. Toda pasta tem as mesmas divisórias (dados pessoais, empréstimos, doações), mas dentro de cada divisória entram só os papéis que existem, cada um com o carimbo da data.

**Exemplos de programas:** Apache Cassandra, Apache HBase, Google Bigtable.

### Grafo: o mapa das linhas de ônibus

**Como guarda:** coisas (os **vértices**) e ligações (as **arestas**), com a ligação tão importante quanto a coisa.

**No cotidiano:** o **mapa das linhas de ônibus**. Os pontos são as coisas, as linhas são as ligações, e a pergunta típica é "qual o caminho de um ponto a outro?". A **árvore genealógica** é outro bom exemplo: "quem é primo de quem?" é pergunta de grafo.

**Exemplo de programa:** Neo4j.

Repare que o tipo **grafo** é o primo mais próximo do croqui da Parte 2: lá, os retângulos eram as coisas e os losangos, as ligações. O banco de grafos guarda o desenho quase do jeito que ele foi desenhado.

::: {.fala .losangelo}
Um banco inteiro feito de ligações! Esse é o meu tipo!
:::

## Então a tabela ficou velha?

Não. Como disse a pegadinha do capítulo 7, NoSQL **não é a versão nova que substitui a velha**. Para dados com regras claras e ligações bem definidas (como empréstimos, matrículas, compras e pagamentos), o banco relacional, com o seu ACID, continua sendo a escolha mais segura. Os próprios Elmasri e Navathe tratam os sistemas NoSQL como uma **família a mais** de ferramentas, ao lado dos relacionais, e não no lugar deles.

Na vida real, muitas organizações usam **vários tipos ao mesmo tempo**: a Vira-Página continuaria com os empréstimos no SQLite, poderia guardar as fotos e os áudios num data lake e, quem sabe, usar um banco de grafos para recomendar livros ("quem leu Dom Casmurro também gostou de...").

::: {.fala .integra}
Cada dado no lugar certo. Sempre foi esse o segredo. Só aumentou o número de lugares.
:::

::: {.fala .dado}
Então eu posso morar em vários bancos ao mesmo tempo?
:::

::: {.fala .integra}
Pode. Desde que, em todos eles, alguém saiba quem você é. Agora, sim, até logo.
:::

## Para saber mais

- **MARQUESONE, Rosangela.** *Big Data: técnicas e tecnologias para extração de valor dos dados*. São Paulo: Casa do Código, 2016. Apresenta os Vs do big data, os tipos de dados e os quatro modelos de banco NoSQL, em português.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 24 apresenta os bancos NoSQL (documento, chave-valor, colunas e grafos) e as escolhas que eles fazem entre consistência e escala; o capítulo 25 trata das tecnologias de big data, como MapReduce e Hadoop.
- **LANEY, Doug.** *3-D data management: controlling data volume, velocity and variety*. META Group, fev. 2001. A nota de pesquisa que deu origem aos 3 Vs. [Ler a republicação do autor](https://community.aiim.org/blogs/doug-laney/2012/08/25/deja-vvvu-gartners-original-volume-velocity-variety-definition-of-big-data) (em inglês).
- **DIXON, James.** *Pentaho, Hadoop, and Data Lakes*. Blog de James Dixon, 14 out. 2010. O texto que criou o termo data lake, com a comparação entre água engarrafada e lago. [Ler o texto](https://jamesdixon.wordpress.com/2010/10/14/pentaho-hadoop-and-data-lakes/) (em inglês).
- **HAERDER, Theo; REUTER, Andreas.** Principles of transaction-oriented database recovery. *ACM Computing Surveys*, v. 15, n. 4, p. 287-317, dez. 1983. O artigo que criou a sigla ACID. DOI: [10.1145/289.291](https://doi.org/10.1145/289.291) (em inglês).
