# -*- coding: utf-8 -*-
"""Shared helpers for the static site of Fernando Pérez Molinari.

Build settings
--------------
MODE          'PREVIEW' (default) or 'PRODUCTION'. Controls robots meta,
              robots.txt, the preview banner and preview-only footer text.
              Override with the environment variable FPM_MODE.
FORM_ACTIVE   Independent of MODE. While False the contact form is hidden,
              disabled and nothing is sent (see also assets/js/config.js).
SITE_BASE     Public origin used for canonical, hreflang, og:url and sitemap.
"""
import html, json, re, os
from imgs import variants
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME="Fernando Pérez Molinari"
VERSION="1.0.5"
CATALOG_VERSION="1.0.1"  # version printed in the catalogue PDFs (bump only when the PDFs are re-rendered)

MODE=os.environ.get('FPM_MODE','PREVIEW').upper()
assert MODE in ('PREVIEW','PRODUCTION'), MODE
PREVIEW = MODE=='PREVIEW'
FORM_ACTIVE=True
SITE_BASE=os.environ.get('FPM_BASE','https://fernandoperezmolinari.de').rstrip('/')
ROBOTS='noindex,nofollow' if PREVIEW else 'index,follow'
LANGS=('es','en','de')
INSTAGRAM='https://www.instagram.com/fernando_perez_molinari/'
EMAIL='condealas@web.de'

# Current build language. None = trilingual page (404 only), toggled by CSS/JS.
LANG=None
def set_lang(l):
    global LANG
    LANG=l

def T(es,en,de):
    if LANG: return {'es':es,'en':en,'de':de}[LANG]
    return f'<span data-l="es">{es}</span><span data-l="en">{en}</span><span data-l="de">{de}</span>'
def TB(es,en,de):
    if LANG: return {'es':es,'en':en,'de':de}[LANG]
    return f'<div class="blk"><div data-l="es">{es}</div><div data-l="en">{en}</div><div data-l="de">{de}</div></div>'
def P(es,en,de,cls=''):
    c=f' class="{cls}"' if cls else ''
    if LANG: return f'<p{c}>{T(es,en,de)}</p>'
    return f'<p{c}>{T(es,en,de)}</p>'
def tt(x):
    """text that may be a plain string or an (es,en,de) tuple"""
    if isinstance(x,(tuple,list)): return T(*x)
    return x

def same_title(a,b):
    def n(x):
        x=re.sub(r'[«»“”„"‘’]','',str(x or ''))
        return re.sub(r'\s+',' ',x).strip().lower()
    return bool(a) and bool(b) and n(a)==n(b)

def title_tr(w):
    """Translation of a work's original title into the current page language, or '' if none needed."""
    tr=w.get('title_tr')
    if not tr: return ''
    t=tt(tr) or ''
    if not t or same_title(t, w['title']): return ''
    return t

ORIG_LABEL=('Título original','Original title','Originaltitel')

def title_plain(w):
    """Reading-language title first, then the original title (labelled)."""
    t=title_tr(w)
    return f"{t} ({T(*ORIG_LABEL)}: {w['title']})" if t else w['title']

def title_html(w):
    """Reading-language title at full weight; the original beneath, labelled.
    Where the original already is the reading language, only the title appears."""
    t=title_tr(w)
    o=esc(w['title'])
    if not t: return o
    return (f'<span class="tl">{esc(t)}</span>'
            f'<span class="to"><span class="olab">{esc(T(*ORIG_LABEL))}:</span> {o}</span>')


def esc(s): return html.escape(s, quote=True)
def strip_tags(s): return re.sub(r'<[^>]+>','',s)

# ---------- URLs (absolute from the site root; the site lives at the domain root)
def u(slug, lang=None):
    l=lang or LANG or 'es'
    return f'/{l}/' if slug=='index' else f'/{l}/{slug}.html'
def wu(slug, lang=None):
    l=lang or LANG or 'es'
    return f'/{l}/obras/{slug}.html'
def ask(topic, title=''):
    from urllib.parse import quote
    q=f'?tema={quote(topic)}'+(f'&titulo={quote(title)}' if title else '')
    return u('contacto')+q

