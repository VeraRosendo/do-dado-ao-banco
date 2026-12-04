---
titulo: A biblioteca traduzida
parte: Parte 3 · Do desenho às tabelas
numero: Capítulo 20
arquivo: capitulo-20.html
anterior: capitulo-19.html|A tabela está arrumada?
proximo: capitulo-21.html|Onde rodar, sem instalar nada
---

No capítulo 14, o croqui da Vira-Página ficou pronto. Agora ele vai virar planta, seguindo a receita do capítulo 17, com os casos especiais do capítulo 18 e a vistoria do capítulo 19. No fim, você terá nas mãos **o projeto lógico completo** de um banco de dados de verdade.

::: {.fala .losangelo}
De novo um baile de formatura! Eu ainda tenho o lenço do capítulo 14.
:::

::: {.fala .integra}
Guarde o lenço. Hoje é dia de prancheta.
:::

::: {.caixa .guarde}
**💡 Guarde isto**

Este capítulo **não tem palavra nova**. Ele junta a Parte 3 inteira num só trabalho. Tenha à mão o croqui do capítulo 14: vamos andar com ele, peça por peça.
:::

## 20.1 O ponto de partida

O croqui do capítulo 14 tinha:

- **Entidades:** Editora, Livro, Autor, Leitor, Voluntário.
- **Ligações:** Editora publica Livro (1:N); Livro é escrito por Autor (N:N); Empréstimo, entidade associativa entre Leitor e Livro; Voluntário registra Empréstimo (1:N).
- **Atributos especiais:** telefone do leitor (multivalorado), endereço do leitor (composto), idade (derivada), data de devolução (opcional).

## 20.2 A receita, passo a passo

**Passo 1, entidades viram tabelas:** **editoras** (PK cnpj), **livros** (PK codigo), **autores** (PK codigo), **leitores** (PK carteirinha), **voluntarios** (PK codigo).

**Passo 2, atributos viram colunas:**

- O **endereço** é composto: o pai some, ficam **rua**, **numero** e **bairro** em leitores.
- A **idade** é derivada: não vira coluna.
- O **telefone** do leitor é multivalorado: vira a tabela **telefones** (carteirinha, telefone), com chave primária no par.
- O telefone do **voluntário** é um só (comum): fica como coluna em voluntarios.

**Passo 3, ligações 1:N viram setinhas:**

- Editora publica Livro, com (1,1) ao lado de Editora: setinha **cnpj_editora** em livros, que **não pode ser nula**.

**Passo 4, ligações N:N viram tabelas:**

- Livro é escrito por Autor: tabela **autorias** (codigo_livro, codigo_autor), com chave primária no par.

**Casos especiais (capítulo 18):**

- **Empréstimo** é entidade associativa e o par leitor-livro se repete: vira a tabela **emprestimos**, com a chave artificial **numero**, as setinhas **codigo_livro** e **carteirinha**, as três datas e, por causa de "Voluntário registra Empréstimo" (1:N, com o "muitos" do lado do empréstimo), a setinha **codigo_voluntario**.

## 20.3 A planta da Vira-Página

![As oito tabelas da Vira-Página com as suas colunas e chaves: editoras, livros, autorias, autores, voluntarios, emprestimos, leitores e telefones. As setas mostram as chaves estrangeiras: livros aponta para editoras; autorias aponta para livros e para autores; emprestimos aponta para livros, leitores e voluntarios; telefones aponta para leitores](imagens/p3-esquema-viragina.png){width=100%}

São **oito tabelas** e **sete setinhas**. Siga cada seta com o dedo e leia em voz alta: "cada livro aponta para a sua editora", "cada autoria aponta para um livro e para um autor", "cada empréstimo aponta para um livro, um leitor e um voluntário", "cada telefone aponta para o seu leitor".

::: {.fala .dado}
Cinco retângulos viraram oito tabelas. A família cresceu!
:::

::: {.fala .integra}
Cresceu na medida certa: uma tabela para cada coisa, e cada coisa no seu lugar.
:::

## 20.4 O dicionário de dados completo

Na Parte 3, o dicionário ganha a última coluna: **Regras**, onde se anota o que o banco deve cobrar (chave, setinha, não repetir, não ficar nulo e as regras da biblioteca).

