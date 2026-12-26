# Sprachwerk Apps

Site público dos apps da Sprachwerk Apps, publicado pelo GitHub Pages.

**Alemão Offline**
- [Início](https://joaoassuncao19869.github.io/sprachwerk-apps/)
- [Política de privacidade](https://joaoassuncao19869.github.io/sprachwerk-apps/privacidade.html)
- [Suporte](https://joaoassuncao19869.github.io/sprachwerk-apps/suporte.html)
- Em inglês: [Privacy](https://joaoassuncao19869.github.io/sprachwerk-apps/en/privacy.html) · [Terms](https://joaoassuncao19869.github.io/sprachwerk-apps/en/terms.html) · [Support](https://joaoassuncao19869.github.io/sprachwerk-apps/en/support.html)

**Inglês Offline** (pasta `ingles-offline/`)
- [Início](https://joaoassuncao19869.github.io/sprachwerk-apps/ingles-offline/)
- [Política de privacidade](https://joaoassuncao19869.github.io/sprachwerk-apps/ingles-offline/privacidade.html)
- [Suporte](https://joaoassuncao19869.github.io/sprachwerk-apps/ingles-offline/suporte.html)
- [Termos de uso](https://joaoassuncao19869.github.io/sprachwerk-apps/ingles-offline/termos.html)

Os arquivos de origem ficam na pasta `site/` do repositório de cada app.

**Páginas por ângulo de venda (para anúncios)**
- Português: [alemao/](https://joaoassuncao19869.github.io/sprachwerk-apps/alemao/) · Inglês: [en/german/](https://joaoassuncao19869.github.io/sprachwerk-apps/en/german/)
- Geradas por `python3 _ferramentas/gerar_angulos.py`; os textos ficam em `_ferramentas/angulos_conteudo.py`.
- Link de anúncio: `.../alemao/visto.html?ct=meta_<nome>` (o `ct` vai para a App Store). Use `&r=ext` nos anúncios do exterior para esconder os preços em reais.

**Artigos (revisões de fontes)**
- [Artigos](https://joaoassuncao19869.github.io/sprachwerk-apps/artigos/) (pasta `artigos/`)
- Gerados por `python3 _ferramentas/gerar_artigos.py`; os textos ficam em `_ferramentas/artigos_conteudo.py`. Para trocar o endereço do site, mude `BASE`.

**Guias e arquivos para buscadores e IAs**
- [Guias](https://joaoassuncao19869.github.io/sprachwerk-apps/guias/) (pasta `guias/`)
- `sitemap.xml` (mapa do site para enviar ao Google Search Console e ao Bing Webmaster Tools)
- `llms.txt` (resumo dos apps para IAs)
