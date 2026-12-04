---
titulo: Vocabulário novo para coisas conhecidas
parte: Parte 3 · Do desenho às tabelas
numero: Capítulo 15
arquivo: capitulo-15.html
anterior: capitulo-14.html|Do texto ao diagrama
proximo: capitulo-16.html|As chaves
---

O croqui da Vira-Página ficou pronto no capítulo 14: retângulos, losangos, bolinhas e pares. Lindo. Só que o computador **não entende desenho**. A Dona Íntegra, que mora dentro do computador (capítulo 4), só trabalha com uma coisa: **tabelas**.

Lembra do capítulo 5? O croqui é o **conceitual**. Agora vem a **planta**, o modelo **lógico**: o mesmo banco, desenhado do jeito que o computador consegue guardar. A boa notícia: você já conhece tabelas desde o capítulo 2, quando o caderno virou planilha. Esta Parte 3 só vai dar nomes novos e regras novas para coisas que você já viu.

::: {.fala .integra}
Até que enfim. Retângulo, losango, bolinha... Agora, sim, vamos falar a minha língua.
:::

::: {.fala .losangelo}
E os meus losangos? Vão ser jogados fora?
:::

::: {.fala .integra}
Ninguém joga nada fora. Cada peça do seu desenho vai virar alguma coisa numa tabela. Você vai ver.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Neste capítulo você vai conhecer **6 palavras novas**: modelo lógico, tabela, linha, coluna, tipo de dado e nulo. Quase todas você já usou sem saber o nome técnico.
:::

## 15.1 Do croqui à planta

A planta de uma casa mostra a mesma casa do croqui, mas com medidas, paredes e portas no lugar exato. Com o banco de dados é igual.

::: {.caixa .palavra}
**📖 Palavra nova: modelo lógico**

**Modelo lógico** é o desenho do banco **em forma de tabelas**, com as colunas, as chaves e as ligações escritas do jeito que um banco relacional (capítulo 6) consegue guardar. É a **planta** da casa.

O croqui (conceitual) diz **o que existe**. A planta (lógico) diz **como vai ser guardado**.
:::

## 15.2 Tabela, linha e coluna

Você já viu tudo isso na planilha do capítulo 2. Agora, os nomes oficiais:

::: {.caixa .palavra}
**📖 Palavra nova: tabela**

**Tabela** é a **pilha de fichas inteira**, arrumada em linhas e colunas. Cada entidade do croqui costuma virar uma tabela.

Na Vira-Página: a tabela **leitores** guarda todos os leitores.
:::

::: {.caixa .palavra}
**📖 Palavra nova: linha**

**Linha** é **uma ficha** da pilha: todas as informações de **uma** ocorrência, deitadas lado a lado.

Também se chama **registro**, e Codd (capítulo 6) chamava de **tupla**. As três palavras querem dizer a mesma coisa.
:::

::: {.caixa .palavra}
**📖 Palavra nova: coluna**

**Coluna** é **um campo** da ficha, o mesmo em todas as linhas. Cada atributo do croqui costuma virar uma coluna.

Também se chama **campo**.
:::

Veja a tabela **leitores**, com três linhas:

| **carteirinha** | **nome** | **data_nascimento** | **bairro** |
| --- | --- | --- | --- |
| 1 | Ana Souza | 1990-03-15 | Vila Nova |
| 2 | Pedro Alves | 1985-07-02 | Centro |
| 3 | Carla Dias | 2012-11-20 | Vila Nova |

Leia assim: a **tabela** é o quadro inteiro; cada **linha** é um leitor; cada **coluna** é uma informação que todos os leitores têm.

### O dicionário de tradução

Guarde esta tabela. Ela é a ponte entre a Parte 2 e a Parte 3:

| **No croqui (Parte 2)** | **Na planta (Parte 3)** | **Na planilha (capítulo 2)** |
| --- | --- | --- |
| Entidade (retângulo) | Tabela | A aba inteira |
| Ocorrência (uma ficha) | Linha (registro, tupla) | Uma linha |
| Atributo (bolinha) | Coluna (campo) | Uma coluna |
| Valor | Valor numa célula | O que está escrito na célula |
| Chave (bolinha preta) | Chave primária | (não existia: era o seu problema) |

