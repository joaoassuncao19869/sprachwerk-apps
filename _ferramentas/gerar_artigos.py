# -*- coding: utf-8 -*-
"""Gera a área de artigos: artigos/index.html e uma página por artigo.

Uso (na raiz do repositório):  python3 _ferramentas/gerar_artigos.py
Prévia fora do site:           python3 _ferramentas/gerar_artigos.py --previa PASTA
Os textos ficam em _ferramentas/artigos_conteudo.py.

Se o site mudar de endereço, troque BASE e gere de novo. Os links entre as
páginas são relativos e não precisam mudar.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artigos_conteudo import ACESSO, ARTIGOS, REFS  # noqa: E402

BASE = "https://joaoassuncao19869.github.io/sprachwerk-apps/"
APP = "https://apps.apple.com/app/id6842768637"
DATA = "2026-12-26"
DATA_TXT = "26 de dezembro de 2026"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

E = html.escape

CSS = """
:root{--azul:#1F4E79;--ouro:#F2B705;--texto:#1b1f24;--suave:#56606c;--fundo:#fff;--fundo2:#f3f6fa;--borda:#d5dde6;--barra:#a9bfd4}
@media (prefers-color-scheme: dark){:root{--azul:#9cc3ec;--texto:#e6e9ed;--suave:#a9b2bd;--fundo:#121417;--fundo2:#1d2126;--borda:#333b45;--barra:#4a6078}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--fundo);color:var(--texto);font:18px/1.65 Georgia,"Times New Roman",serif}
header,nav,.sans,table,figure,footer,.btn,.meta{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.pag{max-width:720px;margin:0 auto;padding:20px 18px 48px}
header{display:flex;align-items:center;gap:12px}
header img{width:44px;height:44px;border-radius:10px}
header a{color:var(--azul);text-decoration:none;font-weight:700}
nav{margin:10px 0 28px;padding-bottom:14px;border-bottom:1px solid var(--borda);display:flex;gap:6px 18px;flex-wrap:wrap;font-size:15px}
a{color:var(--azul)}
h1{font-size:clamp(27px,6.6vw,38px);line-height:1.2;margin:0 0 14px;text-wrap:balance}
h2{font-size:25px;line-height:1.25;margin:44px 0 10px}
h3{font-size:20px;line-height:1.3;margin:28px 0 8px}
p{margin:0 0 16px}
li{margin-bottom:8px}
.tipo{color:var(--azul);font-weight:700;font-size:15px;margin:0 0 8px}
.meta{color:var(--suave);font-size:15px;line-height:1.5}
.resumo{background:var(--fundo2);border-radius:12px;padding:20px 20px 8px;margin:24px 0;font-size:17px}
.resumo h2{font-size:20px;margin:0 0 8px}
sup{line-height:0;font-size:.72em}
sup a{text-decoration:none;padding:0 1px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
table{border-collapse:collapse;width:100%;font-size:15.5px;line-height:1.45;margin:26px 0;border-top:2px solid var(--texto);border-bottom:2px solid var(--texto)}
caption,figcaption{text-align:left;font-weight:700;font-size:15.5px;padding-bottom:10px}
th,td{padding:10px 12px 10px 0;text-align:left;vertical-align:top;border-top:1px solid var(--borda)}
thead th{border-top:0;border-bottom:1px solid var(--texto)}
.nums{font-variant-numeric:tabular-nums}
.nota{font-size:14.5px;color:var(--suave);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.nums+.nota{margin-top:-14px}
figure{margin:28px 0}
.faixas,.barras{display:grid;gap:12px;font-size:15px}
.faixas>div{display:grid;grid-template-columns:32px 1fr 92px;gap:10px;align-items:center}
.barras>div{display:grid;grid-template-columns:1fr 60px;gap:4px 10px;align-items:center}
.barras b{grid-column:1/-1;font-weight:600}
.faixas span,.barras span{position:relative;height:18px;background:var(--fundo2);border-radius:4px;display:block}
.faixas i,.barras i{position:absolute;top:0;bottom:0;background:var(--barra);border-radius:4px}
.faixas i.dest,.barras i.dest{background:var(--azul)}
.faixas em,.barras em{font-style:normal;font-variant-numeric:tabular-nums;white-space:nowrap}
figure .nota{margin:12px 0 0}
.app{border:1px solid var(--borda);border-radius:14px;padding:22px 20px;margin:44px 0;font-size:17px}
.app h2{font-size:21px;margin:0 0 8px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:12px 22px;border-radius:12px;background:var(--ouro);color:#231b00;font-weight:700;font-size:17px;text-decoration:none}
.btn:focus-visible{outline:3px solid var(--azul);outline-offset:3px}
.app .meta{margin:12px 0 0}
.refs{font-size:15.5px;line-height:1.5;padding-left:28px}
.refs li{overflow-wrap:anywhere}
.refs li:target{background:var(--fundo2);outline:6px solid var(--fundo2)}
.lista{list-style:none;padding:0;margin:28px 0}
.lista li{padding:22px 0;margin:0;border-top:1px solid var(--borda)}
.lista h2{font-size:22px;margin:0 0 6px}
footer{margin-top:44px;padding-top:18px;border-top:1px solid var(--borda);font-size:14px;line-height:1.55;color:var(--suave)}
@media(max-width:560px){
 .stack thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
 .stack tbody,.stack tr,.stack td,.stack caption{display:block}
 .stack tr{border-top:1px solid var(--borda);padding:10px 0}
 .stack td{border:0;padding:2px 0}
 .stack td:first-child{font-weight:700}
}
"""


def citar(texto, ordem):
    """Troca [[chave]] pelo número da referência, na ordem de aparição."""
    def um(m):
        nums = []
        for k in m.group(1).split(","):
            if k not in REFS:
                raise SystemExit("Referência desconhecida: " + k)
            if k not in ordem:
                ordem.append(k)
            nums.append(ordem.index(k) + 1)
        nums.sort()
        return "<sup>[" + ", ".join(
            f'<a href="#ref{n}" aria-label="Referência {n}">{n}</a>' for n in nums) + "]</sup>"
    return re.sub(r"\s*\[\[([a-z0-9_,]+)\]\]", um, texto)


def ld(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")
            + "\n</script>")


def pagina(title, desc, url, tipo_og, dados, corpo, raiz):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tipo_og}">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{BASE}img/og.png">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{raiz}icone.png">
<style>{CSS}</style>
{ld(dados)}
</head>
<body>
<div class="pag">
<header><img src="{raiz}icone.png" alt=""><a href="{raiz}index.html">Sprachwerk Apps</a></header>
<nav aria-label="Principal"><a href="{raiz}alemao.html">Alemão Offline</a><a href="{raiz}ingles.html">Inglês Offline</a><a href="index.html">Artigos</a><a href="{raiz}guias/index.html">Guias</a></nav>
<main>
{corpo}
</main>
<footer>
<p>Goethe-Institut, telc, TestDaF, ÖSD e ECL são marcas de seus respectivos donos. A Sprachwerk Apps é independente, não tem ligação com essas instituições nem com os autores citados e não emite certificados oficiais. App Store é marca da Apple Inc.</p>
<p>© 2026 Sprachwerk Apps · <a href="{raiz}suporte.html">Suporte</a> · <a href="{raiz}privacidade.html">Privacidade</a></p>
</footer>
</div>
</body>
</html>
"""


ORG = {"@type": "Organization", "name": "Sprachwerk Apps", "url": BASE}


def artigo(a, raiz):
    url = f"{BASE}artigos/{a['slug']}.html"
    ordem = []
    texto = citar(a["corpo"], ordem)
    refs = "\n".join(
        f'<li id="ref{i}">{REFS[k][0]} Disponível em: <a href="{E(REFS[k][1])}">{E(REFS[k][1])}</a>. {ACESSO}</li>'
        for i, k in enumerate(ordem, 1))
    outros = "\n".join(
        f'<li><a href="{o["slug"]}.html">{E(o["titulo"])}</a></li>' for o in ARTIGOS if o is not a)
    dados = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": a["titulo"], "description": a["desc"], "inLanguage": "pt-BR",
        "datePublished": DATA, "dateModified": DATA, "mainEntityOfPage": url,
        "image": BASE + "img/og.png", "author": ORG, "publisher": ORG,
        "keywords": a["palavras"], "citation": [REFS[k][1] for k in ordem],
    }
    corpo = f"""<article>
<p class="tipo sans">Revisão de fontes</p>
<h1>{E(a['titulo'])}</h1>
<p class="meta">Sprachwerk Apps, criadora do Alemão Offline · {DATA_TXT}<br>Texto de divulgação no formato de artigo científico. Não foi publicado em revista nem passou por revisão por pares.</p>
<section class="resumo" aria-labelledby="resumo"><h2 id="resumo">Resumo</h2>{a['resumo']}
<p><strong>Palavras-chave:</strong> {E('; '.join(a['palavras']))}.</p></section>
{texto}
<aside class="app"><h2>Comece a estudar com o Alemão Offline</h2>
{a['app']}
<a class="btn" href="{APP}?ct={a['ct']}">Baixar grátis na App Store</a>
<p class="meta">Para iPhone e iPad. Grátis para começar, com assinatura opcional para o curso completo.</p></aside>
<h2>Declaração de interesse</h2>
<p>Este artigo foi produzido pela Sprachwerk Apps, que vende o aplicativo Alemão Offline. A pesquisa e a redação tiveram apoio de inteligência artificial. As fontes estão listadas abaixo para que você possa conferir cada informação.</p>
<h2>Referências</h2>
<ol class="refs">
{refs}
</ol>
<h2>Leia também</h2>
<ul>
{outros}
</ul>
</article>"""
    return pagina(a["title"], a["desc"], url, "article", dados, corpo, raiz)


def indice(raiz):
    url = BASE + "artigos/"
    itens = "\n".join(
        f'<li><h2><a href="{a["slug"]}.html">{E(a["titulo"])}</a></h2><p class="meta">{E(a["chamada"])}</p></li>'
        for a in ARTIGOS)
    dados = {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": "Artigos sobre aprender alemão", "inLanguage": "pt-BR", "url": url,
        "publisher": ORG,
        "hasPart": [{"@type": "Article", "headline": a["titulo"],
                     "url": f"{BASE}artigos/{a['slug']}.html"} for a in ARTIGOS],
    }
    corpo = f"""<h1>Artigos sobre aprender alemão</h1>
<p>Revisões de fontes em português, com método, limitações e referências para você conferir.</p>
<ul class="lista">
{itens}
</ul>
<p class="meta">Procura respostas mais curtas? Veja os <a href="{raiz}guias/index.html">guias</a>.</p>"""
    return pagina("Artigos sobre aprender alemão | Alemão Offline",
                  "Artigos em português sobre alemão para enfermagem, tempo de estudo até o B1 e o B2 e como memorizar vocabulário, com referências.",
                  url, "website", dados, corpo, raiz)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--previa":
        destino, raiz = sys.argv[2], BASE
    else:
        destino, raiz = os.path.join(RAIZ, "artigos"), "../"
    os.makedirs(destino, exist_ok=True)
    paginas = {"index.html": indice(raiz)}
    for a in ARTIGOS:
        paginas[a["slug"] + ".html"] = artigo(a, raiz)
    for nome, conteudo in paginas.items():
        with open(os.path.join(destino, nome), "w", encoding="utf-8") as f:
            f.write(conteudo)
        print(nome)


if __name__ == "__main__":
    main()
