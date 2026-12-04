"""Desenhos da Parte 3: tabelas (o modelo lógico) com chaves e setas.

Uso: python3 fonte/desenhos_p3.py  -> grava imagens/p3-*.png
"""
import pathlib
import subprocess

SAIDA = pathlib.Path(__file__).resolve().parent.parent / "imagens"
COR = {"cab": "#2f8f83", "cabtx": "#ffffff", "corpo": "#ffffff", "borda": "#2f8f83", "texto": "#3b2f27",
       "pk": "#c98a00", "fk": "#7b5cd6", "fundo": "#fffaf3", "seta": "#7b5cd6"}
LARG, CAB, LIN = 270, 40, 30


class Esquema:
    def __init__(self, w, h):
        self.w, self.h, self.t, self.s, self.pos = w, h, {}, [], {}

    def tabela(self, nome, x, y, colunas):
        """colunas: lista de (nome, marca) com marca '' / 'PK' / 'FK' / 'PK FK'."""
        self.t[nome] = (x, y, colunas)
        for i, (c, _) in enumerate(colunas):
            self.pos[(nome, c)] = (x, y + CAB + LIN * i + LIN / 2)

    def seta(self, origem, coluna, destino, lado_o="d", lado_d="e", via=None):
        x, y, cols = self.t[origem]
        _, cy = self.pos[(origem, coluna)]
        x1 = x + LARG if lado_o == "d" else x
        dx, dy, _ = self.t[destino]
        alvo_y = dy + CAB + LIN / 2
        x2 = dx if lado_d == "e" else dx + LARG
        if lado_d == "c":
            x2, alvo_y = dx + LARG / 2, dy + CAB + LIN * len(self.t[destino][2])
        if lado_d == "t":
            x2, alvo_y = dx + LARG / 2, dy
        pts = [(x1, cy)] + (via or []) + [(x2, alvo_y)]
        d = "M" + " L".join(f"{a},{b}" for a, b in pts)
        self.s.append(f'<path d="{d}" fill="none" stroke="{COR["seta"]}" stroke-width="2.5" marker-end="url(#ponta)"/>')

    def salvar(self, nome):
        partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">',
                  f'<defs><marker id="ponta" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto">'
                  f'<path d="M0,0 L12,6 L0,12 z" fill="{COR["seta"]}"/></marker></defs>',
                  f'<rect width="{self.w}" height="{self.h}" fill="{COR["fundo"]}"/>']
        partes += self.s
        for nome_t, (x, y, cols) in self.t.items():
            h = CAB + LIN * len(cols)
            partes.append(f'<rect x="{x}" y="{y}" width="{LARG}" height="{h}" rx="10" fill="{COR["corpo"]}" stroke="{COR["borda"]}" stroke-width="2.5"/>')
            partes.append(f'<path d="M{x},{y + CAB} v-{CAB - 10} a10,10 0 0 1 10,-10 h{LARG - 20} a10,10 0 0 1 10,10 v{CAB - 10} z" fill="{COR["cab"]}"/>')
            partes.append(f'<text x="{x + LARG / 2}" y="{y + 27}" font-family="Poppins, sans-serif" font-size="20" font-weight="700" fill="{COR["cabtx"]}" text-anchor="middle">{nome_t}</text>')
            for i, (c, m) in enumerate(cols):
                cy = y + CAB + LIN * i + 21
                peso = "700" if "PK" in m else "400"
                partes.append(f'<text x="{x + 14}" y="{cy}" font-family="Inter, sans-serif" font-size="17" font-weight="{peso}" fill="{COR["texto"]}">{c}</text>')
                if m:
                    cor = COR["pk"] if m.startswith("PK") else COR["fk"]
                    partes.append(f'<text x="{x + LARG - 12}" y="{cy}" font-family="Inter, sans-serif" font-size="14" font-weight="700" fill="{cor}" text-anchor="end">{m}</text>')
        partes.append("</svg>")
        svg = pathlib.Path("/tmp") / f"{nome}.svg"
        svg.write_text("".join(partes), encoding="utf-8")
        subprocess.run(["rsvg-convert", str(svg), "-o", str(SAIDA / f"{nome}.png")], check=True)
        print("desenho:", nome)


