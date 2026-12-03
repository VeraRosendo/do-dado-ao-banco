"""Desenha os diagramas Entidade-Relacionamento da apostila (estilo brModelo / Heuser).

Uso: python3 fonte/desenhos.py   -> gera os PNG em imagens/
Cada diagrama é descrito por uma lista de elementos com coordenadas.
"""
import math
import pathlib
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "imagens"

COR = {"ent": ("#fbe3d6", "#d9653a"), "rel": ("#ece5fb", "#7b5cd6"), "texto": "#3b2f27",
       "linha": "#3b2f27", "card": "#7b5cd6", "attr": "#2f8f83", "fundo": "#fffaf3"}
EW, EH = 170, 62      # entidade
RW, RH = 150, 86      # relacionamento (losango)


class Diagrama:
    def __init__(self, largura, altura):
        self.w, self.h = largura, altura
        self.linhas, self.formas, self.textos = [], [], []
        self.pos = {}

    # ---------- elementos ----------
    def entidade(self, nome, x, y, rotulo=None, w=EW):
        self.pos[nome] = ("ent", x, y, w, EH)
        f, b = COR["ent"]
        self.formas.append(f'<rect x="{x-w/2}" y="{y-EH/2}" width="{w}" height="{EH}" rx="8" fill="{f}" stroke="{b}" stroke-width="4"/>')
        self._t(x, y + 9, rotulo or nome, 26, bold=True)

    def relacionamento(self, nome, x, y, rotulo=None, w=RW):
        self.pos[nome] = ("rel", x, y, w, RH)
        f, b = COR["rel"]
        pts = f"{x},{y-RH/2} {x+w/2},{y} {x},{y+RH/2} {x-w/2},{y}"
        self.formas.append(f'<polygon points="{pts}" fill="{f}" stroke="{b}" stroke-width="4"/>')
        linhas = (rotulo or nome).split("\n")
        for i, l in enumerate(linhas):
            self._t(x, y + 7 + (i - (len(linhas) - 1) / 2) * 22, l, 19, bold=True)

    def associativa(self, nome, x, y, rotulo, w=RW):
        """Entidade associativa: losango dentro de um retângulo."""
        f, b = COR["ent"]
        self.formas.append(f'<rect x="{x-w/2-18}" y="{y-RH/2-12}" width="{w+36}" height="{RH+24}" rx="6" fill="{f}" stroke="{b}" stroke-width="4"/>')
        self.relacionamento(nome, x, y, rotulo, w)
        self.pos[nome] = ("ent", x, y, w + 36, RH + 24)

    def liga(self, a, b, card=None, card_lado="a", papel=None, via=None):
        """Liga a e b; a cardinalidade fica junto do elemento card_lado."""
        _, ax, ay, *_ = self.pos[a]
        _, bx, by, *_ = self.pos[b]
        if via:
            pts = [(ax, ay)] + via + [(bx, by)]
        else:
            pts = [(ax, ay), (bx, by)]
        d = " ".join(f"{p[0]},{p[1]}" for p in pts)
        self.linhas.append(f'<polyline points="{d}" fill="none" stroke="{COR["linha"]}" stroke-width="3"/>')
        if card:
            alvo = a if card_lado == "a" else b
            seg = (pts[0], pts[1]) if card_lado == "a" else (pts[-1], pts[-2])
            self._card(alvo, seg, card, papel)

    def atributo(self, dono, nome, x, y, chave=False, lado="direita", card=None):
        _, ox, oy, w, h = self.pos[dono]
        self.linhas.append(f'<line x1="{ox}" y1="{oy}" x2="{x}" y2="{y}" stroke="{COR["linha"]}" stroke-width="2.5"/>')
        cheio = COR["texto"] if chave else "#fff"
        self.textos.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{cheio}" stroke="{COR["texto"]}" stroke-width="2.5"/>')
        rot = nome + (f" {card}" if card else "")
        if lado == "direita":
            self._t(x + 14, y + 7, rot, 19, anchor="start")
        elif lado == "esquerda":
            self._t(x - 14, y + 7, rot, 19, anchor="end")
        elif lado == "cima":
            self._t(x, y - 16, rot, 19)
        else:
            self._t(x, y + 30, rot, 19)
        self.pos[nome] = ("attr", x, y, 16, 16)

    def especializa(self, pai, filhos, x, y, rotulo=""):
        """Triângulo de especialização abaixo do pai, ligado aos filhos."""
        _, px, py, *_ = self.pos[pai]
        self.linhas.append(f'<line x1="{px}" y1="{py}" x2="{x}" y2="{y-28}" stroke="{COR["linha"]}" stroke-width="3"/>')
        for f in filhos:
            _, fx, fy, *_ = self.pos[f]
            self.linhas.append(f'<polyline points="{x},{y+20} {x},{y+45} {fx},{y+45} {fx},{fy}" fill="none" stroke="{COR["linha"]}" stroke-width="3"/>')
        self.formas.append(f'<polygon points="{x},{y-30} {x+30},{y+22} {x-30},{y+22}" fill="#fff8e1" stroke="#c9a227" stroke-width="4"/>')
        if rotulo:
            self._t(x + 44, y + 10, rotulo, 18, anchor="start", cor="#9a7b10")

    def nota(self, x, y, texto, tam=19, cor="#7a6a5c", anchor="middle"):
        self._t(x, y, texto, tam, cor=cor, anchor=anchor)

    # ---------- auxiliares ----------
    def _t(self, x, y, s, tam, bold=False, anchor="middle", cor=None):
        peso = ' font-weight="700"' if bold else ""
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        self.textos.append(f'<text x="{x}" y="{y}" font-family="Poppins" font-size="{tam}"{peso} text-anchor="{anchor}" fill="{cor or COR["texto"]}">{s}</text>')

    def _card(self, alvo, seg, card, papel):
        tipo, cx, cy, w, h = self.pos[alvo]
        (x1, y1), (x2, y2) = seg
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        # distância do centro até a borda do retângulo, na direção da linha
        tx = (w / 2) / abs(ux) if ux else 1e9
        ty = (h / 2) / abs(uy) if uy else 1e9
        t = min(tx, ty) + 30
        px, py = x1 + ux * t, y1 + uy * t
        nx, ny = -uy, ux
        if ny > 0 or (ny == 0 and nx < 0):
            nx, ny = -nx, -ny
        if papel and abs(nx) > 0.7:
            lx, ly, anc = px + nx * 12, py + 7, ("start" if nx > 0 else "end")
        else:
            lx, ly, anc = px + nx * 18, py + ny * 18 + 7, "middle"
        self.textos.append(f'<text x="{lx}" y="{ly}" font-family="Poppins" font-size="21" font-weight="700" text-anchor="{anc}" fill="{COR["card"]}">{card}</text>')
        if papel:
            anc = "middle"
            if abs(nx) > 0.7:
                anc = "end" if nx > 0 else "start"
            self.textos.append(f'<text x="{px - nx * 14}" y="{py - ny * 22 + 7}" font-family="Poppins" font-size="17" font-style="italic" text-anchor="{anc}" fill="#7a6a5c">{papel}</text>')

    def salvar(self, nome):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               f'<rect width="{self.w}" height="{self.h}" fill="{COR["fundo"]}"/>'
               + "".join(self.linhas) + "".join(self.formas) + "".join(self.textos) + "</svg>")
        caminho_svg = pathlib.Path("/tmp") / f"{nome}.svg"
        caminho_svg.write_text(svg, encoding="utf-8")
        subprocess.run(["rsvg-convert", str(caminho_svg), "-o", str(SAIDA / f"{nome}.png")], check=True)
        print("desenho:", nome)


