"""Gera a apostila inteira num único arquivo Word.

Uso:  python3 fonte/apostila.py SAIDA.docx
Junta todos os capítulos de fonte/*.md, na ordem, com capa, apresentação,
sumário e uma página de abertura para cada parte.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

from PIL import Image

FONTE = pathlib.Path(__file__).resolve().parent
RAIZ = FONTE.parent
sys.path.insert(0, str(FONTE))
from build import FILTRO, REFERENCIA, ler  # noqa: E402

QUEBRA = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'

PARTES_FUTURAS = ""


def grande(frase, tamanho, cor):
    """Parágrafo centralizado em letra grande (capa e aberturas de parte)."""
    return ('\n\n```{=openxml}\n<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="240"/></w:pPr>'
            f'<w:r><w:rPr><w:b/><w:color w:val="{cor}"/><w:sz w:val="{tamanho}"/></w:rPr><w:t>{frase}</w:t></w:r></w:p>\n```\n\n')


def png(origem, tmp):
    """O Word não lê .webp: converte para .png numa pasta temporária."""
    destino = pathlib.Path(tmp) / (pathlib.Path(origem).stem + ".png")
    if not destino.exists():
        Image.open(RAIZ / origem).save(destino)
    return destino


def html_para_md(corpo, tmp):
    """Troca as figuras escritas em HTML (só no capítulo 1) por imagens que o Word entende."""
    def figura(m):
        bloco = m.group(0)
        if "<video" in bloco:
            capa = re.search(r'poster="([^"]+)"', bloco).group(1)
            return f"![O Dado, abrindo a apresentação]({capa}){{width=60%}}"
        src = re.search(r'src="([^"]+)"', bloco).group(1)
        alt = re.search(r'alt="([^"]*)"', bloco).group(1)
        leg = re.search(r"<figcaption>(.*?)</figcaption>", bloco, re.S)
        if src.endswith(".webp"):
            src = str(png(src, tmp))
        texto = leg.group(1).strip() if leg else alt
        return f"![{texto}]({src}){{width=20%}}"
    return re.sub(r"<figure.*?</figure>", figura, corpo, flags=re.S)


def main(saida):
    capitulos = []
    for md in FONTE.glob("*.md"):
        meta, corpo = ler(md)
        m = re.search(r"\d+", meta["numero"])
        n = int(m.group()) if m else 999
        capitulos.append((n, meta, corpo))
    capitulos.sort(key=lambda c: c[0])

    with tempfile.TemporaryDirectory() as tmp:
        dado, losangelo, integra = (png(f"imagens/{p}.webp", tmp) for p in ("dado", "losangelo", "dona-integra"))
        partes = []
        for _, meta, _ in capitulos:
            if meta["parte"] not in partes:
                partes.append(meta["parte"])

        sumario = []
        for parte in partes:
            sumario.append(f"\n**{parte}**\n")
            for n, meta, _ in capitulos:
                if meta["parte"] == parte:
                    sumario.append(f"- {meta['numero']}: {meta['titulo']}")
        texto = [grande("Do Dado ao Banco", 72, "C2185B") + grande("Banco de dados para quem não sabe absolutamente nada. Ainda.", 32, "5B4A8A") + f"""

![]({dado}){{width=28%}} ![]({losangelo}){{width=28%}} ![]({integra}){{width=28%}}

**Criada por Vera Lúcia Rosendo em parceria com Claude, inteligência artificial da Anthropic.**