def todos():
    # Capítulo 16: uma chave estrangeira (livros -> editoras)
    e = Esquema(720, 230)
    e.tabela("editoras", 30, 30, [("cnpj", "PK"), ("nome", ""), ("cidade", "")])
    e.tabela("livros", 420, 30, [("codigo", "PK"), ("titulo", ""), ("ano", ""), ("cnpj_editora", "FK")])
    e.seta("livros", "cnpj_editora", "editoras", lado_o="e", lado_d="d", via=[(350, 175), (350, 85)])
    e.salvar("p3-chave-estrangeira")

    # Capítulo 17: N:N vira tabela nova (livros, autorias, autores)
    e = Esquema(1020, 230)
    e.tabela("livros", 30, 30, [("codigo", "PK"), ("titulo", ""), ("ano", ""), ("cnpj_editora", "FK")])
    e.tabela("autorias", 375, 30, [("codigo_livro", "PK FK"), ("codigo_autor", "PK FK")])
    e.tabela("autores", 720, 30, [("codigo", "PK"), ("nome", ""), ("nacionalidade", "")])
    e.seta("autorias", "codigo_livro", "livros", lado_o="e", lado_d="d")
    e.seta("autorias", "codigo_autor", "autores", lado_o="d", lado_d="e", via=[(695, 115), (695, 85)])
    e.salvar("p3-tabela-de-ligacao")

    # Capítulo 20: o esquema completo da Vira-Página
    e = Esquema(1260, 650)
    e.tabela("editoras", 20, 30, [("cnpj", "PK"), ("nome", ""), ("cidade", "")])
    e.tabela("livros", 340, 30, [("codigo", "PK"), ("titulo", ""), ("ano", ""), ("cnpj_editora", "FK")])
    e.tabela("autorias", 660, 30, [("codigo_livro", "PK FK"), ("codigo_autor", "PK FK")])
    e.tabela("autores", 975, 30, [("codigo", "PK"), ("nome", ""), ("nacionalidade", "")])
    e.tabela("voluntarios", 20, 400, [("codigo", "PK"), ("nome", ""), ("telefone", "")])
    e.tabela("emprestimos", 340, 340, [("numero", "PK"), ("codigo_livro", "FK"), ("carteirinha", "FK"),
                                         ("codigo_voluntario", "FK"), ("data_saida", ""), ("data_prevista", ""),
                                         ("data_devolucao", "")])
    e.tabela("leitores", 660, 400, [("carteirinha", "PK"), ("nome", ""), ("data_nascimento", ""), ("rua", ""),
                                     ("numero", ""), ("bairro", "")])
    e.tabela("telefones", 975, 400, [("carteirinha", "PK FK"), ("telefone", "PK")])
    e.seta("livros", "cnpj_editora", "editoras", lado_o="e", lado_d="d", via=[(315, 175), (315, 85)])
    e.seta("autorias", "codigo_livro", "livros", lado_o="e", lado_d="d", via=[(635, 85)])
    e.seta("autorias", "codigo_autor", "autores", lado_o="d", lado_d="e", via=[(950, 115), (950, 85)])
    e.seta("emprestimos", "carteirinha", "leitores", lado_o="d", lado_d="e")
    e.seta("emprestimos", "codigo_livro", "livros", lado_o="e", lado_d="c", via=[(315, 425), (315, 290), (475, 290)])
    e.seta("emprestimos", "codigo_voluntario", "voluntarios", lado_o="e", lado_d="d", via=[(325, 485), (325, 455)])
    e.seta("telefones", "carteirinha", "leitores", lado_o="e", lado_d="d", via=None)
    e.salvar("p3-esquema-viragina")


if __name__ == "__main__":
    todos()
