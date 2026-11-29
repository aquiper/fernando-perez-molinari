# -*- coding: utf-8 -*-
"""Build the static site.

    python3 _src/build.py                     # PREVIEW (default): noindex, robots Disallow, banner
    FPM_MODE=production python3 _src/build.py # PRODUCTION: indexable, no banner, sitemap in robots.txt

The contact form is controlled separately (lib.FORM_ACTIVE and assets/js/config.js).
Output: /es/, /en/, /de/ (one static page per language, work pages under /<lang>/obras/),
root redirect pages for the old URLs, 404.html, robots.txt, sitemap.xml, CNAME.
"""
import os,sys,datetime,shutil,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import *
import content, pages1, pages2, pages3
OUT=ROOT
TODAY=datetime.date.today().isoformat()

DESC={
 'index':('Fernando Pérez Molinari, artista visual de Lima en Berlín: esculturas y títeres de luz de papel y alambre para exposiciones y espectáculos.',
          'Fernando Pérez Molinari, visual artist from Lima based in Berlin: sculptures and puppets of light made from paper and wire, for galleries and the stage.',
          'Fernando Pérez Molinari, bildender Künstler aus Lima in Berlin: Skulpturen und Figuren aus Licht, aus Papier und Draht, für Ausstellungen und Bühne.'),
 'sobre':('Biografía de Fernando Pérez Molinari: de Lima a Berlín, esculturas de papel y luz, teatro de figuras y talleres.',
          'Biography of Fernando Pérez Molinari: from Lima to Berlin, paper and light sculptures, figure theatre and workshops.',
          'Biografie von Fernando Pérez Molinari: von Lima nach Berlin, Papier- und Lichtskulpturen, Figurentheater und Workshops.'),
 'propuesta':('Propuesta artística de Fernando Pérez Molinari: luz, sombra y autoconocimiento, en instalaciones escultóricas y en escena.',
          'Artist statement by Fernando Pérez Molinari: light, shadow and self-knowledge, in sculptural installations and on stage.',
          'Künstlerisches Statement von Fernando Pérez Molinari: Licht, Schatten und Selbsterkenntnis, in skulpturalen Installationen und auf der Bühne.'),
 'obras':('Obras de Fernando Pérez Molinari: Horse of light, El Uno, The Labyrinth Guardian, Picaflor de los Andes y otras esculturas de luz.',
          'Works by Fernando Pérez Molinari: Horse of light, El Uno, The Labyrinth Guardian, Picaflor de los Andes and other sculptures of light.',
          'Werke von Fernando Pérez Molinari: Horse of light, El Uno, The Labyrinth Guardian, Picaflor de los Andes und weitere Lichtskulpturen.'),
 'archivo':('Archivo de imágenes de las esculturas de luz de Fernando Pérez Molinari.','Image archive of Fernando Pérez Molinari’s sculptures of light.','Bildarchiv der Lichtskulpturen von Fernando Pérez Molinari.'),
 'exposiciones':('Exposiciones de Fernando Pérez Molinari, de Lima a Berlín: Galerie Wedding, Wald Galerie Ferch, WerkStadt y más.',
          'Exhibitions by Fernando Pérez Molinari, from Lima to Berlin: Galerie Wedding, Wald Galerie Ferch, WerkStadt and more.',
          'Ausstellungen von Fernando Pérez Molinari, von Lima bis Berlin: Galerie Wedding, Wald Galerie Ferch, WerkStadt und mehr.'),
 'escena':('Escena y talleres: FoKo Walking-Act, Papo und das Licht y talleres en la Galerie Wedding.',
          'Stage and workshops: FoKo Walking-Act, Papo und das Licht and workshops at Galerie Wedding.',
          'Bühne und Workshops: FoKo Walking-Act, Papo und das Licht und Workshops in der Galerie Wedding.'),
 'acompanar':('Acompañar con el arte: Fernando Pérez Molinari como titiritero y acompañante de hospicio con niños en Berlín, con el servicio de hospicio infantil de Cáritas.',
          'Art and Companionship: Fernando Pérez Molinari as a puppeteer and hospice companion for children in Berlin, with the Caritas children’s hospice service.',
          'Kunst als Begleitung: Fernando Pérez Molinari als Puppenspieler und Hospizbegleiter für Kinder in Berlin, im Kinderhospizdienst der Caritas.'),
 'prensa':('Prensa y descargas: artículos, entrevistas y catálogo de Fernando Pérez Molinari.','Press and downloads: articles, interviews and the catalogue of Fernando Pérez Molinari.','Presse und Downloads: Artikel, Interviews und Katalog von Fernando Pérez Molinari.'),
 'contacto':('Contacto con Fernando Pérez Molinari.','Contact Fernando Pérez Molinari.','Kontakt zu Fernando Pérez Molinari.'),
 'gracias':('Gracias por su mensaje.','Thank you for your message.','Danke für Ihre Nachricht.'),
 'fuentes':('Referencias públicas sobre Fernando Pérez Molinari.','Public references on Fernando Pérez Molinari.','Öffentliche Referenzen zu Fernando Pérez Molinari.'),
 'impressum':('Impressum y privacidad.','Legal notice and privacy.','Impressum und Datenschutz.'),
}
SPEC=[
 ('index',('Inicio','Home','Start'),pages1.home,'index',None),
 ('sobre',('Biografía','Biography','Biografie'),pages1.sobre,'sobre','img/p/artista-taller-1.jpg'),
 ('propuesta',('Propuesta artística','Artist statement','Künstlerisches Statement'),pages1.propuesta,'index',None),
 ('obras',('Obras','Works','Werke'),pages2.obras,'obras',None),
 ('archivo',('Archivo de imágenes','Image archive','Bildarchiv'),pages2.archivo,'obras',None),
 ('exposiciones',('Exposiciones','Exhibitions','Ausstellungen'),pages2.exposiciones,'exposiciones','img/p/wedding-1.jpg'),
 ('escena',('Escena y talleres','Stage & workshops','Bühne & Workshops'),pages3.escena,'escena','img/p/spratte-054.jpg'),
 ('acompanar',('Acompañar con el arte','Art and Companionship','Kunst als Begleitung'),pages3.acompanar,'sobre',None),
 ('prensa',('Prensa','Press','Presse'),pages3.prensa,'prensa',None),
 ('contacto',('Contacto','Contact','Kontakt'),pages3.contacto,'contacto',None),
 ('gracias',('Gracias','Thank you','Danke'),pages3.gracias,'contacto',None),
 ('fuentes',('Referencias','References','Referenzen'),pages3.fuentes,None,None),
 ('impressum',('Impressum','Impressum','Impressum'),pages3.impressum,None,None),
]
NOINDEX={'gracias'}
I={'es':0,'en':1,'de':2}