| **Tabela** | **Coluna** | **Tipo** | **Nulo?** | **Regras** | **O que significa** |
| --- | --- | --- | --- | --- | --- |
| editoras | cnpj | TEXT | Não | Chave primária | CNPJ da editora |
| editoras | nome | TEXT | Não | | Nome da editora |
| editoras | cidade | TEXT | Sim | | Cidade da sede |
| livros | codigo | INTEGER | Não | Chave primária | Número da etiqueta (um por exemplar) |
| livros | titulo | TEXT | Não | | Título na capa |
| livros | ano | INTEGER | Sim | Maior que 1400 | Ano de publicação da edição |
| livros | cnpj_editora | TEXT | Não | Aponta para editoras | Editora do livro |
| autores | codigo | INTEGER | Não | Chave primária | Número dado ao autor |
| autores | nome | TEXT | Não | | Nome do autor |
| autores | nacionalidade | TEXT | Sim | | País de origem |
| autorias | codigo_livro | INTEGER | Não | Chave primária (com codigo_autor); aponta para livros | O livro |
| autorias | codigo_autor | INTEGER | Não | Chave primária (com codigo_livro); aponta para autores | Um autor do livro |
| leitores | carteirinha | INTEGER | Não | Chave primária | Número da carteirinha |
| leitores | nome | TEXT | Não | | Nome completo |
| leitores | data_nascimento | TEXT (data) | Sim | Formato ano-mês-dia | Data de nascimento (a idade é calculada) |
| leitores | rua | TEXT | Sim | | Parte do endereço |
| leitores | numero | TEXT | Sim | | Parte do endereço (pode ter letra: "10A") |
| leitores | bairro | TEXT | Sim | | Parte do endereço, usada nas entregas |
| telefones | carteirinha | INTEGER | Não | Chave primária (com telefone); aponta para leitores | O leitor |
| telefones | telefone | TEXT | Não | Chave primária (com carteirinha) | Um telefone do leitor |
| voluntarios | codigo | INTEGER | Não | Chave primária | Número do voluntário |
| voluntarios | nome | TEXT | Não | | Nome completo |
| voluntarios | telefone | TEXT | Sim | | Telefone de contato |
| emprestimos | numero | INTEGER | Não | Chave primária | Número do empréstimo |
| emprestimos | codigo_livro | INTEGER | Não | Aponta para livros | Livro emprestado |
| emprestimos | carteirinha | INTEGER | Não | Aponta para leitores | Quem pegou |
| emprestimos | codigo_voluntario | INTEGER | Não | Aponta para voluntarios | Quem registrou |
| emprestimos | data_saida | TEXT (data) | Não | | Dia em que o livro saiu |
| emprestimos | data_prevista | TEXT (data) | Não | Não pode ser antes da data_saida | Dia combinado para devolver |
| emprestimos | data_devolucao | TEXT (data) | Sim | Nula enquanto o livro está fora | Dia em que o livro voltou |

E três **regras da biblioteca** que não cabem numa coluna só, mas vão para o dicionário para ninguém esquecer:

1. **Todo leitor tem pelo menos um telefone** (o (1,n) do croqui). Quem cobra é o cadastro, no balcão.
2. **Todo livro tem pelo menos um autor** (o (1,n) ao lado de Autor). Também cobrado no cadastro.
3. **O mesmo livro não pode ter dois empréstimos em aberto ao mesmo tempo.** Afinal, um exemplar não pode estar na mão de duas pessoas. Na Parte 4, você vai ver que essa regra **pode** ser ensinada à Dona Íntegra, com um comando especial.

::: {.fala .integra}
Três regras anotadas. Regra que não está escrita não existe.
:::

## 20.5 A vistoria final

| **Teste** | **Resultado** |
| --- | --- |
| Toda tabela tem chave primária? | Sim, as oito |
| Alguma célula guarda lista? (1FN) | Não: os telefones foram para tabela própria |
| Nas chaves de duas colunas (autorias, telefones), alguma coluna depende de um pedaço só? (2FN) | Não: essas tabelas só têm as colunas da chave |
| Alguma coluna depende de outra que não é a chave? (3FN) | Não: a cidade da editora está em editoras, o nome do leitor em leitores |
| Toda setinha aponta para uma chave primária? | Sim, as sete |
| Nenhum derivado guardado? | Sim: a idade não virou coluna |

Aprovada.

## 20.6 Exercícios

Estes são os projetos do capítulo 14, agora passados para a planta.

### Exercício 1 (guiado: a horta)

Croqui do capítulo 14, exercício 1: **Voluntário (1,n)** ◇ cuida de ◇ **(0,n) Canteiro**, com o atributo **dia da rega** no losango. Canteiro tem número, tamanho e tipo de planta; Voluntário tem código, nome e telefone multivalorado.

**Dicas:** quantas ligações N:N? Onde mora o dia da rega? Quantas tabelas no total?

### Exercício 2 (sozinho: o clube de corrida)

Croqui do capítulo 14, exercício 2: Atleta (número de inscrição, nome, data de nascimento, e-mail opcional), Prova (código, nome, data, distância), Empresa (CNPJ, nome, telefone); Empresa organiza Prova (1:N); Atleta corre Prova (N:N), com o tempo de chegada no losango.