::: {.fala .dado}
Então eu sou um valor numa célula? Que rebaixamento.
:::

::: {.fala .integra}
Um valor bem guardado, Dado. Numa célula, ninguém te perde.
:::

## 15.3 Como dar nome a tabelas e colunas

O computador é muito mais exigente com nomes do que o papel. Nesta apostila, seguimos quatro costumes, aceitos por qualquer banco de dados:

1. **Sem acento e sem ç.** Escreve-se **emprestimos**, e não "empréstimos". Alguns programas aceitam acento, outros se confundem; sem acento, nunca dá problema.
2. **Sem espaço.** Onde haveria espaço, usa-se o sublinhado: **data_nascimento**. (O sublinhado é aquele tracinho embaixo: _ .)
3. **Tudo em letra minúscula.** Fica mais fácil de ler e de lembrar.
4. **Tabela no plural, coluna no singular.** A tabela é a pilha inteira, por isso **leitores**; cada coluna é um campo, por isso **nome**. Este é o costume desta apostila. Muitos livros e empresas usam a tabela no singular; os dois jeitos funcionam, desde que você escolha **um** e mantenha.

| **No croqui** | **Na planta** |
| --- | --- |
| Leitor | leitores |
| data de nascimento | data_nascimento |
| Empréstimo | emprestimos |
| Voluntário | voluntarios |

::: {.caixa .pegadinha}
**⚠️ Pegadinha: misturar os costumes**

Uma tabela **Leitores**, outra **livro**, uma coluna **DataNascimento** e outra **data_saida**. Funciona, mas obriga todo mundo a lembrar de cada nome do jeito exato em que foi escrito. Escolha um costume e use em tudo.
:::

## 15.4 Tipo de dado: o que cabe em cada coluna

Na ficha de papel, qualquer um escreve qualquer coisa em qualquer campo. "Telefone: não lembro." "Ano: mil novecentos e noventa." Na tabela, cada coluna aceita **um tipo** de informação só.

::: {.caixa .palavra}
**📖 Palavra nova: tipo de dado**

**Tipo de dado** é a regra que diz **que tipo de valor** uma coluna aceita: número, texto, data. É como as gavetas de um organizador de talheres: na gaveta do garfo, só entra garfo.
:::

Nesta apostila, vamos usar só **três tipos**, os mesmos que o SQLite (o programa da Parte 4) entende:

| **Tipo** | **O que guarda** | **Exemplos na Vira-Página** |
| --- | --- | --- |
| **INTEGER** (inteiro) | Números sem vírgula, que podem ser contados ou comparados | carteirinha, ano, código do livro |
| **TEXT** (texto) | Letras, palavras e também números que **não são para fazer conta** | nome, bairro, telefone, CNPJ |
| **TEXT** com data | Datas, sempre no formato **ano-mês-dia** | 2026-03-15 |

Duas perguntas para escolher o tipo certo:

**Pergunta 1: "Alguém vai fazer conta com isso?"** Ano dá para comparar ("livros de depois de 2016"): **INTEGER**. Telefone, ninguém soma: **TEXT**. O mesmo vale para CEP, CPF e CNPJ, que ainda por cima podem ter zero no começo ("01234") e pontinhos, que um número apagaria.

**Pergunta 2: "É uma data?"** Então escreva **ano-mês-dia**, com o ano primeiro: 2026-03-15. Parece estranho, mas tem um motivo muito esperto: nesse formato, a ordem alfabética **é a mesma** ordem do calendário. "2026-03-15" vem antes de "2026-10-01" tanto no alfabeto quanto no tempo. Esse formato é o padrão internacional ISO 8601, e é o jeito que o SQLite entende as datas guardadas como texto.

::: {.fala .losangelo}
Ano, mês, dia. Como um casamento: primeiro o ano em que se conheceram, depois o mês do pedido, depois o dia do sim!
:::

