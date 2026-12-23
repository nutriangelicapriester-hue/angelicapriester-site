"""Gera index.html a partir do design feito no Claude (Estrutura-Antiga.dc.html).
Uso: python3 _ferramentas/gerar.py CAMINHO/Estrutura-Antiga.dc.html"""
import re, sys, pathlib, json
raiz = pathlib.Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
IMAGENS = {
    '/_blob/325bf6d9f6d948a1d8a7edc7eea22b4c': '/img/foto-consultorio.jpg',
    '/_blob/60472af74323fab748617899d72f1eec': '/img/foto-varanda.jpg',
}
URL = 'https://angelicapriester.com.br'
TITULO = 'Angélica Priester | Nutricionista e esteticista para acne e melasma'
DESC = 'Cuidado da pele de dentro para fora, unindo alimentação e skincare. Acne adulta, acne na SOP e melasma. Online e em Francisco Beltrão, PR.'
estilo = re.search(r'<style>(.*?)</style>', s, re.S).group(1).strip()
corpo = re.search(r'</helmet>(.*?)</x-dc>', s, re.S).group(1).strip()
for a, b in IMAGENS.items():
    corpo = corpo.replace(a, b)
assert '/_blob/' not in corpo, 'imagem nova no design: salve em img/ e acrescente em IMAGENS'
# A seção de depoimentos só entra no ar com feedbacks reais.
def dep(m):
    return '' if '[Feedback' in m.group(0) else m.group(0)
corpo = re.sub(r'<section id="depoimentos".*?</section>\n?', dep, corpo, flags=re.S)
assert not re.search(r'\{\{|>\[[A-ZÀ-Ú]', corpo), 'sobrou texto provisório'
ld = {'@context': 'https://schema.org', '@type': 'HealthAndBeautyBusiness', 'name': 'Angélica Priester · Nutrição e Estética',
      'url': URL, 'image': URL + '/img/compartilhar.jpg', 'telephone': '+5546991205575',
      'address': {'@type': 'PostalAddress', 'addressLocality': 'Francisco Beltrão', 'addressRegion': 'PR', 'addressCountry': 'BR'}}
html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITULO}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}/">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#244C4A">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{TITULO}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}/">
<meta property="og:image" content="{URL}/img/compartilhar.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;1,400;1,500&amp;family=Poppins:wght@300;400;500&amp;display=swap" rel="stylesheet">
<style>
{estilo}
@media (prefers-reduced-motion: no-preference){{html{{scroll-behavior:smooth}}}}
a:focus-visible{{outline:3px solid #C88761;outline-offset:3px}}
</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{corpo}
</body>
</html>
'''
(raiz / 'index.html').write_text(html, encoding='utf-8')
print('index.html gerado,', len(html), 'caracteres')