# ---------- images
def img(rel, alt, sizes='(max-width: 900px) 92vw, 50vw', cls='', eager=False):
    v=variants(rel)
    ss=', '.join(f'{url} {w}w' for w,url in v['set'])
    c=f' class="{cls}"' if cls else ''
    load='fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{v["mid"]}" srcset="{ss}" sizes="{sizes}" width="{v["w"]}" height="{v["h"]}" alt="{esc(alt)}"{c} {load}>'
def big(rel): return variants(rel)['big']

COURTESY=('Cortesía del artista','Courtesy of the artist','Mit freundlicher Genehmigung des Künstlers')
# Default photographer when no other credit is known: Fernando confirmed he is the author
# of photographs that had no credited photographer (28 Nov 2026).
def photo_credit(name):
    return T('Foto: ','Photo: ','Foto: ')+(name or NAME)

STMT={
 'note':(
  "Propuesta de Fernando Pérez Molinari: instalaciones escultóricas y propuesta escénica. Versión desarrollada a su petición (noviembre de 2026), a partir de su texto y de palabras suyas ya documentadas (Deutsche Welle, 2012). Él pide presentarla a su propio nombre, no como Noktiluca. El inglés es el texto de trabajo principal; el alemán y el español están escritos de forma propia. Su texto breve se conserva debajo, para comparar.",
  "A proposal by Fernando Pérez Molinari: sculptural installations and a stage proposal. Developed at his request (November 2026), from his short text and wording of his already on record (Deutsche Welle, 2012). He asks that it be presented under his own name, not as Noktiluca. English is the working primary text; German and Spanish were written natively. His short text is kept below, for comparison.",
  "Ein Vorschlag von Fernando Pérez Molinari: skulpturale Installationen und ein Bühnenvorschlag. Auf seine Bitte hin vertieft (November 2026), ausgehend von seinem kurzen Text und bereits dokumentierten eigenen Worten (Deutsche Welle, 2012). Er bittet, die Idee unter seinem eigenen Namen vorzustellen, nicht als Noktiluca. Das Englische ist der arbeitende Haupttext; Deutsch und Spanisch sind eigenständig formuliert. Sein kurzer Wortlaut steht darunter, zum Vergleich.",
 ),
 'd1':(
  'Esta es una propuesta que presento como Fernando Pérez Molinari, tanto en forma de instalaciones escultóricas como de propuesta escénica. Explora la relación entre la luz, la sombra y el autoconocimiento, inspirada en la psicología analítica. Las figuras son esculturas de papel y alambre, ahuecadas desde dentro, para que la luz pueda habitarlas.',
  'This proposal I put forward as Fernando Pérez Molinari, both as sculptural installations and as a stage proposal. It explores the relationship between light, shadow, and self-knowledge, inspired by analytical psychology. The figures are sculptures of paper and wire, hollowed from within, so that light can inhabit them.',
  'Diesen Vorschlag unterbreite ich als Fernando Pérez Molinari, sowohl als skulpturale Installationen als auch als Bühnenvorschlag. Er erkundet die Beziehung zwischen Licht, Schatten und Selbsterkenntnis, inspiriert von der analytischen Psychologie. Die Figuren sind Skulpturen aus Papier und Draht, von innen ausgehöhlt, damit Licht in ihnen wohnen kann.',
 ),
 'd2':(
  'En las instalaciones y en escena, estas figuras luminosas se encuentran con actores que interactúan con sus propias proyecciones. La obra cuestiona la identidad como superficie iluminada frente a la profundidad inconsciente. La dramaturgia visual plantea el paso del exterior al interior como un acto de despertar psíquico. Lo que se ve es la superficie iluminada; el camino de la obra es el paso hacia dentro, allí donde se encuentran la sombra y el autoconocimiento.',
  'In the installations and on stage, these luminous figures meet actors who interact with their own projections. The work questions identity as an illuminated surface versus unconscious depth. The visual dramaturgy frames the movement from exterior to interior as an act of psychic awakening. What can be seen is the lit surface; the path of the work is the passage inward, where shadow and self-knowledge meet.',
  'In den Installationen und auf der Bühne begegnen diese leuchtenden Figuren Schauspielern, die mit ihren eigenen Projektionen interagieren. Die Arbeit stellt die Identität als erleuchtete Oberfläche der unbewussten Tiefe gegenüber. Die visuelle Dramaturgie fasst den Weg vom Äußeren zum Inneren als einen Akt psychischen Erwachens. Sichtbar ist die erleuchtete Oberfläche; der Weg der Arbeit ist der Gang nach innen, dort wo Schatten und Selbsterkenntnis einander begegnen.',
 ),
 'd3':(
  'Son Geschichten aus Licht, historias de luz, de Lima a Berlín. Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento. Las figuras no sustituyen la oscuridad: le piden que se haga consciente.',
  'These are Geschichten aus Licht, stories of light, from Lima to Berlin. I try to play with the light that ordinary people carry inside, because light is movement. The figures do not replace the darkness; they ask it to become conscious.',
  'Es sind Geschichten aus Licht, getragen von Lima nach Berlin. Ich versuche, mit dem Licht zu spielen, das ganz normale Menschen in sich tragen, denn Licht ist Bewegung. Die Figuren ersetzen die Dunkelheit nicht; sie bitten sie, bewusst zu werden.',
 ),
 'jung':(
  "«No se llega a la iluminación imaginando figuras de luz, sino haciendo consciente la oscuridad.»",
  "“One does not become enlightened by imagining figures of light, but by making the darkness conscious.”",
  "„Man wird nicht erleuchtet, indem man Lichtgestalten imaginiert, sondern indem man die Dunkelheit bewusst macht.“",
 ),
 'jung_attr':'Carl Gustav Jung',
 'orig_note':(
  "Su texto breve, sin ampliar (inglés original, noviembre de 2026; ES/DE, traducción nuestra):",
  "His short text, unexpanded (English original, November 2026; ES/DE translated by us):",
  "Sein kurzer Text, ohne Erweiterung (englisches Original, November 2026; ES/DE von uns übersetzt):",
 ),
 'p1':(
  "El proyecto escénico explora la relación entre la luz, la sombra y el autoconocimiento, inspirado en la psicología analítica. A través de figuras luminosas que se ahuecan desde dentro y de actores que interactúan con sus propias proyecciones, cuestiona la identidad como superficie iluminada frente a la profundidad inconsciente.",
  "The stage project explores the relationship between light, shadow, and self-knowledge, inspired by analytical psychology. Through luminous figures that hollow out from within and actors interacting with their own projections, it questions identity as an illuminated surface versus unconscious depth.",
  "Das Bühnenprojekt erkundet die Beziehung zwischen Licht, Schatten und Selbsterkenntnis, inspiriert von der analytischen Psychologie. Durch leuchtende Figuren, die sich von innen aushöhlen, und durch Schauspieler, die mit ihren eigenen Projektionen interagieren, stellt es die Identität als erleuchtete Oberfläche der unbewussten Tiefe gegenüber.",
 ),
 'p2':(
  "La dramaturgia visual plantea el paso del exterior al interior como un acto de despertar psíquico.",
  "The visual dramaturgy frames the movement from exterior to interior as an act of psychic awakening.",
  "Die visuelle Dramaturgie fasst den Weg vom Äußeren zum Inneren als einen Akt psychischen Erwachens.",
 ),
 'orig_jung':(
  "«No se llega a la iluminación imaginando figuras de luz, sino haciendo consciente la oscuridad.»",
  "“One does not become enlightened by imagining figures of light, but by making the darkness conscious.”",
  "„Man wird nicht erleuchtet, indem man Lichtgestalten imaginiert, sondern indem man die Dunkelheit bewusst macht.“",
 ),
}