def todos():
    # ---- Parte 2, cap. 1: entidades com atributos ----
    d = Diagrama(1100, 265)
    for ent, x, attrs in [("Leitor", 180, ["carteirinha", "nome", "telefone"]),
                          ("Livro", 550, ["código", "título", "ano"]),
                          ("Editora", 920, ["CNPJ", "nome ", "cidade"])]:
        d.entidade(ent, x, 210, w=160)
        rot = {"nome ": "nome"}
        for k, (a, dx) in enumerate(zip(attrs, (-110, 0, 110))):
            d.atributo(ent, a, x + dx, 70 if k != 1 else 50, chave=(k == 0), lado="cima")
    d.salvar("p2-entidades-atributos")

    # ---- Parte 2, cap. 2: relacionamento sem cardinalidade ----
    d = Diagrama(1000, 220)
    d.entidade("Editora", 140, 110)
    d.relacionamento("publica", 500, 110)
    d.entidade("Livro", 860, 110)
    d.liga("Editora", "publica")
    d.liga("publica", "Livro")
    d.nota(500, 205, "Lê-se: uma Editora publica um Livro (e o Livro é publicado pela Editora)")
    d.salvar("p2-relacionamento")

    # ---- Parte 2, cap. 3: três tipos de cardinalidade ----
    for nome, a, r, b, ca, cb, rot in [
        ("p2-card-1-1", "Sala", "é coordenada\npor", "Voluntário", "(0,1)", "(1,1)", "1 : 1"),
        ("p2-card-1-n", "Editora", "publica", "Livro", "(1,1)", "(0,n)", "1 : N"),
        ("p2-card-n-n", "Livro", "é escrito\npor", "Autor", "(0,n)", "(1,n)", "N : N"),
    ]:
        d = Diagrama(1000, 220)
        d.entidade(a, 140, 100)
        d.relacionamento(r, 500, 100, w=210)
        d.entidade(b, 860, 100)
        d.liga(a, r, ca, "a")
        d.liga(r, b, cb, "b")
        d.nota(500, 200, f"Tipo {rot}", tam=22, cor="#7b5cd6")
        d.salvar(nome)

    # ---- Parte 2, cap. 4: tipos de atributo ----
    d = Diagrama(1000, 500)
    d.entidade("Leitor", 500, 235, w=190)
    d.atributo("Leitor", "carteirinha", 290, 90, chave=True, lado="esquerda")
    d.atributo("Leitor", "nome", 500, 70, lado="cima")
    d.atributo("Leitor", "data de nascimento", 720, 90, lado="direita")
    d.atributo("Leitor", "telefone", 760, 235, lado="direita", card="(1,n)")
    d.atributo("Leitor", "apelido", 720, 380, lado="direita", card="(0,1)")
    d.atributo("Leitor", "endereço (composto)", 330, 370, lado="direita")
    for sub, x, y in [("rua", 150, 320), ("número", 140, 420), ("bairro", 290, 470)]:
        d.atributo("endereço (composto)", sub, x, y, lado="esquerda")
    d.salvar("p2-tipos-atributo")

    # ---- Parte 2, cap. 5: atributo no relacionamento e entidade associativa ----
    d = Diagrama(1000, 300)
    d.entidade("Leitor", 140, 130)
    d.relacionamento("pega\nemprestado", 500, 130, w=170)
    d.entidade("Livro", 860, 130)
    d.liga("Leitor", "pega\nemprestado", "(0,n)", "a")
    d.liga("pega\nemprestado", "Livro", "(0,n)", "b")
    d.pos["rel"] = d.pos["pega\nemprestado"]
    d.atributo("rel", "data do empréstimo", 500, 250, lado="direita")
    d.salvar("p2-atributo-relacionamento")

    d = Diagrama(1000, 470)
    d.entidade("Leitor", 140, 130)
    d.associativa("Emp", 500, 130, "Empréstimo")
    d.entidade("Livro", 860, 130)
    d.entidade("Voluntário", 500, 400)
    d.relacionamento("registra", 500, 290, w=140)
    d.liga("Leitor", "Emp", "(0,n)", "a")
    d.liga("Emp", "Livro", "(0,n)", "b")
    d.liga("Emp", "registra", "(0,n)", "a")
    d.liga("registra", "Voluntário", "(1,1)", "b")
    d.atributo("Emp", "data", 690, 40, lado="direita")
    d.salvar("p2-entidade-associativa")

    # ---- Parte 2, cap. 6: autorrelacionamento e especialização ----
    d = Diagrama(1000, 340)
    d.entidade("Leitor", 300, 170)
    d.relacionamento("indica", 720, 170, w=140)
    d.liga("Leitor", "indica", "(0,1)", "a", papel="quem indicou", via=[(300, 30), (720, 30)])
    d.liga("Leitor", "indica", "(0,n)", "a", papel="indicado", via=[(300, 310), (720, 310)])
    d.salvar("p2-autorrelacionamento")

    d = Diagrama(1000, 420)
    d.entidade("Item", 500, 70, rotulo="Item do acervo", w=220)
    d.entidade("Livro", 260, 340)
    d.entidade("Revista", 740, 340)
    d.atributo("Item", "código", 760, 40, chave=True, lado="direita")
    d.atributo("Item", "título", 240, 40, lado="esquerda")
    d.atributo("Livro", "autor", 80, 270, lado="cima")
    d.atributo("Revista", "edição", 920, 270, lado="cima")
    d.especializa("Item", ["Livro", "Revista"], 500, 190, rotulo="é um tipo de")
    d.salvar("p2-especializacao")

    # ---- Parte 2, cap. 7: o croqui completo da Vira-Página ----
    d = Diagrama(1100, 640)
    d.entidade("Editora", 160, 90)
    d.relacionamento("publica", 160, 280, w=140)
    d.entidade("Livro", 160, 470)
    d.relacionamento("escrito", 520, 470, "é escrito\npor", w=190)
    d.entidade("Autor", 900, 470)
    d.associativa("Emp", 520, 280, "Empréstimo")
    d.entidade("Leitor", 900, 280)
    d.relacionamento("registra", 520, 100, w=140)
    d.entidade("Voluntário", 900, 100)
    d.liga("Editora", "publica", "(1,1)", "a")
    d.liga("publica", "Livro", "(0,n)", "b")
    d.liga("Livro", "escrito", "(0,n)", "a")
    d.liga("escrito", "Autor", "(1,n)", "b")
    d.liga("Livro", "Emp", "(0,n)", "a")
    d.liga("Emp", "Leitor", "(0,n)", "b")
    d.liga("Emp", "registra", "(0,n)", "a")
    d.liga("registra", "Voluntário", "(1,1)", "b")
    d.nota(550, 615, "O croqui da Biblioteca Vira-Página (sem os atributos, para não poluir o desenho)")
    d.salvar("p2-viragina-completo")


if __name__ == "__main__":
    todos()