::: {.fala .integra}
Pela segunda vez, a comparação está correta. Estou preocupada.
:::

## 15.5 Nulo: a célula vazia

Lembra do apelido, no capítulo 11? Nem todo leitor tem. Na tabela, a célula do apelido do Pedro fica **vazia**. Essa célula vazia tem um nome especial.

::: {.caixa .palavra}
**📖 Palavra nova: nulo**

**Nulo** (em inglês, **NULL**) é o **vazio** de uma célula: quer dizer "**não sabemos**" ou "**não se aplica**".

Atenção: nulo **não é zero** e **não é um espaço em branco**. Zero é um número. Nulo é a ausência de qualquer valor.
:::

Para cada coluna, a planta precisa dizer: **pode ficar nula ou não?** A resposta vem do croqui:

- Atributo **comum** ou **chave** (obrigatório): **não pode** ficar nulo.
- Atributo **opcional (0,1)**: **pode** ficar nulo.

Na Vira-Página, a **data_devolucao** de um empréstimo fica **nula** enquanto o livro não volta. É assim que o banco sabe que o livro ainda está fora.

::: {.caixa .pegadinha}
**⚠️ Pegadinha: zero no lugar de nulo**

Escrever **0** na data de devolução para dizer "ainda não voltou". Zero é um valor: o banco vai achar que o livro voltou no "dia zero". Para "não tem", use nulo.
:::

## 15.6 O dicionário de dados ganha colunas

O dicionário da Parte 2 tinha: Entidade, Atributo, Tipo (comum, chave...), O que significa e Exemplo. Na planta, ele fica assim:

| **Tabela** | **Coluna** | **Tipo de dado** | **Pode ser nulo?** | **O que significa** | **Exemplo** |
| --- | --- | --- | --- | --- | --- |
| leitores | carteirinha | INTEGER | Não | Número único da carteirinha (chave) | 1 |
| leitores | nome | TEXT | Não | Nome completo do leitor | Ana Souza |
| leitores | data_nascimento | TEXT (data) | Sim | Data de nascimento, ano-mês-dia | 1990-03-15 |
| leitores | bairro | TEXT | Sim | Bairro, sempre escrito do mesmo jeito | Vila Nova |

## 15.7 Exercícios

### Exercício 1 (resolvido: só acompanhe)

A entidade **Aluno** da escola de música tem: matrícula (chave), nome, data de nascimento e nome social (opcional).

| **Tabela** | **Coluna** | **Tipo de dado** | **Pode ser nulo?** |
| --- | --- | --- | --- |
| alunos | matricula | INTEGER | Não (é a chave) |
| alunos | nome | TEXT | Não |
| alunos | data_nascimento | TEXT (data) | Não (todo aluno tem) |
| alunos | nome_social | TEXT | Sim (é opcional) |

### Exercício 2 (meio resolvido: complete)

A entidade **Produto** de uma loja tem: código (chave), descrição, preço e código de barras (alguns produtos artesanais não têm).

| **Tabela** | **Coluna** | **Tipo de dado** | **Pode ser nulo?** |
| --- | --- | --- | --- |
| ________ | codigo | INTEGER | ________ |
| produtos | ________ | TEXT | Não |
| produtos | preco | ________ (ver dica) | Não |
| produtos | codigo_barras | ________ | ________ |

**Dica:** preço tem centavos. Nesta apostila, usamos o tipo **REAL** para números com vírgula. Ele aparece de novo na Parte 4.

### Exercício 3 (sozinho)

Transforme em tabela, com tipos e "pode ser nulo?", a entidade **Vaga** (número da vaga, andar, coberta ou não) e a entidade **Morador** (código, nome, apartamento, telefone, e-mail opcional) do condomínio.

### Exercício 4 (que tipo?)

Escolha **INTEGER** ou **TEXT** para cada coluna e explique: a) CEP; b) quantidade de páginas de um livro; c) número da casa (pode ser "10A"); d) data de matrícula.

### Exercício 5 (caça ao erro)