SRC={
 'ig':("Instagram @fernando_perez_molinari","https://www.instagram.com/fernando_perez_molinari/"),
 'cv':("CV del artista (2018)","CV of the artist (2018)","Lebenslauf des Künstlers (2018)"),
 'aib':("art-in-berlin.de · Galerie Wedding","https://www.art-in-berlin.de/ausstellungs-text.php?id=1545"),
 'dpp':("Diplomacia Pública Perú (2012)","http://diplomaciapublicaperu.blogspot.com/2012/11/esculturas-iluminadas-de-papel-y.html"),
 'ck':("charlottenburger-kiez.de (2011)","http://www.charlottenburger-kiez.de/vernissage-lichtfiguren-2011-11-03.aspx"),
 'bk15':("Blog Klausenerplatz-Kiez (2015)","https://blog.klausenerplatz-kiez.de/archive/2015/02/11/strahlende_geschichten_in_schl.html"),
 'dw':("Deutsche Welle · «Alemania con acento» (2012)","https://cielobajoberlin.blogspot.com/2012/02/fernando-perez-molinari-creador-de.html"),
 'wgf':("Wald Galerie Ferch","https://www.wald-galerie-ferch.de/fernando-perez-molinari/"),
 'lg':("Luise Grell · FoKo Walking-Act","https://www.luisegrell.de/kopie-von-more"),
 'laser':("f-mp.de · Berlin leuchtet 2015","https://www.f-mp.de/news/laserline-bringt-papier-zum-leuchten-seien-sie-dabei"),
 'muse':("MUS-E · Kurt-Tucholsky-Grundschule","https://www.mus-e.de/klassen/berlin/kurt-tucholsky-grundschule/"),
 'caritas':("Caritas Berlin · «Die Kinder geben einem so viel Freude zurück»","https://www.caritas-berlin.de/beratungundhilfe/berlin/hospizdienste/aktuelles/die-kinder-geben-einem-so-viel-freude-zurueck-4655e821-0495-4163-b1ec-3454c2594e87"),
 'bss':("Björn Schulz Stiftung · «Abtauchen! Sommerfest 2023»","https://www.bjoern-schulz-stiftung.de/ueber-uns/presse/pressemitteilungen/abtauchen-sommerfest-2023"),
 'bad':("Märkischer Zeitungsverlag / Oranienburger Generalanzeiger (13.09.2021)","https://zehdenicker-dorfjugend.blogspot.com/2021/09/tag-des-denkmals-in-badingen.html"),
 'inv12':("Invitación Galerie Wedding 2012 (documento del artista)","#docs"),
 'inv14':("Invitación Galerie Café Tirree 2014 (documento del artista)","#docs"),
 'fly14':("Flyer «Erscheinung», WerkStadt 2014 (documento del artista)","#docs"),
 'mail15':("Correo del artista (dic. 2015)","Artist's e-mail (Dec 2015)","E-Mail des Künstlers (Dez. 2015)"),
 'yt1':(("Documentación en vídeo 1 (YouTube)","Video documentation 1 (YouTube)","Videodokumentation 1 (YouTube)"),"https://www.youtube.com/watch?v=EsF7wbaxrYM"),
 'yt2':(("Documentación en vídeo 2 (YouTube)","Video documentation 2 (YouTube)","Videodokumentation 2 (YouTube)"),"https://www.youtube.com/watch?v=94uUALEegBc"),
 'cv22':("Biografía del artista (2022)","Artist's biography (2022)","Biografie des Künstlers (2022)"),
 'promo':("Archivo del artista (carpeta Promo)","Artist's archive (Promo folder)","Archiv des Künstlers (Ordner Promo)"),
 'prog':("Programa «Geschichten aus Licht» (archivo del artista)","Programme “Geschichten aus Licht” (artist's archive)","Programm „Geschichten aus Licht“ (Archiv des Künstlers)"),
 'objl':("Objektliste «Objekte des Lichts», Galerie Schwarz und Weiss, 20.04.2012 (archivo del artista)","Object list “Objekte des Lichts”, Galerie Schwarz und Weiss, 20 April 2012 (artist's archive)","Objektliste „Objekte des Lichts“, Galerie Schwarz und Weiss, 20.04.2012 (Archiv des Künstlers)"),
 'car24':("Flyer de talleres Cáritas, vacaciones de Pascua 2024 (archivo del artista)","Caritas Easter-holiday workshop flyer, 2024 (artist's archive)","Flyer der Caritas-Osterferienworkshops, 2024 (Archiv des Künstlers)"),
 'papo':("Guion «Papo und das Licht» (archivo del artista)","Script “Papo und das Licht” (artist's archive)","Skript „Papo und das Licht“ (Archiv des Künstlers)"),
 'rbb12':("rbb Theodor-Tipps, 24.06.2012 (archivo)","https://web.archive.org/web/20130622024208/http://www.rbb-online.de/theodor/archiv/theodor_vom_24_06/theodor_tipps.html"),
 'stmt26':("Texto del artista (WhatsApp, nov. 2026)","Artist's statement (WhatsApp, Nov 2026)","Statement des Künstlers (WhatsApp, Nov. 2026)"),
}


