---
titulo: Para os curiosos
parte: Parte 1 · Antes das tabelas
numero: Capítulo 7
arquivo: capitulo-7.html
anterior: capitulo-6.html|Codd e os balõezinhos
proximo: capitulo-8.html|Entidades e atributos
---

Este capítulo é um passeio. Não tem palavra difícil para decorar nem conta para fazer: são curiosidades para quem gosta de saber **como as coisas funcionam por aí**. Se quiser, pode até pular e voltar depois. Mas aposto que você vai ler.

::: {.fala .dado}
Curiosidade é comigo mesmo! Posso fazer todas as perguntas?
:::

::: {.fala .integra}
Pode. Uma de cada vez. E sem mexer na estante.
:::

## 7.1 Quem trabalha em volta do banco

Um banco de dados de verdade envolve várias pessoas, cada uma com um papel. Na Vira-Página, seria mais ou menos assim:

| **Papel** | **O que faz** | **Na Vira-Página** |
| --- | --- | --- |
| Usuário final | Usa o aplicativo no dia a dia, sem pensar no banco | O Dado, registrando empréstimos no balcão |
| Projetista do banco | Conversa com as pessoas e desenha o croqui e a planta | O Losângelo |
| Programador | Cria o aplicativo que conversa com o SGBD | Quem fez a telinha do balcão |
| Administrador do banco | Cuida da saúde do banco: cópias de segurança, permissões, velocidade | A coordenação, junto com a Dona Íntegra |

O administrador do banco tem até um apelido internacional: **DBA**, as iniciais de *database administrator* ("administrador de banco de dados", em inglês).

::: {.fala .dado}
Então eu sou o usuário final? Gostei. Parece nome de chefe.
:::

## 7.2 Onde o banco mora

Um banco de dados pode morar em lugares bem diferentes:

**Dentro do próprio aparelho.** Alguns SGBDs são tão pequenos que vivem dentro de outros programas, no seu celular, na televisão, no carro. É o caso do **SQLite**, que, segundo os próprios criadores, está em todo celular Android e na maioria das televisões. Ele não precisa de um computador separado: lê e escreve direto num arquivo.

**Num computador central (servidor).** Quando muita gente precisa usar o mesmo banco ao mesmo tempo, ele fica num computador potente, o **servidor**, e os aplicativos mandam os pedidos para lá. Pense num restaurante: os clientes (os aplicativos) fazem os pedidos ao garçom, que leva tudo para **uma cozinha só** (o servidor). Ninguém cozinha na própria mesa. Esse arranjo se chama **cliente-servidor**.

**Na nuvem.** "Nuvem" é só um apelido para servidores de grandes empresas, alugados pela internet. Em vez de ter a própria cozinha, o restaurante aluga a cozinha de outra pessoa.

## 7.3 Bancos que não usam tabelas

Tudo o que vimos até aqui usa **tabelas**, a ideia de Codd. Esse é o tipo mais usado para os dados de empresas. Mas existem outros tipos de banco, criados para necessidades especiais. Eles são chamados, em conjunto, de **NoSQL**. Os mais conhecidos são quatro:

**Banco de documentos.** Em vez de espalhar os dados por várias tabelas, guarda **tudo de uma coisa junto, numa ficha só**, como uma pasta com todos os papéis de um cliente dentro. Muito usado em blogs, lojas virtuais e sites.

**Banco chave-valor.** É o mais simples de todos: funciona como o **guarda-volumes** do supermercado. Você entrega o número da ficha (a chave) e recebe de volta o que guardou (o valor). Rápido e sem complicação.

**Banco de grafos.** Guarda as coisas e as **ligações** entre elas, como uma teia. É ótimo para redes sociais ("quem é amigo de quem") e para sistemas de recomendação ("quem comprou isto também comprou aquilo").

::: {.fala .losangelo}
Um banco feito só de ligações? É o paraíso dos casamenteiros!
:::

**Banco de colunas largas.** Parece uma tabela, mas cada linha pode ter colunas diferentes da outra. É usado para quantidades gigantescas de dados.

::: {.caixa .guarde}
**💡 Guarde isto**

Nenhum tipo de banco é "melhor" que os outros. Cada um foi feito para um tipo de trabalho, como as ferramentas de uma caixa: martelo para prego, chave de fenda para parafuso.

Esta apostila ensina o **banco de tabelas (relacional)** porque ele é o mais usado e porque, quem entende de tabelas, aprende os outros com muito mais facilidade.
:::

## 7.4 Uma caixinha de curiosidades

- **SQLite está em toda parte.** Os criadores do SQLite estimam que ele é o banco de dados mais usado do mundo, mais do que todos os outros juntos, justamente porque mora dentro de bilhões de aparelhos.
- **A língua tem dois apelidos.** SQL pode ser lida letra por letra ("ésse-quê-éle") ou como "síquel", porque, quando foi criada na IBM, se chamava SEQUEL.
- **Os balõezinhos venceram.** O modelo de tabelas de Codd foi proposto em 1970 e, mais de cinquenta anos depois, continua sendo o mais usado para os dados de empresas.

::: {.fala .dado}
Mais de cinquenta anos! Mais velho que eu! (Bom, eu sou um dado. Tenho a idade da última vez que alguém me jogou.)
:::

## 7.5 Pegadinhas

::: {.caixa .pegadinha}
**⚠️ Pegadinha 1: "NoSQL é a versão nova e melhor"**