def write(rel, text):
    p=os.path.join(OUT,rel); os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'w',encoding='utf-8').write(text)

# clean generated language folders (they are fully regenerated)
for l in LANGS:
    shutil.rmtree(os.path.join(OUT,l),ignore_errors=True)

sitemap_urls=[]
for l in LANGS:
    set_lang(l)
    for slug,titles,fn,nav,og in SPEC:
        paths={x:u(slug,x) for x in LANGS}
        page=layout(slug,titles[I[l]],fn(),DESC[slug][I[l]],paths,og_img=og,nav_slug=nav,noindex=slug in NOINDEX)
        rel=paths[l].lstrip('/')+('index.html' if paths[l].endswith('/') else '')
        write(rel,page)
        if slug not in NOINDEX: sitemap_urls.append(paths)
    for w in content.WORKS:
        paths={x:wu(w['slug'],x) for x in LANGS}
        page=layout('obra:'+w['slug'],title_plain(w),pages1.work_page(w),pages1.work_desc(w),paths,og_img=pages1.wimg_rel(w['imgs'][0]),nav_slug='obras')
        write(paths[l].lstrip('/'),page)
        sitemap_urls.append(paths)
    print(l,'ok')

# ---- renamed works: keep the old URL as a noindex redirect (not in the sitemap)
for old,new in (('el-vividor','el-bebedor'),):
    for l in LANGS:
        tgt=wu(new,l)
        write(wu(old,l).lstrip('/'), """<!doctype html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="0;url=%s">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="%s%s">
<title>%s</title>
<script>location.replace('%s'+location.search+location.hash)</script>
</head>
<body>
<p><a href="%s">%s</a></p>
</body>
</html>
""" % (l, tgt, SITE_BASE, tgt, NAME, tgt, tgt, NAME))