def ref(key):
    """a public reference as a link (used on the References page only)"""
    v=SRC[key]
    if len(v)==3 or v[1].startswith('#'): return None
    return f'<a href="{v[1]}" target="_blank" rel="noopener">{esc(tt(v[0]))} ↗</a>'

# ---------- layout
PAGES=[('index','Inicio','Home','Start'),('sobre','Biografía','Biography','Biografie'),('obras','Obras','Works','Werke'),('exposiciones','Exposiciones','Exhibitions','Ausstellungen'),('escena','Escena y talleres','Stage & workshops','Bühne & Workshops'),('prensa','Prensa','Press','Presse'),('contacto','Contacto','Contact','Kontakt')]
OG_DEFAULT='img/B5opCfgHKAB.jpg'
LOCALE={'es':'es_ES','en':'en_GB','de':'de_DE'}
LANGNAME={'es':'Español','en':'English','de':'Deutsch'}

def head_common(title, desc, path_by_lang, og_img, robots, canon):
    """path_by_lang: {'es':'/es/obras.html',...} or None"""
    og_abs=SITE_BASE+big(og_img) if og_img else ''
    alts=''
    if path_by_lang:
        for l in LANGS:
            alts+=f'<link rel="alternate" hreflang="{l}" href="{SITE_BASE}{path_by_lang[l]}">\n'
        xd=path_by_lang['en']
        alts+=f'<link rel="alternate" hreflang="x-default" href="{SITE_BASE}{xd}">\n'
    loc=LOCALE.get(LANG or 'es')
    altloc=''.join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">\n' for l in LANGS if l!=(LANG or 'es'))
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{NAME}">
<meta name="theme-color" content="#07060a">
<meta name="color-scheme" content="dark">
<meta name="robots" content="{robots}">
{f'<link rel="canonical" href="{canon}">' if canon else ''}
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
{f'<meta property="og:url" content="{canon}">' if canon else ''}
<meta property="og:image" content="{og_abs}">
<meta property="og:locale" content="{loc}">
{altloc}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_abs}">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png" sizes="180x180">
<link rel="preload" href="/assets/fonts/cormorant-garamond-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={VERSION}">'''

def lang_switch(path_by_lang):
    out=[]
    for l in ('de','en','es'):
        cur=' aria-current="true"' if l==LANG else ''
        out.append(f'<a href="{path_by_lang[l]}" hreflang="{l}" lang="{l}" data-k="{l}" title="{LANGNAME[l]}"{cur}>{l.upper()}</a>')
    lab=T('Idioma','Language','Sprache')
    return f'<nav class="lang" aria-label="{lab}">{"".join(out)}</nav>'

def layout(slug, title, body, desc, path_by_lang, og_img=None, nav_slug=None, noindex=False):
    """single-language page (LANG must be set)"""
    nav_slug=nav_slug or slug
    full_title=f'{title} — {NAME}' if slug!='index' else f'{NAME} — {T("Esculturas y títeres de luz","Sculptures and puppets of light","Skulpturen und Puppen aus Licht")}'
    canon=SITE_BASE+path_by_lang[LANG]
    robots='noindex,nofollow' if (noindex or PREVIEW) else 'index,follow'
    ld={'@context':'https://schema.org','@type':'Person','name':NAME,
        'jobTitle':T('Artista visual','Visual artist','Bildender Künstler'),
        'birthPlace':{'@type':'Place','name':'Lima, Peru'},
        'homeLocation':{'@type':'Place','name':'Berlin, Germany'},
        'sameAs':[INSTAGRAM],'url':SITE_BASE+u('index')}
    nav=''.join(f'<a href="{u(s)}"{" aria-current=page" if s==nav_slug else ""}>{T(a,b,c)}</a>' for s,a,b,c in PAGES)
    banner=f'<div class="preview-banner" role="note">{T("Vista previa · no indexada · formulario activo","Preview · not indexed · contact form on","Vorschau · nicht indexiert · Formular aktiv")}</div>' if PREVIEW else ''
    return f'''<!doctype html>