Não é "novo que substitui o velho". Os bancos NoSQL resolvem problemas específicos, e os bancos de tabelas continuam sendo a escolha principal para dados com regras e ligações bem definidas, como os da biblioteca. Muitas empresas usam os dois tipos ao mesmo tempo, cada um no seu trabalho.
:::

::: {.caixa .pegadinha}
**⚠️ Pegadinha 2: "Nuvem é um lugar no céu"**

A nuvem é feita de computadores bem reais, em prédios bem reais, de empresas bem reais. "Nuvem" é só o apelido de "computador de outra pessoa, que você usa pela internet".
:::

## 7.6 Exercícios

### Exercício 1 (quem é quem)

Ligue cada pessoa ao papel dela:

- a) A Rita, que todo dia confere se a cópia de segurança do banco foi feita.
- b) O Seu Jorge, que só usa o aplicativo para marcar consulta.
- c) A Bia, que conversou com a equipe do posto de saúde e desenhou o croqui do banco.
- d) O Caio, que criou o aplicativo de marcar consulta.

Papéis: usuário final, projetista, programador, administrador (DBA).

### Exercício 2 (qual banco?)

Que tipo de banco combina mais com cada caso?

- a) Uma rede social que quer sugerir "pessoas que você talvez conheça".
- b) O cadastro de leitores, livros e empréstimos de uma biblioteca, com regras bem definidas.
- c) Um site que só precisa lembrar, pelo número do visitante, quais produtos ele colocou no carrinho.

### Exercício 3 (onde mora?)

O aplicativo de anotações do seu celular funciona mesmo sem internet. Onde, provavelmente, mora o banco de dados dele: dentro do aparelho ou num servidor?

## 7.7 Gabarito comentado

::: gabarito
**Exercício 1:** a) Rita: administradora (DBA). b) Seu Jorge: usuário final. c) Bia: projetista. d) Caio: programador.

**Exercício 2:** a) Banco de grafos: o forte dele é a teia de ligações entre pessoas. b) Banco de tabelas (relacional): dados com regras e ligações bem definidas. c) Banco chave-valor: uma chave (o número do visitante) e um valor (o carrinho). Se você pensou num banco de documentos para o carrinho, também faz sentido: o importante é perceber que não é um caso que exige muitas tabelas ligadas.

**Exercício 3:** dentro do aparelho. Se funciona sem internet, os dados precisam estar guardados no próprio celular, muito provavelmente num banco pequeno como o SQLite.
:::

## O que você aprendeu na Parte 1

Chegamos ao fim da primeira parte! Veja o caminho que você fez:

1. **Dado** é o registro solto; com contexto, vira **informação**. (capítulo 1)
2. A **tabela** organiza os dados em linhas, colunas e células; a **planilha** é a tabela no computador. (capítulo 2)
3. Com muitos dados e muitas pessoas, a planilha sofre com **redundância** e **inconsistência**. A saída é guardar **cada dado num lugar só**. (capítulo 3)
4. O **SGBD** é a bibliotecária que cuida do banco de dados, confere as regras e protege tudo. (capítulo 4)
5. Construir um banco tem três etapas: **croqui (conceitual), planta (lógico) e obra (físico)**. (capítulo 5)
6. A ideia das tabelas veio de **Codd** e dos **conjuntos** da matemática: domínio, tupla, relação. (capítulo 6)
7. Existem várias pessoas, lugares e tipos de banco em volta dessa história. (este capítulo)

::: {.fala .integra}
Primeira parte concluída. Ninguém mexeu na estante. Estou orgulhosa.
:::

## Na próxima parte

Na **Parte 2: Desenhar antes de construir**, o lápis é do Losângelo. Você vai aprender a fazer o **croqui** de um banco de dados, passo a passo: descobrir as "coisas" que precisam ser guardadas (as **entidades**), as características delas (os **atributos**) e as ligações entre elas (os **relacionamentos**).

::: {.fala .losangelo}
Finalmente, minha parte! Tragam papel, lápis e o coração aberto.
:::

## Para saber mais

- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 1 apresenta as pessoas que trabalham com bancos de dados (administradores, projetistas, usuários finais e desenvolvedores) e o capítulo 2 explica a arquitetura cliente-servidor.
- **SQLITE.** *About SQLite* e *Most widely deployed and used database engine*. Páginas oficiais (em inglês) que explicam que o SQLite não tem um servidor separado, lê e escreve direto em arquivos comuns e está presente em bilhões de aparelhos. [Sobre o SQLite](https://sqlite.org/about.html) · [Onde ele está](https://sqlite.org/mostdeployed.html).
- **GOOGLE CLOUD.** *O que é um banco de dados NoSQL?* Página em português que apresenta os tipos de banco NoSQL: documentos, chave-valor, colunas largas e grafos. [Abrir a página](https://cloud.google.com/discover/what-is-nosql?hl=pt-BR).
- **MICROSOFT AZURE.** *O que é um banco de dados NoSQL?* Página em português com exemplos de uso, como os bancos de grafos em redes sociais e sistemas de recomendação. [Abrir a página](https://azure.microsoft.com/pt-br/overview/nosql-database/).
- **CHAMBERLIN, Don.** 50 years of queries. *Communications of the ACM*. Artigo (em inglês) que lembra que o modelo relacional, proposto em 1970, é o formato mais usado para os dados de empresas. [Ler o artigo](https://cacm.acm.org/research/50-years-of-queries).