Faça a planta completa, com o dicionário de dados e a vistoria.

### Exercício 3 (desafio: a escola de dança)

Croqui do capítulo 14, exercício 4: Pessoa (código, nome, telefone), especializada em Aluna (data de matrícula) e Professora (valor da hora-aula), total e exclusiva; Turma (código, estilo, horário); Professora dá Turma (1:N); Aluna se matricula em Turma (N:N); Aluna indica Aluna (autorrelacionamento 1:N).

Escolha um dos três jeitos de traduzir a especialização e justifique. Depois, faça a planta completa.

## 20.7 Gabarito comentado

::: gabarito
**Exercício 1:** **canteiros** (numero PK, tamanho, tipo_planta) · **voluntarios** (codigo PK, nome) · **telefones_voluntarios** (codigo_voluntario FK, telefone; PK o par) · **cuidados** (codigo_voluntario FK, numero_canteiro FK, **dia_rega**; PK o par). Uma ligação N:N (cuidados), um multivalorado (telefones), quatro tabelas no total. O dia da rega seguiu o losango, que virou a tabela cuidados.

**Exercício 2:** **empresas** (cnpj PK, nome, telefone) · **provas** (codigo PK, nome, data, distancia, cnpj_empresa FK não nulo) · **atletas** (numero_inscricao PK, nome, data_nascimento, email pode ser nulo) · **participacoes** (numero_inscricao FK, codigo_prova FK, tempo_chegada; PK o par). Tipos: distancia **REAL** (pode ser 21,1 km); tempo_chegada **TEXT** no formato "horas:minutos:segundos" (ou INTEGER em segundos, se o clube quiser fazer contas). Vistoria: todas passam nos três testes.

**Exercício 3:** com o **jeito 2** (geral + tipos), que é o mais fiel e permite ligar cada relacionamento ao tipo certo: **pessoas** (codigo PK, nome, telefone) · **alunas** (codigo PK FK para pessoas, data_matricula, **indicada_por** FK para alunas, pode ser nula) · **professoras** (codigo PK FK para pessoas, valor_hora) · **turmas** (codigo PK, estilo, horario, codigo_professora FK não nulo) · **matriculas** (codigo_aluna FK, codigo_turma FK; PK o par). Repare que a setinha da indicação aponta para **alunas** (só aluna indica aluna), e a de turmas aponta para **professoras** (só professora dá turma). Com o jeito 1 (uma tabela pessoas com "tipo"), essas duas regras ficariam mais difíceis de garantir.
:::

## O que você aprendeu na Parte 3

- O **modelo lógico** (planta) guarda o banco em **tabelas**, **linhas** e **colunas**, com **tipos de dado** e o **nulo** para o vazio.
- **Chave primária** identifica a linha; **chave estrangeira** é a setinha que liga uma tabela a outra; a **integridade referencial** impede setinha para o nada.
- A **receita de tradução**: entidade → tabela; atributos → colunas (composto em pedaços, derivado fora, multivalorado em tabela própria); 1:N → setinha do lado do "muitos"; N:N → tabela nova; 1:1 → setinha que não repete.
- **Casos especiais**: o atributo segue o losango; associativa vira tabela (com chave artificial se o par repete); autorrelacionamento aponta para a própria tabela; especialização tem três jeitos.
- A **vistoria** (formas normais): a chave, a chave inteira e nada além da chave.

## Na próxima parte

A planta está pronta e aprovada. Agora falta **construir a casa**. Na **Parte 4: O banco ganha vida**, você vai escrever, na língua da Dona Íntegra (o SQL), os comandos que criam estas oito tabelas, guardam os dados, fazem perguntas ao banco e corrigem o que estiver errado. Tudo no navegador, sem instalar nada, e com cada comando lido palavra por palavra.

::: {.fala .integra}
Enfim, a obra. Tragam os capacetes.
:::

::: {.fala .dado}
Eu já estou de chapéu. Serve?
:::

## Para saber mais

- **HEUSER, Carlos Alberto.** *Projeto de banco de dados*. 6. ed. Porto Alegre: Bookman, 2009. Traz exemplos completos de transformação de um modelo ER em um esquema relacional.
- **ELMASRI, Ramez; NAVATHE, Shamkant B.** *Sistemas de banco de dados*. 7. ed. São Paulo: Pearson, 2018. O capítulo 9 faz o mapeamento completo do exemplo EMPRESA, do diagrama às tabelas.
- **brModeloWeb**, que, além do modelo conceitual, também permite desenhar o modelo lógico: [www.brmodeloweb.com](https://www.brmodeloweb.com).
