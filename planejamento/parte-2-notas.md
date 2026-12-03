# Notas para a Parte 2 (MER)

## Abertura do MER: a tabela das quatro peças (pedido da Vera, 03/12/2026)

Usar no começo da Parte 2 este formato de explicação, que a Vera aprovou em outra conversa,
adaptado aos exemplos da apostila (Biblioteca Vira-Página):

MER significa **Modelo Entidade-Relacionamento**, criado por Peter Chen em 1976.
É o desenho do banco antes de existir qualquer tabela (o croqui do capítulo 5), e tem quatro peças:

| Peça | O que é | Desenho no brModelo | Na Vira-Página |
| --- | --- | --- | --- |
| Entidade | Coisa que existe por si só | Retângulo | Leitor, Livro, Editora |
| Atributo | Informação que descreve algo | Bolinha ligada por um traço | nome, telefone, título |
| Relacionamento | Ligação entre entidades | Losango | Leitor *pega emprestado* Livro |
| Cardinalidade | Quantos de um lado combinam com quantos do outro | Números (1, N) nas linhas | 1 editora : N livros |

Cuidados:
- Cada peça ganha depois a sua seção, com exemplo do dia a dia primeiro e nome técnico depois.
- O Losângelo apresenta a tabela (ele é o losango).
- Fonte: CHEN, Peter P.-S. The entity-relationship model: toward a unified view of data.
  ACM Transactions on Database Systems, v. 1, n. 1, p. 9-36, 1976. Conferir link aberto antes de publicar.
- O exemplo "Leitor pega emprestado Livro" é muitos-para-muitos ao longo do tempo:
  guardar para a seção de entidade associativa (o Empréstimo). Para a primeira cardinalidade,
  usar Editora publica Livro (1:N), que é mais simples.
