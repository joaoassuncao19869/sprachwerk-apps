# -*- coding: utf-8 -*-
"""Gera as páginas por ângulo de venda do Alemão Offline.

Uso (na raiz do repositório):  python3 _ferramentas/gerar_angulos.py
Saída:  alemao/<angulo>.html (PT), alemao/index.html,
        en/german/<angle>.html (EN), en/german/index.html
Os textos ficam em _ferramentas/angulos_conteudo.py.

Link para anúncio:  .../alemao/salario.html?ct=meta_<nome>
O ct= vai para o link da App Store (App Analytics > Campanhas).
Sem ct=, o botão usa lp_<angulo> (PT) ou lp_en_<angle> (EN).
?r=ext (ou navegador fora de pt-BR) esconde os preços em reais.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from angulos_conteudo import PT, EN  # noqa: E402

BASE = "https://joaoassuncao19869.github.io/sprachwerk-apps/"
APP = "https://apps.apple.com/app/id6842768637"
HOJE = "2026-12-19"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

E = html.escape

CSS = """
:root{--azul:#1F4E79;--azul-esc:#163a5b;--ouro:#F2B705;--ouro-suave:#FFF4CC;--texto:#1b1f24;--suave:#5a6470;--fundo:#fff;--fundo2:#f3f6fa;--borda:#dfe5ec;--card:#fff;--link:#1F4E79;--raio:16px}
@media (prefers-color-scheme: dark){:root{--texto:#e9edf2;--suave:#a7b1bd;--fundo:#0f1318;--fundo2:#161c23;--borda:#2a333d;--card:#1a2129;--link:#9cc3ec;--ouro-suave:#3a3112}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--texto);background:var(--fundo);line-height:1.55;font-size:17px}
img{max-width:100%;height:auto;display:block}
a{color:var(--link)}
.wrap{max-width:1000px;margin:0 auto;padding:0 20px}
section{padding:48px 0}
section.alt{background:var(--fundo2)}
h1,h2,h3{line-height:1.2;margin:0 0 12px}
h1{font-size:clamp(29px,7.4vw,48px);letter-spacing:-.02em}
h2{font-size:clamp(24px,5.4vw,34px)}
h3{font-size:19px}
p{margin:0 0 14px}
.lead{font-size:clamp(17px,4.4vw,20px)}
.kicker{display:inline-block;font-weight:800;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--ouro);margin-bottom:10px}
.topo{display:flex;align-items:center;gap:10px;padding:14px 0}
.topo img{width:40px;height:40px;border-radius:10px}
.topo a.marca{color:#fff;text-decoration:none;font-weight:800}
.topo .lang{margin-left:auto;color:#fff;font-size:15px;font-weight:700}
.heroi{background:linear-gradient(180deg,var(--azul),var(--azul-esc));color:#fff;padding:8px 0 0;overflow:hidden}
.heroi h1{color:#fff}.heroi .lead{color:#d8e4f0}
.cena-heroi{display:block;margin:4px 0 6px}.cena-heroi img{width:100%;height:auto;display:block;border-radius:16px;box-shadow:0 12px 30px rgba(0,0,0,.28)}
.cena-legenda{font-size:13px;color:#b9cbe0;margin:0 0 12px}
.heroi-grid{display:grid;gap:28px;align-items:end;padding-top:12px}
.checks{list-style:none;padding:0;margin:18px 0 22px;display:grid;gap:8px}
.checks li{padding-left:30px;position:relative}
.checks li::before{content:"";position:absolute;left:0;top:3px;width:20px;height:20px;border-radius:50%;background:var(--ouro) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 10.5l3 3 7-7' fill='none' stroke='%232a2100' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/16px no-repeat}
.fone{justify-self:center;width:min(74vw,300px);margin-bottom:-50px;border-radius:28px;border:8px solid #0d1117;background:#0d1117;box-shadow:0 20px 50px rgba(0,0,0,.35);overflow:hidden}
.fone img{border-radius:20px}
.btn{display:flex;align-items:center;justify-content:center;width:100%;min-height:56px;padding:14px 22px;border-radius:14px;font-size:19px;font-weight:800;text-decoration:none;background:var(--ouro);color:#231b00;box-shadow:0 6px 18px rgba(242,183,5,.35)}
.btn:focus-visible{outline:3px solid #fff;outline-offset:3px}
.cta-box{max-width:440px}
.sob-btn{font-size:14px;color:#cfdceb;margin:10px 0 0;text-align:center}
.sob-btn.esc{color:var(--suave)}
.espaco{padding-top:86px}
.cards{display:grid;gap:14px;margin-top:22px}
.card{background:var(--card);border:1px solid var(--borda);border-left:6px solid var(--azul);border-radius:var(--raio);padding:18px 20px}
.card h3{margin-bottom:6px}.card p{margin:0}
.selos{list-style:none;padding:0;margin:18px 0 0;display:flex;flex-wrap:wrap;gap:8px}
.selos li{background:var(--card);border:1px solid var(--borda);border-radius:999px;padding:6px 14px;font-size:15px;font-weight:600}
.fonte{font-size:14px;color:var(--suave);margin-top:16px}
.aviso{background:var(--ouro-suave);border-radius:14px;padding:14px 16px;margin-top:20px;font-size:15.5px}
.planos{display:grid;gap:14px;margin-top:20px;max-width:820px}
.plano{background:var(--card);border:2px solid var(--borda);border-radius:var(--raio);padding:18px 20px}
.plano.destaque{border-color:var(--ouro)}
.plano b.preco{display:block;font-size:28px;color:var(--azul)}
@media (prefers-color-scheme: dark){.plano b.preco{color:#fff}.card{border-left-color:var(--ouro)}}
.faq{display:grid;gap:10px;margin-top:18px}
.faq details{background:var(--card);border:1px solid var(--borda);border-radius:14px;padding:0 18px}
.faq summary{cursor:pointer;font-weight:700;padding:15px 0}
.mais{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;padding:0;list-style:none}
.mais a{display:inline-block;border:1px solid var(--borda);border-radius:999px;padding:8px 14px;text-decoration:none;font-weight:600;font-size:15px;background:var(--card)}
.final{background:linear-gradient(180deg,var(--azul),var(--azul-esc));color:#fff;text-align:center}
.final h2{color:#fff}.final .cta-box{margin:20px auto 0}
footer{padding:30px 0 110px;font-size:14px;color:var(--suave)}
.fixa{position:fixed;left:0;right:0;bottom:0;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.96);border-top:1px solid var(--borda);z-index:20}
@media (prefers-color-scheme: dark){.fixa{background:rgba(15,19,24,.96)}}
.fixa .btn{min-height:50px;font-size:17px}
.so-ext,.so-android,.faixa-android{display:none}
html.ext .so-br{display:none} html.ext .so-ext{display:block}
html.android .faixa-android,html.android .so-android{display:block}
html.android [data-cta],html.android .fixa{display:none!important}
.faixa-android{background:var(--ouro);color:#231b00;padding:12px 20px;font-weight:700;text-align:center;font-size:16px}
@media (min-width:820px){
 body{font-size:18px}
 section{padding:72px 0}
 .heroi-grid{grid-template-columns:1.2fr .8fr;gap:48px}
 .heroi-grid>div:first-child{padding-bottom:48px}
 .fone{margin-bottom:-80px;width:300px}
 .espaco{padding-top:120px}
 .cards{grid-template-columns:repeat(3,1fr)}
 .cards.c4{grid-template-columns:repeat(2,1fr)}
 .cards.c5{grid-template-columns:repeat(5,1fr)}
 .planos{grid-template-columns:1fr 1fr}
 html:not(.ext) .planos.so-br{grid-template-columns:repeat(3,1fr);max-width:none}
 .fixa{display:none}
 footer{padding-bottom:40px}
}
"""

JS = r"""
(function(){
  var q = new URLSearchParams(location.search), html = document.documentElement;
  var lang = (navigator.language || "").toLowerCase();
  if (q.get("r") === "ext" || (PAGINA_PT && lang.indexOf("pt-br") !== 0)) html.classList.add("ext");
  if (/Android/i.test(navigator.userAgent || "")) html.classList.add("android");
  function limpa(v){ return (v || "").replace(/[^A-Za-z0-9_.\-]/g, "").slice(0, 40); }
  var link = LINK_APP_STORE;
  try {
    var u = new URL(LINK_APP_STORE), pt = limpa(q.get("pt"));
    u.searchParams.set("ct", limpa(q.get("ct")) || CT_PADRAO);
    if (pt) { u.searchParams.set("pt", pt); u.searchParams.set("mt", "8"); }
    link = u.toString();
  } catch (e) {}
  document.querySelectorAll("[data-cta]").forEach(function(a){ a.href = link; });
})();
"""

T = {
 "pt": dict(
  lang="pt-BR", og="pt_BR", nome="Alemão Offline", outro="English", btn="Começar grátis na App Store",
  sob="Grátis para baixar: Módulo 0 do método, primeiro módulo de cada nível e o Simulado B2 nº 1. Para iPhone e iPad.",
  android="Por enquanto o app é só para iPhone e iPad. Abra esta página num iPhone ou iPad para baixar.",
  como_t="Como o Alemão Offline ajuda", precos_k="Grátis x Premium", precos_t="Comece grátis. Assine quando quiser ir além.",
  gratis=("Grátis para sempre", "Módulo 0 do Protocolo Aprovado, primeiro módulo de cada nível (A1, A2, B1, B2 e C1) e o Simulado B2 nº 1 completo."),
  anual=("Premium anual", "R$ 199,90 por ano", "Cerca de R$ 16,66 por mês (economize 44%). 7 dias grátis na primeira assinatura."),
  mensal=("Premium mensal", "R$ 29,90 por mês", "Sem teste grátis. Cancele quando quiser."),
  ext="Plano anual com 7 dias grátis na primeira assinatura, ou plano mensal, no preço da sua loja.",
  cobra="A cobrança é feita pela Apple. No teste do plano anual, o app avisa 2 dias antes da cobrança; se não cancelar até o fim dos 7 dias, a Apple cobra o plano. Preços no Brasil; em outros países, a App Store mostra o preço na sua moeda.",
  faq_t="Perguntas frequentes", mais_t="Veja também", final_t="Você passaria na prova hoje?",
  final_p="Faça o Simulado B2 nº 1 grátis, com cronômetro, e descubra. Do A1 ao C1, explicado em português, sem internet.",
  selos=["Sem energia, sem vidas: erre à vontade", "100% sem internet", "Explicado em português", "Simulados no formato da prova", "Aviso 2 dias antes de cobrar"],
  ver_tudo="Ver tudo sobre o app", ver_url="../alemao.html",
  rodape="Goethe-Institut, telc, TestDaF e ÖSD são marcas de seus respectivos donos. O Alemão Offline é independente, não tem ligação com essas instituições e não emite certificados oficiais. O app não garante visto, emprego, aumento nem aprovação. App Store é marca da Apple Inc.",
  links='<a href="../suporte.html">Suporte</a> · <a href="../privacidade.html">Privacidade</a> · <a href="../termos.html">Termos</a> · <a href="../guias/index.html">Guias</a> · <a href="https://www.youtube.com/@alemaoofflineapp">YouTube</a>',
  faq_comum=[("Funciona no Android?", "Não. O app é feito para iPhone e iPad."),
             ("Como funciona o teste grátis de 7 dias?", "O teste vale no plano anual, para quem assina pela primeira vez: 7 dias de Premium sem pagar, e o app avisa 2 dias antes da cobrança. O plano mensal não tem teste grátis. Para cancelar: Ajustes do iPhone, seu nome, Assinaturas.")],
  indice_h1="Alemão do zero ao C1, em português e sem internet", indice_lead="Para trabalhar, morar ou passar na prova. Aulas curtas, simulados no formato da prova e tudo funciona offline. Comece grátis no iPhone ou iPad.",
  indice_t="Escolha o seu objetivo", indice_d="Páginas do Alemão Offline por objetivo: salário, oportunidades, visto, vagas, estudo offline, formato da prova, certificação, método e progresso.",
  img="../img/", img_cena="../img/", cena_leg="Cenas ilustradas.", icone="../img/icone.png", og_img=BASE + "img/og.png", pasta="alemao/", ct_pref="lp_",
 ),
 "en": dict(
  lang="en", og="en_GB", nome="German Offline", outro="Português", btn="Start free on the App Store",
  sob="Free to download: Module 0, the first module of every level and Mock Exam no. 1. For iPhone and iPad.",
  android="For now the app is only for iPhone and iPad. Open this page on an iPhone or iPad to download it.",
  como_t="How German Offline helps", precos_k="Free vs Premium", precos_t="Start free. Subscribe when you want to go further.",
  gratis=("Free forever", "Module 0 of the Pass Protocol, the first module of every level (A1, A2, B1, B2 and C1) and the full B2 Mock Exam no. 1."),
  anual=None, mensal=None,
  ext="Yearly plan with a 7-day free trial on your first subscription, or a monthly plan, at your App Store's local price.",
  cobra="Billing is handled by Apple. During the yearly plan's trial, the app reminds you 2 days before billing; if you don't cancel before the 7 days end, Apple charges the plan.",
  faq_t="FAQ", mais_t="See also", final_t="Would you pass the exam today?",
  final_p="Take Mock Exam no. 1 for free, timed, and find out. A1 to C1, explained in English, offline.",
  selos=["No energy, no lives: make mistakes freely", "100% offline", "Explained in English", "Mock exams in the exam format", "Reminder 2 days before billing"],
  ver_tudo="See everything about the app", ver_url="../german.html",
  rodape="Goethe-Institut, telc, TestDaF and ÖSD are trademarks of their respective owners. German Offline is independent, not affiliated with those institutions and does not issue official certificates. The app doesn't guarantee a visa, a job, a raise or a pass. App Store is a trademark of Apple Inc.",
  links='<a href="../support.html">Support</a> · <a href="../privacy.html">Privacy</a> · <a href="../terms.html">Terms</a> · <a href="../guides/index.html">Guides</a> · <a href="https://www.youtube.com/@alemaoofflineapp">YouTube</a>',
  faq_comum=[("Does it work on Android?", "No. The app is made for iPhone and iPad."),
             ("How does the 7-day free trial work?", "The trial comes with the yearly plan on your first subscription: 7 days of Premium without paying, and the app reminds you 2 days before billing. The monthly plan has no free trial. To cancel: iPhone Settings, your name, Subscriptions.")],
  indice_h1="German from zero to C1, offline", indice_lead="For work, life in Germany or your exam. Short lessons, mock exams in the exam format and everything works offline. Start free on iPhone or iPad.",
  indice_t="Pick your goal", indice_d="German Offline pages by goal: salary, opportunities, visas, jobs, offline study, exam format, certification, method and progress.",
  img="../../img-en/", img_cena="../../img/", cena_leg="Illustrated scenes.", icone="../../img/icone.png", og_img=BASE + "img-en/og.png", pasta="en/german/", ct_pref="lp_en_",
 ),
}


CENAS = {
    "_": ("heroi-trabalho", ("Enfermeira, eletricista e engenheiro estrangeiros trabalhando na Alemanha", "A nurse, an electrician and an engineer from abroad at work in Germany")),
    "vagas-linkedin": ("chancenkarte", ("Colegas conversam num escritório na Alemanha", "Colleagues talking in an office in Germany")),
    "salario": ("chancenkarte", ("Colegas conversam num escritório na Alemanha", "Colleagues talking in an office in Germany")),
    "c1": ("chancenkarte", ("Colegas conversam num escritório na Alemanha", "Colleagues talking in an office in Germany")),
    "emprego-na-alemanha": ("ausbildung", ("Mestre de obras explica uma regra ao eletricista estrangeiro", "A site foreman explains a rule to an electrician from abroad")),
    "estudar-offline": ("iniciante", ("Cliente explica ao garçom que a conta do café está errada", "A customer tells the waiter the café bill is wrong")),
    "portugues-e-ingles": ("iniciante", ("Cliente explica ao garçom que a conta do café está errada", "A customer tells the waiter the café bill is wrong")),
    "oportunidades": ("morar", ("Vizinho alemão avisa que no domingo não pode furar a parede", "A German neighbour says drilling is not allowed on Sundays")),
    "acompanhe-seu-progresso": ("iniciante", ("Cliente explica ao garçom que a conta do café está errada", "A customer tells the waiter the café bill is wrong")),
    "protocolo-aprovado": ("enfermagem", ("Enfermeira e enfermeiro conversam no corredor do hospital", "Two nurses talking in a hospital corridor")),
}


def url(lg, slug):
    return BASE + T[lg]["pasta"] + slug + ".html"


def pagina(lg, d, todos, par):
    t = T[lg]
    pt_slug = d["slug"] if lg == "pt" else d["pt"]
    en_slug = par["slug"] if lg == "pt" else d["slug"]
    outro_href = ("../en/german/%s.html" % en_slug) if lg == "pt" else ("../../alemao/%s.html" % pt_slug)
    ct_padrao = t["ct_pref"] + d["ct"]
    faq = d["faq"] + t["faq_comum"]
    n = len(d["por_que"])
    cls = " c5" if n == 5 else (" c4" if n == 4 else "")

    ld = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq],
    }
    import json
    ld = json.dumps(ld, ensure_ascii=False, indent=1)

    if lg == "pt":
        precos = (
            '<div class="planos so-br">'
            '<div class="plano"><h3>%s</h3><p>%s</p></div>'
            '<div class="plano destaque"><h3>%s</h3><b class="preco">%s</b><p>%s</p></div>'
            '<div class="plano"><h3>%s</h3><b class="preco">%s</b><p>%s</p></div>'
            '</div><div class="planos so-ext"><div class="plano"><h3>%s</h3><p>%s</p></div><div class="plano destaque"><p>%s</p></div></div>'
        ) % (E(t["gratis"][0]), E(t["gratis"][1]), E(t["anual"][0]), E(t["anual"][1]), E(t["anual"][2]),
             E(t["mensal"][0]), E(t["mensal"][1]), E(t["mensal"][2]), E(t["gratis"][0]), E(t["gratis"][1]), E(t["ext"]))
    else:
        precos = '<div class="planos"><div class="plano"><h3>%s</h3><p>%s</p></div><div class="plano destaque"><h3>Premium</h3><p>%s</p></div></div>' % (
            E(t["gratis"][0]), E(t["gratis"][1]), E(t["ext"]))

    cards = "".join('<div class="card"><h3>%s</h3><p>%s</p></div>' % (E(h), E(p)) for h, p in d["por_que"])
    cn, calt = CENAS.get(d.get("pt", d["slug"]), CENAS["_"])
    w, h = (1200, 500) if cn == "heroi-trabalho" else (720, 405)
    cena = ('<picture class="cena-heroi"><source srcset="%scenas/%s.webp" type="image/webp"><img src="%scenas/%s.jpg" alt="%s" width="%d" height="%d" fetchpriority="high"></picture><p class="cena-legenda">%s</p>'
            % (t["img_cena"], cn, t["img_cena"], cn, E(calt[0 if lg == "pt" else 1]), w, h, E(t["cena_leg"])))
    selos = "".join("<li>%s</li>" % E(x) for x in t["selos"])
    como = "".join('<div class="card"><h3>%s</h3><p>%s</p></div>' % (E(h), p if "<a " in p else E(p)) for h, p in d["como"])
    faqh = "".join('<details><summary>%s</summary><p>%s</p></details>' % (E(q), E(r)) for q, r in faq)
    mais = "".join('<li><a href="%s.html">%s</a></li>' % (o["slug"], E(o["kicker"])) for o in todos if o["slug"] != d["slug"])
    fonte = '<p class="fonte">%s</p>' % d["fontes"] if d["fontes"] else ""
    cta = ('<div class="cta-box"><a class="btn" data-cta href="{app}?ct={ct}">{btn}</a>'
           '<p class="sob-btn{esc}">{sob}</p><p class="so-android sob-btn{esc}">{android}</p></div>')

    def c(esc=""):
        return cta.format(app=APP, ct=ct_padrao, btn=E(t["btn"]), sob=E(t["sob"]), android=E(t["android"]), esc=esc)

    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(d['titulo'])} | {t['nome']}</title>
<meta name="description" content="{E(d['desc'])}">
<meta name="theme-color" content="#1F4E79">
<meta name="apple-itunes-app" content="app-id=6842768637">
<link rel="canonical" href="{url(lg, d['slug'])}">
<link rel="alternate" hreflang="pt" href="{url('pt', pt_slug)}">
<link rel="alternate" hreflang="en" href="{url('en', en_slug)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['og']}">
<meta property="og:title" content="{E(d['h1'])}">
<meta property="og:description" content="{E(d['desc'])}">
<meta property="og:image" content="{t['og_img']}">
<meta property="og:url" content="{url(lg, d['slug'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{t['icone']}">
<link rel="apple-touch-icon" href="{t['icone']}">
<style>{CSS}</style>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<div class="faixa-android">{E(t['android'])}</div>
<header class="heroi">
 <div class="wrap">
  <div class="topo"><img src="{t['icone']}" alt=""><a class="marca" href="{t['ver_url']}">{t['nome']}</a><a class="lang" href="{outro_href}" hreflang="{'en' if lg == 'pt' else 'pt'}">{t['outro']}</a></div>
  <div class="heroi-grid">
   <div>
    {cena}
    <span class="kicker">{E(d['kicker'])}</span>
    <h1>{E(d['h1'])}</h1>
    <p class="lead">{E(d['lead'])}</p>
    <ul class="checks">{''.join('<li>%s</li>' % E(x) for x in d['checks'])}</ul>
    {c()}
   </div>
   <div class="fone"><img src="{t['img']}{d['img']}.jpg" alt="" width="600" height="1300" loading="lazy"></div>
  </div>
 </div>
</header>
<main>
<section class="espaco"><div class="wrap">
 <h2>{E(d['por_que_t'])}</h2>
 <div class="cards{cls}">{cards}</div>
 {fonte}
</div></section>
<section class="alt"><div class="wrap">
 <h2>{E(t['como_t'])}</h2>
 <div class="cards">{como}</div>
 <ul class="selos">{selos}</ul>
 <p class="aviso">{E(d['aviso'])}</p>
</div></section>
<section><div class="wrap">
 <span class="kicker" style="color:var(--link)">{E(t['precos_k'])}</span>
 <h2>{E(t['precos_t'])}</h2>
 {precos}
 <p class="fonte">{E(t['cobra'])}</p>
 <div style="margin-top:18px">{c(' esc')}</div>
</div></section>
<section class="alt"><div class="wrap">
 <h2>{E(t['faq_t'])}</h2>
 <div class="faq">{faqh}</div>
 <h2 style="margin-top:40px">{E(t['mais_t'])}</h2>
 <ul class="mais">{mais}<li><a href="{t['ver_url']}">{E(t['ver_tudo'])}</a></li></ul>
</div></section>
<section class="final"><div class="wrap">
 <img src="{t['icone']}" alt="" width="84" height="84" style="width:84px;border-radius:20px;margin:0 auto 16px">
 <h2>{E(t['final_t'])}</h2>
 <p>{E(t['final_p'])}</p>
 {c()}
</div></section>
</main>
<footer><div class="wrap">
 <p>{E(t['rodape'])}</p>
 <p>© 2026 Sprachwerk Apps · {t['links']}</p>
</div></footer>
<div class="fixa"><a class="btn" data-cta href="{APP}?ct={ct_padrao}">{E(t['btn'])}</a></div>
<script>
var LINK_APP_STORE = "{APP}";
var CT_PADRAO = "{ct_padrao}";
var PAGINA_PT = {'true' if lg == 'pt' else 'false'};
{JS}</script>
</body>
</html>
"""


def indice(lg, todos):
    t = T[lg]
    ct_padrao = t["ct_pref"] + "objetivos"

    def thumb(slug):
        cn, calt = CENAS.get(slug, CENAS["_"])
        return ('<picture class="mini-cena"><source srcset="%scenas/%s.webp" type="image/webp"><img src="%scenas/%s.jpg" alt="" width="720" height="405" loading="lazy" decoding="async"></picture>'
                % (t["img_cena"], cn, t["img_cena"], cn))

    itens = "".join('<div class="card card-cena">%s<h3><a href="%s.html">%s</a></h3><p>%s</p></div>'
                    % (thumb(d.get("pt", d["slug"])), d["slug"], E(d["h1"]), E(d["desc"])) for d in todos)
    outro = "../en/german/index.html" if lg == "pt" else "../../alemao/index.html"
    calt = CENAS["_"][1][0 if lg == "pt" else 1]
    selos = "".join("<li>%s</li>" % E(x) for x in t["selos"])
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(t['indice_h1'])} | {t['nome']}</title>
<meta name="description" content="{E(t['indice_d'])}">
<meta name="theme-color" content="#1F4E79">
<meta name="apple-itunes-app" content="app-id=6842768637">
<link rel="canonical" href="{BASE}{t['pasta']}">
<link rel="alternate" hreflang="pt" href="{BASE}alemao/">
<link rel="alternate" hreflang="en" href="{BASE}en/german/">
<meta property="og:image" content="{t['og_img']}">
<link rel="icon" href="{t['icone']}">
<style>{CSS}
.card-cena{{padding:0;overflow:hidden}}.card-cena .mini-cena img{{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}}
.card-cena h3,.card-cena p{{padding:0 20px}}.card-cena h3{{margin-top:14px}}.card-cena p{{padding-bottom:18px}}
</style>
</head>
<body>
<div class="faixa-android">{E(t['android'])}</div>
<header class="heroi"><div class="wrap">
 <div class="topo"><img src="{t['icone']}" alt=""><a class="marca" href="{t['ver_url']}">{t['nome']}</a><a class="lang" href="{outro}">{t['outro']}</a></div>
 <div style="max-width:720px;padding:6px 0 36px">
  <picture class="cena-heroi"><source srcset="{t['img_cena']}cenas/heroi-trabalho.webp" type="image/webp"><img src="{t['img_cena']}cenas/heroi-trabalho.jpg" alt="{E(calt)}" width="1200" height="500" fetchpriority="high"></picture>
  <p class="cena-legenda">{E(t['cena_leg'])}</p>
  <h1>{E(t['indice_h1'])}</h1>
  <p class="lead">{E(t['indice_lead'])}</p>
  <div class="cta-box"><a class="btn" data-cta href="{APP}?ct={ct_padrao}">{E(t['btn'])}</a><p class="sob-btn">{E(t['sob'])}</p></div>
 </div>
</div></header>
<main>
<section><div class="wrap">
 <h2>{E(t['indice_t'])}</h2>
 <ul class="selos">{selos}</ul>
 <div class="cards c4" style="margin-top:22px">{itens}</div>
</div></section>
</main>
<footer><div class="wrap"><p>{E(t['rodape'])}</p><p>© 2026 Sprachwerk Apps · {t['links']}</p></div></footer>
<div class="fixa"><a class="btn" data-cta href="{APP}?ct={ct_padrao}">{E(t['btn'])}</a></div>
<script>
var LINK_APP_STORE = "{APP}";
var CT_PADRAO = "{ct_padrao}";
var PAGINA_PT = {'true' if lg == 'pt' else 'false'};
{JS}</script>
</body>
</html>
"""


def main():
    gerados = []
    for lg, lista, pares in (("pt", PT, EN), ("en", EN, PT)):
        pasta = os.path.join(RAIZ, T[lg]["pasta"])
        os.makedirs(pasta, exist_ok=True)
        for d in lista:
            if lg == "pt":
                par = next(e for e in EN if e["pt"] == d["slug"])
            else:
                par = next(p for p in PT if p["slug"] == d["pt"])
            caminho = os.path.join(pasta, d["slug"] + ".html")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(pagina(lg, d, lista, par))
            gerados.append(url(lg, d["slug"]))
        with open(os.path.join(pasta, "index.html"), "w", encoding="utf-8") as f:
            f.write(indice(lg, lista))
        gerados.append(BASE + T[lg]["pasta"])
    print("\n".join(gerados))
    return gerados


if __name__ == "__main__":
    main()
