-- Do Dado ao Banco: o banco da Biblioteca Comunitária Vira-Página
-- Para rodar no SQLite (por exemplo, em https://sqlite.org/fiddle)
-- Licença CC BY-SA 4.0. Vera Lúcia Rosendo em parceria com Claude (Anthropic).

PRAGMA foreign_keys = ON;

-- 1. As tabelas (a planta da Parte 3, em SQL)

CREATE TABLE editoras (
  cnpj    TEXT PRIMARY KEY,
  nome    TEXT NOT NULL,
  cidade  TEXT
);

CREATE TABLE livros (
  codigo        INTEGER PRIMARY KEY,
  titulo        TEXT NOT NULL,
  ano           INTEGER CHECK (ano > 1400),
  cnpj_editora  TEXT NOT NULL REFERENCES editoras (cnpj)
);

CREATE TABLE autores (
  codigo         INTEGER PRIMARY KEY,
  nome           TEXT NOT NULL,
  nacionalidade  TEXT
);

CREATE TABLE autorias (
  codigo_livro  INTEGER NOT NULL REFERENCES livros (codigo),
  codigo_autor  INTEGER NOT NULL REFERENCES autores (codigo),
  PRIMARY KEY (codigo_livro, codigo_autor)
);

CREATE TABLE leitores (
  carteirinha      INTEGER PRIMARY KEY,
  nome             TEXT NOT NULL,
  data_nascimento  TEXT,
  rua              TEXT,
  numero           TEXT,
  bairro           TEXT
);

CREATE TABLE telefones (
  carteirinha  INTEGER NOT NULL REFERENCES leitores (carteirinha),
  telefone     TEXT NOT NULL,
  PRIMARY KEY (carteirinha, telefone)
);

CREATE TABLE voluntarios (
  codigo    INTEGER PRIMARY KEY,
  nome      TEXT NOT NULL,
  telefone  TEXT
);

CREATE TABLE emprestimos (
  numero             INTEGER PRIMARY KEY,
  codigo_livro       INTEGER NOT NULL REFERENCES livros (codigo),
  carteirinha        INTEGER NOT NULL REFERENCES leitores (carteirinha),
  codigo_voluntario  INTEGER NOT NULL REFERENCES voluntarios (codigo),
  data_saida         TEXT NOT NULL,
  data_prevista      TEXT NOT NULL,
  data_devolucao     TEXT,
  CHECK (data_prevista >= data_saida)
);

-- Regra da biblioteca: o mesmo livro não pode ter dois empréstimos em aberto.
CREATE UNIQUE INDEX livro_fora_unico ON emprestimos (codigo_livro) WHERE data_devolucao IS NULL;

-- 2. Os dados de exemplo

INSERT INTO editoras VALUES ('11.111.111/0001-11', 'Editora Exemplo', 'São Paulo');
INSERT INTO editoras VALUES ('22.222.222/0001-22', 'Editora Horizonte', 'Vitória');
INSERT INTO editoras VALUES ('33.333.333/0001-33', 'Editora Aurora', 'Rio de Janeiro');

INSERT INTO livros VALUES (1024, 'Dom Casmurro', 2019, '11.111.111/0001-11');
INSERT INTO livros VALUES (1025, 'Dom Casmurro', 2019, '11.111.111/0001-11');
INSERT INTO livros VALUES (2001, 'O Cortiço', 2015, '22.222.222/0001-22');
INSERT INTO livros VALUES (3001, 'Contos da Vila', 2022, '22.222.222/0001-22');

INSERT INTO autores VALUES (77, 'Machado de Assis', 'Brasil');
INSERT INTO autores VALUES (78, 'Aluísio Azevedo', 'Brasil');
INSERT INTO autores VALUES (90, 'Rosa Lima', 'Brasil');
INSERT INTO autores VALUES (91, 'Bruno Lima', 'Brasil');

INSERT INTO autorias VALUES (1024, 77);
INSERT INTO autorias VALUES (1025, 77);
INSERT INTO autorias VALUES (2001, 78);
INSERT INTO autorias VALUES (3001, 90);
INSERT INTO autorias VALUES (3001, 91);

INSERT INTO leitores VALUES (1, 'Ana Souza', '1990-03-15', 'Rua das Flores', '10', 'Vila Nova');
INSERT INTO leitores VALUES (2, 'Pedro Alves', '1985-07-02', 'Rua do Sol', '45', 'Centro');
INSERT INTO leitores VALUES (3, 'Carla Dias', '2012-11-20', 'Rua das Flores', '88', 'Vila Nova');

INSERT INTO telefones VALUES (1, '(27) 99999-0001');
INSERT INTO telefones VALUES (1, '(27) 3333-0001');
INSERT INTO telefones VALUES (2, '(27) 98888-0002');
INSERT INTO telefones VALUES (3, '(27) 97777-0003');

INSERT INTO voluntarios VALUES (5, 'Bruno Lima', '(27) 96666-0005');
INSERT INTO voluntarios VALUES (6, 'Lúcia Prado', '(27) 95555-0006');

INSERT INTO emprestimos VALUES (1, 1024, 1, 5, '2026-03-03', '2026-03-17', '2026-03-15');
INSERT INTO emprestimos VALUES (2, 2001, 1, 5, '2026-04-15', '2026-04-29', NULL);
INSERT INTO emprestimos VALUES (3, 1024, 2, 6, '2026-05-20', '2026-06-03', '2026-06-01');
INSERT INTO emprestimos VALUES (4, 3001, 3, 6, '2026-05-22', '2026-06-05', NULL);
INSERT INTO emprestimos VALUES (5, 1024, 1, 5, '2026-10-01', '2026-10-15', NULL);