O Dado escreveu esta coluna: **Data De Devolução**, tipo INTEGER, e colocou 0 nos livros que não voltaram. Encontre os **três** erros.

## 15.8 Gabarito comentado

::: gabarito
**Exercício 1:** é só acompanhar. Repare que o opcional do croqui virou "pode ser nulo" na planta.

**Exercício 2:** tabela **produtos**; codigo: **Não** (é a chave); coluna **descricao** (sem acento e sem ç!); preco: **REAL**; codigo_barras: **TEXT** (ninguém faz conta com ele, e pode começar com zero), **Sim** (alguns produtos não têm).

**Exercício 3:** uma resposta possível:

| **Tabela** | **Coluna** | **Tipo de dado** | **Pode ser nulo?** |
| --- | --- | --- | --- |
| vagas | numero | INTEGER | Não |
| vagas | andar | TEXT | Não |
| vagas | coberta | TEXT ("sim" ou "não") | Não |
| moradores | codigo | INTEGER | Não |
| moradores | nome | TEXT | Não |
| moradores | apartamento | TEXT | Não |
| moradores | telefone | TEXT | Não |
| moradores | email | TEXT | Sim |

O andar ficou TEXT porque pode ser "Subsolo 1". O apartamento ficou TEXT porque pode ser "302B". Se você escolheu INTEGER e justificou com "no meu condomínio só tem número", também está certo: o tipo depende da realidade.

**Exercício 4:** a) **TEXT**: ninguém soma CEP, e ele pode começar com zero. b) **INTEGER**: dá para comparar e somar páginas. c) **TEXT**: "10A" tem letra. d) **TEXT** no formato ano-mês-dia, como toda data nesta apostila.

**Exercício 5:** 1) O nome tem **espaços, acento e maiúsculas**: o certo é **data_devolucao**. 2) Data não é INTEGER: é **TEXT** no formato ano-mês-dia. 3) **Zero** não quer dizer "não voltou": o certo é deixar **nulo**.
:::

## O que você aprendeu

- O **modelo lógico** é a planta: o banco desenhado em tabelas.
- **Tabela** é a pilha de fichas; **linha** (registro, tupla) é uma ficha; **coluna** (campo) é um campo da ficha.
- Nomes **sem acento, sem espaço, em minúsculas**; tabela no plural e coluna no singular (costume desta apostila).
- **Tipo de dado** diz o que cabe na coluna: **INTEGER** (inteiro), **TEXT** (texto), **REAL** (número com vírgula). Data é TEXT no formato **ano-mês-dia**.
- **Nulo** é a célula vazia ("não sabemos" ou "não se aplica"). Nulo não é zero.
- O dicionário de dados ganha as colunas **Tipo de dado** e **Pode ser nulo?**.

## No próximo capítulo

A bolinha preta do croqui vai ganhar superpoderes. No **Capítulo 16: As chaves**, você vai conhecer a **chave primária**, que diferencia cada linha, e a **chave estrangeira**, a peça que faz uma tabela apontar para outra. É ela que deixa o Losângelo de fora do desenho sem perder nenhum casamento.

::: {.fala .losangelo}
Me deixar de fora? Eu exijo explicações!
:::

## Para saber mais

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Apresenta o modelo relacional (tabelas, colunas, linhas, chaves) e o caminho do modelo conceitual ao lógico.
- **CODD, Edgar F.** A relational model of data for large shared data banks. *Communications of the ACM*, v. 13, n. 6, p. 377-387, jun. 1970. O artigo que inventou as tabelas (relações), as linhas (tuplas) e as colunas, visto no capítulo 6.
- **SQLITE.** *Datatypes in SQLite*. Explica os tipos INTEGER, TEXT e REAL, e mostra que as datas podem ser guardadas como texto no formato ISO 8601, ano-mês-dia ("YYYY-MM-DD"). [Ler a documentação](https://www.sqlite.org/datatype3.html) (em inglês).
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 5 apresenta o modelo relacional, com os termos tabela, linha (tupla), coluna (atributo), domínio e o valor nulo.