# de-duplicate sitemap entries (one per page, with all languages)
seen=set(); SM=[]
for p in sitemap_urls:
    k=p['es']
    if k not in seen: seen.add(k); SM.append(p)

# ---- root: old URLs redirect to the visitor's language, keeping ?query and #fragment
set_lang('es')
def root_redirect(slug):
    page=('' if slug=='index' else slug+'.html')
    paths={x:u(slug,x) for x in LANGS}
    tgt=paths['es']
    robots='noindex,follow' if not PREVIEW else 'noindex,nofollow'
    target_page=paths['es'][4:]  # strip '/es/'
    links=' · '.join(f'<a href="{paths[x]}" hreflang="{x}" lang="{x}">{LANGNAME[x]}</a>' for x in LANGS)
    return f'''<!doctype html>
<html lang="es">
<head>
<script>(function(){{var L=['es','en','de'],l=null;try{{l=localStorage.getItem('fpm-lang')}}catch(e){{}}
if(L.indexOf(l)<0){{l=(navigator.language||'').slice(0,2).toLowerCase();if(L.indexOf(l)<0)l='en'}}
location.replace('/'+l+'/{target_page}'+location.search+location.hash)}})()</script>
<meta http-equiv="refresh" content="0;url={tgt}">
{head_common(NAME, DESC[slug if slug in DESC else 'index'][0], paths, OG_DEFAULT, robots, '')}
</head>
<body class="redir"><main class="wrap" style="padding:140px 0"><p><a class="brand" href="{tgt}">{NAME}</a></p><p>{links}</p></main></body>
</html>'''
for slug in ['index','sobre','acompanar','obras','exposiciones','escena','prensa','contacto','gracias','fuentes','impressum']:
    write(('index' if slug=='index' else slug)+'.html', root_redirect(slug))

# ---- 404 (one page, all three languages; absolute links so it works at any depth)
p404=f'''<!doctype html>
<html lang="es">
<head>
{head_common('404 — '+NAME, 'Página no encontrada · Page not found · Seite nicht gefunden', None, OG_DEFAULT, 'noindex,nofollow', '')}
</head>
<body>
<header class="top"><a class="brand" href="/">Fernando <b>Pérez</b> Molinari</a>
<nav class="lang" aria-label="Language"><a href="/de/" hreflang="de" lang="de">DE</a><a href="/en/" hreflang="en" lang="en">EN</a><a href="/es/" hreflang="es" lang="es">ES</a></nav></header>
<main id="contenido"><div class="pagehead"><div class="wrap"><div class="eyebrow">404</div>
<h1 class="ph1">Esta luz se apagó</h1>
<p class="lead" lang="en">This light went out.</p><p class="lead" lang="de">Dieses Licht ist erloschen.</p></div></div>
<section class="tight"><div class="wrap"><p>
<a class="btn" href="/es/" lang="es">Inicio · Obras</a> <a class="btn ghost" href="/en/" lang="en">Home · Works</a> <a class="btn ghost" href="/de/" lang="de">Start · Werke</a></p>
<p class="small mute"><a href="/es/obras.html">Obras</a> · <a href="/en/obras.html">Works</a> · <a href="/de/obras.html">Werke</a> · <a href="/es/contacto.html">Contacto</a> · <a href="/en/contacto.html">Contact</a> · <a href="/de/contacto.html">Kontakt</a></p>
</div></section></main>
</body>
</html>'''
write('404.html',p404)

# ---- robots.txt
if PREVIEW:
    robots='''# PREVIEW build — not indexed until the official launch (FPM_MODE=production).
User-agent: *
Disallow: /
'''
else:
    robots=f'''User-agent: *
Allow: /
Sitemap: {SITE_BASE}/sitemap.xml
'''
write('robots.txt',robots)

# ---- sitemap.xml (language versions linked with hreflang; thank-you and 404 excluded)
parts=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for p in SM:
    for l in LANGS:
        alts=''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE_BASE}{p[x]}"/>' for x in LANGS)
        parts.append(f'  <url><loc>{SITE_BASE}{p[l]}</loc><lastmod>{TODAY}</lastmod>{alts}</url>')
parts.append('</urlset>\n')
write('sitemap.xml','\n'.join(parts))

# ---- custom domain for GitHub Pages
write('CNAME','fernandoperezmolinari.de\n')
print('MODE',MODE,'| pages:',len(SM)*3,'| robots/sitemap/CNAME/404 written')