Versão on-line, sempre atualizada: [do-dado-ao-banco.vercel.app](https://do-dado-ao-banco.vercel.app)

Licença Creative Commons Atribuição-CompartilhaIgual 4.0 (CC BY-SA 4.0).
""", QUEBRA, """# Sobre a apostila

## Como ela nasceu

Esta apostila nasceu do aprendizado de Vera Lúcia Rosendo, que começou a estudar banco de dados sem saber absolutamente nada do assunto. O que funcionou para ela foi o caminho que está aqui: explicações em linguagem simples, analogias do dia a dia, exercícios que vão do mais fácil ao mais difícil e muita paciência com as pegadinhas. Ela achou o tema chato e fascinante ao mesmo tempo, como um quebra-cabeça, e quis deixar o caminho mais leve para quem vem depois.

## Quem fez

Criada por Vera Lúcia Rosendo em parceria com Claude, inteligência artificial da Anthropic. Os textos foram escritos e revisados a quatro mãos. Os personagens foram criados pela dupla e ilustrados e animados com ferramentas de inteligência artificial.

## O foco

Esta apostila ensina o banco de dados **relacional**, feito de tabelas ligadas por chaves: do croqui (Parte 2) à planta (Parte 3) e ao SQL (Parte 4). O mundo além das tabelas (big data, data lake e NoSQL) aparece em panorama no capítulo 7 e no epílogo.

## Como usar

A apostila é livre. Você pode ler, copiar, imprimir, distribuir para uma turma, traduzir ou adaptar, inclusive em aulas, desde que cite a autoria e compartilhe o que criar a partir dela sob a mesma licença: Creative Commons Atribuição-CompartilhaIgual 4.0 (CC BY-SA 4.0). Conhecimento é para ser propagado.

## Os guias

O **Dado** é o aprendiz afobado, que representa todos nós no começo. O **Losângelo** é o sonhador que desenha antes de construir. A **Dona Íntegra** é a bibliotecária rigorosa que cuida para que nada saia errado. Eles acompanham você pela Biblioteca Comunitária Vira-Página, do primeiro dado até o banco de dados funcionando.

Nos exercícios, tente sempre **antes** de olhar o gabarito: ele está no fim de cada capítulo.

## Do problema ao banco funcionando

O caminho inteiro, em sete etapas. As seis primeiras estão nesta apostila; a sétima, as telas, é o passo seguinte.

| **Etapa** | **Pergunta que responde** | **Ferramenta** |
| --- | --- | --- |
| 1. A dor | Que problema existe? | Conversa, pesquisa, prints |
| 2. Modelo conceitual (MER) | Quais coisas existem e como se ligam? | brModelo |
| 3. Modelo lógico | Quais tabelas, colunas e chaves? | Papel ou texto (ENTIDADE: coluna, coluna) |
| 4. Modelo físico | Como criar as tabelas de verdade? | SQL num SGBD: CREATE TABLE e CREATE UNIQUE INDEX |
| 5. Dados | O que vai dentro? | SQL: INSERT |
| 6. Perguntas ao banco | Que respostas se quer? | SQL: SELECT |
| 7. Telas | Como a pessoa usa? | Protótipo de interface |
""", QUEBRA, "# Sumário\n" + "\n".join(sumario) + "\n" + PARTES_FUTURAS]

        parte_atual = None
        for n, meta, corpo in capitulos:
            if meta["parte"] != parte_atual:
                parte_atual = meta["parte"]
                texto += [QUEBRA, "\n\n&nbsp;\n\n" * 6, grande(parte_atual, 48, "C2185B")]
            texto += [QUEBRA, f"# {meta['numero']}: {meta['titulo']}\n\n", html_para_md(corpo, tmp)]

        md = "\n".join(texto)
        cmd = ["pandoc", "-f", "markdown", "-t", "docx", "--wrap=none", "--lua-filter", str(FILTRO),
               "--reference-doc", str(REFERENCIA), "--resource-path", str(RAIZ),
               "--metadata", "lang=pt-BR", "-o", saida]
        r = subprocess.run(cmd, input=md, capture_output=True, text=True, cwd=RAIZ)
        if r.returncode:
            sys.exit(r.stderr)
        print(r.stderr.strip() or "ok", "->", saida)


if __name__ == "__main__":
    main(sys.argv[1])