<html lang="{LANG}" class="{'has-banner' if PREVIEW else ''}">
<head>
<script>document.documentElement.classList.add('js')</script>
{head_common(full_title, desc, path_by_lang, og_img or OG_DEFAULT, robots, canon)}
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#contenido">{T("Saltar al contenido","Skip to content","Zum Inhalt springen")}</a>
{banner}
<header class="top">
<a class="brand" href="{u('index')}">Fernando <b>Pérez</b> Molinari</a>
<nav class="main" id="nav" aria-label="{T('Principal','Main','Hauptnavigation')}">{nav}</nav>
<div class="hdr-r">
{lang_switch(path_by_lang)}
<button type="button" class="burger" aria-label="{T('Menú','Menu','Menü')}" aria-controls="nav" aria-expanded="false">☰</button></div>
</header>
<main id="contenido" tabindex="-1">
{body}
</main>
{footer()}
{lightbox()}
<script src="/assets/js/config.js?v={VERSION}"></script>
<script src="/assets/js/main.js?v={VERSION}"></script>
</body>
</html>'''

def footer():
    status=''
    if PREVIEW:
        status=f'<div><h4>{T("Estado","Status","Status")}</h4><p class="small">{T("Vista previa: aún no es la publicación oficial. El sitio no está indexado. El formulario de contacto está activo.","Preview: this is not yet the official publication. The site is not indexed. The contact form is on.","Vorschau: noch nicht die offizielle Veröffentlichung. Die Website ist nicht indexiert. Das Kontaktformular ist aktiv.")}</p></div>'
    links=''.join(f'<li><a href="{u(s)}">{T(a,b,c)}</a></li>' for s,a,b,c in PAGES[1:])
    links+=f'<li><a href="{u("propuesta")}">{T("Propuesta artística","Artist statement","Künstlerisches Statement")}</a></li>'
    links+=f'<li><a href="{u("acompanar")}">{T("Acompañar con el arte","Art and Companionship","Kunst als Begleitung")}</a></li>'
    links+=f'<li><a href="{u("archivo")}">{T("Archivo de imágenes","Image archive","Bildarchiv")}</a></li>'
    links+=f'<li><a href="{u("fuentes")}">{T("Referencias","References","Referenzen")}</a></li><li><a href="{u("impressum")}">Impressum · {T("Privacidad","Privacy","Datenschutz")}</a></li>'
    return f'''<footer>
