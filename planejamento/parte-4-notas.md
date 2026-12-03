# Notas para a Parte 4 (SQL)

## Método da "leitura literal" (pedido da Vera, 03/12/2026)

Para leitores de "cérebro literal": todo comando SQL novo é apresentado em três passos,
sempre nesta ordem:

1. **Tabela palavra por palavra**, com três colunas: Palavra | Tradução literal | Função.
   Inclui até a pontuação (parênteses, aspas simples, ponto e vírgula) e os nomes que nós
   escolhemos, marcados como "(nome)", "(tabela)", "(coluna)" ou "(valor)".
2. **A frase inteira, literal:** o comando "traduzido" em português na mesma ordem das
   palavras, com as palavras do SQL em MAIÚSCULAS.
3. **Em português corrido:** o que o comando quer dizer, numa frase do dia a dia.

### Exemplo de partida (Vira-Página), para o primeiro comando da Parte 4

SELECT * FROM emprestimos WHERE carteirinha = 1;

| Palavra | Tradução literal | Função |
| --- | --- | --- |
| SELECT | SELECIONE | Ordem para buscar e mostrar dados |
| * | (tudo) | Todas as colunas |
| FROM | DE | Indica de qual tabela |
| emprestimos | (tabela) | A tabela de empréstimos |
| WHERE | ONDE | Aqui significa "somente nas linhas em que" |
| carteirinha | (coluna) | A coluna carteirinha |
| = | IGUAL A | Sinal de comparação |
| 1 | (valor) | O número da carteirinha da Maria |
| ; | (ponto final) | Fim do comando |

Frase literal: SELECIONE tudo DE emprestimos ONDE carteirinha é IGUAL A 1.
Em português corrido: mostre todos os empréstimos da Maria.

### Exemplo avançado (regra de unicidade parcial), adaptado da explicação aprovada

CREATE UNIQUE INDEX livro_fora_unico ON emprestimos (codigo_livro) WHERE devolvido = 'nao';

Em português corrido: o mesmo livro não pode ter dois empréstimos em aberto ao mesmo tempo.
Atenção: índice com WHERE (índice parcial) funciona no PostgreSQL e no SQLite, mas não no MySQL.
Conferir na documentação oficial antes de publicar e citar a fonte.

### Aplicar também
- Capítulo 4 (seção 4.4) mostra um SELECT "só de curiosidade": avaliar com a Vera se ele
  já ganha a leitura literal.
