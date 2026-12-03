"""Gera as páginas do site (e, se pedido, os arquivos Word) a partir dos textos em Markdown.

Uso (na pasta do site):
    python3 fonte/build.py              -> gera as páginas .html
    python3 fonte/build.py --word PASTA -> gera também um .docx por capítulo em PASTA
Precisa do pandoc instalado. Cada arquivo .md em fonte/ é um capítulo.
"""
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = RAIZ / "fonte"
FILTRO = FONTE / "caixas.lua"
REFERENCIA = FONTE / "referencia.docx"
SITE = "https://do-dado-ao-banco.vercel.app"

TOPO = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Do Dado ao Banco</title>
<meta name="description" content="{parte}, {numero}: {titulo}. Banco de dados para quem não sabe absolutamente nada.">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Do Dado ao Banco">
<meta property="og:title" content="{titulo} · Do Dado ao Banco">
<meta property="og:description" content="{parte}, {numero}. Banco de dados para quem não sabe absolutamente nada.">
<meta property="og:url" content="{site}/{arquivo}">
<meta property="og:image" content="{site}/imagens/compartilhar.jpg">
<meta property="og:image:secure_url" content="{site}/imagens/compartilhar.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="Do Dado ao Banco, apostila livre de banco de dados, com o mascote Dado">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="imagens/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:ital,wght@0,400;0,700;1,400&family=Poppins:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css">
</head>
<body>
<header class="topo"><nav>
<a class="marca" href="index.html"><img src="imagens/favicon.png" alt="">Do Dado ao Banco</a>
<span class="menu"><a href="index.html#caminho">Capítulos</a><a href="sobre.html">Sobre</a></span>
</nav></header>
<main>
<span class="selo">{parte} · {numero}</span>
<h1>{titulo}</h1>
"""

RODAPE = """
<nav class="navegacao">{anterior}{proximo}</nav>
</main>
<footer class="rodape">
<p>Do Dado ao Banco, criado por Vera Lúcia Rosendo em parceria com Claude (Anthropic).</p>
<p>Livre para copiar, adaptar e compartilhar, citando a autoria, sob a licença <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br">CC BY-SA 4.0</a>.</p>
</footer>
</body>
</html>
"""


def ler(md_path):
    texto = md_path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    meta = {}
    for linha in m.group(1).splitlines():
        chave, _, valor = linha.partition(":")
        meta[chave.strip()] = valor.strip()
    return meta, texto[m.end():]


def link(valor, seta, lado):
    if not valor:
        return f'<a href="index.html#caminho">{"← Todos os capítulos" if lado == "esq" else "Todos os capítulos →"}</a>'
    arquivo, _, titulo = valor.partition("|")
    if not arquivo:
        return f'<span class="embreve">Próximo: {titulo}</span>'
    return f'<a href="{arquivo}">{seta if lado == "esq" else ""}{titulo}{seta if lado == "dir" else ""}</a>'


def pandoc(corpo, formato, saida=None):
    cmd = ["pandoc", "-f", "markdown", "-t", formato, "--wrap=none", "--lua-filter", str(FILTRO)]
    if formato == "docx":
        cmd += ["--reference-doc", str(REFERENCIA), "--resource-path", str(RAIZ), "-o", str(saida)]
    return subprocess.run(cmd, input=corpo, capture_output=True, text=True, check=True, cwd=RAIZ).stdout


def main():
    pasta_word = None
    if "--word" in sys.argv:
        pasta_word = pathlib.Path(sys.argv[sys.argv.index("--word") + 1])
        pasta_word.mkdir(parents=True, exist_ok=True)
    for md in sorted(FONTE.glob("*.md")):
        meta, corpo = ler(md)
        html = pandoc(corpo, "html5")
        pagina = TOPO.format(site=SITE, **meta) + html + RODAPE.format(
            anterior=link(meta.get("anterior"), "← ", "esq"),
            proximo=link(meta.get("proximo"), " →", "dir"),
        )
        (RAIZ / meta["arquivo"]).write_text(pagina, encoding="utf-8")
        print("gerado:", meta["arquivo"])
        if pasta_word:
            cabeca = f"# {meta['numero']}: {meta['titulo']}\n\n*Do Dado ao Banco · {meta['parte']}*\n\n"
            nome = pasta_word / (md.stem + ".docx")
            pandoc(cabeca + corpo, "docx", nome)
            print("gerado:", nome)


if __name__ == "__main__":
    main()