<div class="wrap">
<div class="cols">
<div><h4>{NAME}</h4><p>{T("Artista visual · esculturas y títeres de luz · Berlín","Visual artist · sculptures and puppets of light · Berlin","Bildender Künstler · Skulpturen und Puppen aus Licht · Berlin")}</p>
<p class="small"><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @fernando_perez_molinari</a></p></div>
<div><h4>{T("Mapa","Map","Seiten")}</h4><ul class="clean">{links}</ul></div>
{status}
</div>
<p class="small">© {NAME}. {T("Fotografías: © sus autores.","Photographs: © their authors.","Fotografien: © bei den Urheber*innen.")}</p>
</div>
</footer>'''

def lightbox():
    return f'''<dialog class="lb" aria-label="{T('Imagen ampliada','Enlarged image','Vergrößertes Bild')}">
<button type="button" class="x" aria-label="{T('Cerrar','Close','Schließen')}">×</button>
<button type="button" class="p" aria-label="{T('Imagen anterior','Previous image','Vorheriges Bild')}">‹</button>
<figure><img alt=""><figcaption class="cap"></figcaption></figure>
<button type="button" class="n" aria-label="{T('Imagen siguiente','Next image','Nächstes Bild')}">›</button>
</dialog>'''

def head(eyebrow, h1, lead=''):
    return f'<div class="pagehead"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h1 class="ph1">{h1}</h1>{("<p class=lead>"+lead+"</p>") if lead else ""}</div></div>'
