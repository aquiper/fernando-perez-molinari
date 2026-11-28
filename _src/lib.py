# -*- coding: utf-8 -*-
import html, json, re, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME="Fernando Pérez Molinari"

def T(es,en,de):
    return f'<span data-l="es">{es}</span><span data-l="en">{en}</span><span data-l="de">{de}</span>'
def TB(es,en,de):
    """block-level trilingual (inner html may contain <p>, <ul>…)"""
    return f'<div class="blk"><div data-l="es">{es}</div><div data-l="en">{en}</div><div data-l="de">{de}</div></div>'
def P(es,en,de,cls=''):
    c=f' class="{cls}"' if cls else ''
    return f'<p{c}>{T(es,en,de)}</p>'

DRAFT=f'<span class="draft">{T("borrador · por confirmar","draft · to be confirmed","Entwurf · zu bestätigen")}</span>'
TOCONF=f'<span class="draft">{T("por confirmar","to be confirmed","zu bestätigen")}</span>'

# Artist's statement. English is Fernando's original wording (WhatsApp, Nov 2026).
# DE/ES are our translations, marked as such. The WhatsApp message was truncated
# at the Jung quotation ("but by makin…"); the usual wording, attributed to
# C.G. Jung, is completed here. Any text after the quotation was not received.
# No emoji appeared in the forwarded text; none is added.
STMT={
 'note':(
  "Versión desarrollada a petición de Fernando (nota de voz, noviembre de 2026), a partir de su texto breve y de palabras suyas ya documentadas (programa «Geschichten aus Licht» y Deutsche Welle, 2012). El inglés es el texto de trabajo principal; el alemán y el español están escritos de forma propia, no como traducción literal. Su texto breve se conserva debajo, para comparar.",
  "A developed version written at Fernando’s request (voice note, November 2026), from his short text and from wording of his already on record (the programme “Geschichten aus Licht” and Deutsche Welle, 2012). English is the working primary text; German and Spanish were written natively, not as literal translations. His short text is kept below, for comparison.",
  "Eine vertiefte Fassung auf Bitte Fernandos (Sprachnachricht, November 2026), ausgehend von seinem kurzen Text und von bereits dokumentierten eigenen Worten (Programm „Geschichten aus Licht“ und Deutsche Welle, 2012). Das Englische ist der arbeitende Haupttext; Deutsch und Spanisch sind eigenständig formuliert, keine wörtliche Übersetzung. Sein kurzer Wortlaut steht darunter, zum Vergleich.",
 ),
 'd1':(
  "El proyecto escénico explora la relación entre la luz, la sombra y el autoconocimiento, inspirado en la psicología analítica. Las figuras son esculturas de papel y alambre, ahuecadas desde dentro, para que la luz pueda habitarlas. Para Noktiluca —el ser que brilla en el mar— elaborar esculturas de luz significa crear un mundo. Un mundo en el que sus habitantes sintetizan el juego de la luz y de la claridad, la forma y el color, el ritmo, la armonía y el movimiento. El color es nuestra huella personal, nuestra firma.",
  "The stage project explores the relationship between light, shadow, and self-knowledge, inspired by analytical psychology. The figures are sculptures of paper and wire, hollowed from within, so that light can inhabit them. For Noktiluca — the sea creature that shines — to elaborate sculptures of light is to make a world: a world whose inhabitants synthesise the play of light and brightness, form and colour, rhythm, harmony and movement. Colour is our personal fingerprint, our signature.",
  "Das Bühnenprojekt erkundet die Beziehung zwischen Licht, Schatten und Selbsterkenntnis, inspiriert von der analytischen Psychologie. Die Figuren sind Skulpturen aus Papier und Draht, von innen ausgehöhlt, damit Licht in ihnen wohnen kann. Für Noktiluca — das Meeresleuchttierchen — bedeutet die Ausarbeitung von Lichtskulpturen die Herstellung einer Welt. Eine Welt, in der ihre Bewohner das Spiel des Lichts und der Helligkeit, die Form und die Farbe, den Rhythmus, die Harmonie und die Bewegung synthetisieren. Die Farbe ist unser persönlicher Fingerabdruck, unsere Unterschrift.",
 ),
 'd2':(
  "En escena, estas figuras luminosas se encuentran con actores que interactúan con sus propias proyecciones. La obra cuestiona la identidad como superficie iluminada frente a la profundidad inconsciente. La dramaturgia visual plantea el paso del exterior al interior como un acto de despertar psíquico. Lo que se ve es la superficie iluminada; el camino de la obra es el paso hacia dentro, allí donde se encuentran la sombra y el autoconocimiento.",
  "On stage, these luminous figures meet actors who interact with their own projections. The work questions identity as an illuminated surface versus unconscious depth. The visual dramaturgy frames the movement from exterior to interior as an act of psychic awakening. What can be seen is the lit surface; the path of the work is the passage inward, where shadow and self-knowledge meet.",
  "Auf der Bühne begegnen diese leuchtenden Figuren Schauspielern, die mit ihren eigenen Projektionen interagieren. Die Arbeit stellt die Identität als erleuchtete Oberfläche der unbewussten Tiefe gegenüber. Die visuelle Dramaturgie fasst den Weg vom Äußeren zum Inneren als einen Akt psychischen Erwachens. Sichtbar ist die erleuchtete Oberfläche; der Weg der Arbeit ist der Gang nach innen, dort wo Schatten und Selbsterkenntnis einander begegnen.",
 ),
 'd3':(
  "Son Geschichten aus Licht, historias de luz, de Lima a Berlín. Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento. Las figuras no sustituyen la oscuridad: le piden que se haga consciente.",
  "These are Geschichten aus Licht, stories of light, from Lima to Berlin. I try to play with the light that ordinary people carry inside, because light is movement. The figures do not replace the darkness; they ask it to become conscious.",
  "Es sind Geschichten aus Licht, getragen von Lima nach Berlin. Ich versuche, mit dem Licht zu spielen, das ganz normale Menschen in sich tragen, denn Licht ist Bewegung. Die Figuren ersetzen die Dunkelheit nicht; sie bitten sie, bewusst zu werden.",
 ),
 'jung':(
  "«No se llega a la iluminación imaginando figuras de luz, sino haciendo consciente la oscuridad.»",
  "“One does not become enlightened by imagining figures of light, but by making the darkness conscious.”",
  "„Man wird nicht erleuchtet, indem man Lichtgestalten imaginiert, sondern indem man die Dunkelheit bewusst macht.“",
 ),
 'jung_attr':'C.G. Jung',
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
 'cut':(
  "El mensaje de WhatsApp se cortó en la cita de Jung («but by makin…»). Completamos aquí la formulación habitual, atribuida a C.G. Jung. Si hay un texto suyo después de la cita, todavía no está incluido.",
  "The WhatsApp message was cut off in the Jung quotation (“but by makin…”). The usual wording, attributed to C.G. Jung, is completed here. If there is text of his after the quotation, it is not yet included.",
  "Die WhatsApp-Nachricht brach im Jung-Zitat ab („but by makin…“). Die übliche Formulierung, C.G. Jung zugeschrieben, ist hier ergänzt. Falls nach dem Zitat ein eigener Text folgt, ist er noch nicht enthalten.",
 ),
}

def conf(level):
    lab={'hi':T('fuente sólida','solid source','belastbare Quelle'),'mid':T('una fuente / autodeclarado','single source / self-reported','eine Quelle / Selbstangabe'),'lo':T('por confirmar','to be confirmed','zu bestätigen')}[level]
    return f'<span class="conf {level}">{lab}</span>'

# ---------- sources ----------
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
 'bad':("Märkischer Zeitungsverlag / Oranienburger Generalanzeiger (13.09.2021)","https://zehdenicker-dorfjugend.blogspot.com/2021/09/tag-des-denkmals-in-badingen.html"),
 'imdb':("IMDb · ","https://www.imdb.com/title/tt28622893"),
 'imdbc':("IMDb · reparto completo","https://www.imdb.com/es-es/title/tt28622893/fullcredits/"),
 'cinecom':("cine.com · reparto","https://www.cine.com/pelicula//reparto"),
 'ssiff':("Festival de San Sebastián 2023 · ","https://sansebastianfestival.com/2023/secciones_y_peliculas/zabaltegi_tabakalera/7/713214/es"),
 'sitges':("Sitges Film Festival 2023 · ","https://sitgesfilmfestival.com/es/film/2023/"),
 'lbx':("Letterboxd · ","https://letterboxd.com/film//"),
 'numax':("NUMAX · ","https://www.numax.org/cine/ficha/?locale=es"),
 'playmax':("PlayMax · Fernando Pérez Molinari","https://playmax.mx/fernando-perez-molinari-p2334050"),
 'inv12':("Invitación Galerie Wedding 2012 (documento del artista)","#docs"),
 'inv14':("Invitación Galerie Café Tirree 2014 (documento del artista)","#docs"),
 'fly14':("Flyer «Erscheinung», WerkStadt 2014 (documento del artista)","#docs"),
 'mail15':("Correo del artista (dic. 2015)","Artist's e-mail (Dec 2015)","E-Mail des Künstlers (Dez. 2015)"),
 'yt1':("Videodocumentación 1 (YouTube, del CV)","https://www.youtube.com/watch?v=EsF7wbaxrYM"),
 'yt2':("Videodocumentación 2 (YouTube, del CV)","https://www.youtube.com/watch?v=94uUALEegBc"),
 'cv22':("Biografía del artista (2022)","Artist's biography (2022)","Biografie des Künstlers (2022)"),
 'promo':("Archivo del artista (carpeta Promo)","Artist's archive (Promo folder)","Archiv des Künstlers (Ordner Promo)"),
 'prog':("Programa «Geschichten aus Licht» (archivo del artista)","Programme “Geschichten aus Licht” (artist's archive)","Programm „Geschichten aus Licht“ (Archiv des Künstlers)"),
 'objl':("Objektliste «Objekte des Lichts», Galerie Schwarz und Weiss, 20.04.2012 (archivo del artista)","Object list “Objekte des Lichts”, Galerie Schwarz und Weiss, 20 April 2012 (artist's archive)","Objektliste „Objekte des Lichts“, Galerie Schwarz und Weiss, 20.04.2012 (Archiv des Künstlers)"),
 'car24':("Flyer de talleres Cáritas, vacaciones de Pascua 2024 (archivo del artista)","Caritas Easter-holiday workshop flyer, 2024 (artist's archive)","Flyer der Caritas-Osterferienworkshops, 2024 (Archiv des Künstlers)"),
 'papo':("Guion «Papo und das Licht» (archivo del artista)","Script “Papo und das Licht” (artist's archive)","Skript „Papo und das Licht“ (Archiv des Künstlers)"),
 'rbb12':("rbb Theodor-Tipps, 24.06.2012 (archivo)","https://web.archive.org/web/20130622024208/http://www.rbb-online.de/theodor/archiv/theodor_vom_24_06/theodor_tipps.html"),
 'stmt26':("Texto del artista (WhatsApp, nov. 2026)","Artist's statement (WhatsApp, Nov 2026)","Statement des Künstlers (WhatsApp, Nov. 2026)"),
}

def src(*keys, prefix=True, rel=''):
    out=[]
    for k in keys:
        v=SRC[k]
        if len(v)==3:   # plain text (private doc)
            out.append(T(*v))
        else:
            u=v[1]
            if u.startswith('#'): u=rel+'exposiciones.html'+u
            out.append(f'<a href="{u}" target="_blank" rel="noopener">{html.escape(v[0])}</a>')
    lab=T('Fuente','Source','Quelle')
    return f'<span class="src">{lab}: '+' · '.join(out)+'</span>'

# ---------- layout ----------
# Public URL once GitHub Pages is enabled. Leave empty while this is a private draft.
SITE_BASE=''  # e.g. 'https://aquiper.github.io/fernando-perez-molinari'
ROBOTS='noindex,nofollow'  # change to 'index,follow' when going live
OG_DEFAULT='assets/img/B5opCfgHKAB.jpg'
PAGES=[('index','Inicio','Home','Start'),('sobre','Biografía','Biography','Biografie'),('obras','Obras','Works','Werke'),('exposiciones','Exposiciones','Exhibitions','Ausstellungen'),('escena','Escena & pantalla','Stage & screen','Bühne & Film'),('prensa','Prensa & red','Press & web','Presse & Web'),('contacto','Contacto','Contact','Kontakt')]
def layout(slug, titles, body, desc, og_img=None, extra_head='', hero=False):
    es,en,de=titles
    if isinstance(desc,str):
        desc=(desc,desc,desc)
    des,den,dde=desc
    og_img=og_img or OG_DEFAULT
    page=f'{slug}.html'
    canon=(SITE_BASE.rstrip('/')+'/'+page) if SITE_BASE else ''
    og_abs=(SITE_BASE.rstrip('/')+'/'+og_img) if SITE_BASE else og_img
    loc_map={'es':'es_ES','en':'en_US','de':'de_DE'}
    alt_locales=''.join(f'<meta property="og:locale:alternate" content="{v}">\n' for k,v in loc_map.items())
    canon_tag=f'<link rel="canonical" href="{canon}">\n<meta property="og:url" content="{canon}">\n' if canon else ''
    ld={
        '@context':'https://schema.org',
        '@type':'Person',
        'name':NAME,
        'alternateName':'Noktiluca',
        'jobTitle':'Visual artist · light sculptures and figure theatre',
        'description':den,
        'birthPlace':{'@type':'Place','name':'Lima, Peru'},
        'homeLocation':{'@type':'Place','name':'Berlin, Germany'},
        'sameAs':['https://www.instagram.com/fernando_perez_molinari/'],
    }
    if SITE_BASE:
        ld['url']=SITE_BASE.rstrip('/')+'/'
        ld['image']=og_abs
    nav=''.join(f'<a href="{s}.html"{" aria-current=page" if s==slug else ""}>{T(a,b,c)}</a>' for s,a,b,c in PAGES)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>try{{var l=localStorage.getItem('fpm-lang')||(navigator.language||'en').slice(0,2).toLowerCase();l=['es','en','de'].indexOf(l)<0?'en':l;document.documentElement.setAttribute('data-lang',l);document.documentElement.setAttribute('lang',l)}}catch(e){{}}</script>
<title>{es} — {NAME}</title>
<meta name="description" content="{html.escape(des)}">
<meta name="author" content="{NAME}">
<meta name="theme-color" content="#07060a">
<meta name="color-scheme" content="dark">
<meta name="robots" content="{ROBOTS}"><!-- BORRADOR: en lib.py, ROBOTS='index,follow' al publicar -->
{canon_tag}<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{es} — {NAME}">
<meta property="og:description" content="{html.escape(des)}">
<meta property="og:image" content="{og_abs}">
<meta property="og:locale" content="es_ES">
{alt_locales}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{es} — {NAME}">
<meta name="twitter:description" content="{html.escape(des)}">
<meta name="twitter:image" content="{og_abs}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png" sizes="180x180">
<link rel="preload" href="assets/fonts/cormorant-garamond-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{extra_head}
</head>
<body data-tes="{html.escape(es+' — '+NAME)}" data-ten="{html.escape(en+' — '+NAME)}" data-tde="{html.escape(de+' — '+NAME)}" data-des="{html.escape(des)}" data-den="{html.escape(den)}" data-dde="{html.escape(dde)}">
<a class="skip" href="#contenido">{T("Saltar al contenido","Skip to content","Zum Inhalt springen")}</a>
<header class="top">
<a class="brand" href="index.html" aria-label="{NAME}">Fernando <b>Pérez</b> Molinari</a>
<nav class="main" id="nav">{nav}</nav>
<div style="display:flex;align-items:center;gap:6px">
<div class="lang" role="group" aria-label="Language / Idioma / Sprache"><button type="button" data-k="de" aria-pressed="false" lang="de" title="Deutsch">DE</button><button type="button" data-k="en" aria-pressed="false" lang="en" title="English">EN</button><button type="button" data-k="es" aria-pressed="true" lang="es" title="Español">ES</button></div>
<button type="button" class="burger" aria-label="Menu" aria-controls="nav" aria-expanded="false" data-al-es="Menú" data-al-en="Menu" data-al-de="Menü">☰</button></div>
</header>
<main id="contenido">
{body}
</main>
<footer>
<div class="wrap">
<div class="cols">
<div><h4>{NAME}</h4><p>{T("Artista visual · esculturas y títeres de luz · Berlín","Visual artist · sculptures and puppets of light · Berlin","Bildender Künstler · Skulpturen und Puppen aus Licht · Berlin")}</p>
<p class="small"><a href="https://www.instagram.com/fernando_perez_molinari/" target="_blank" rel="noopener">Instagram @fernando_perez_molinari</a></p></div>
<div><h4>{T("Mapa","Map","Seiten")}</h4><ul class="clean">{''.join(f'<li><a href="{s}.html">{T(a,b,c)}</a></li>' for s,a,b,c in PAGES[1:])}<li><a href="fuentes.html">{T("Fuentes y verificación","Sources & verification","Quellen & Verifizierung")}</a></li><li><a href="impressum.html">Impressum · {T("Privacidad","Privacy","Datenschutz")}</a></li></ul></div>
<div><h4>{T("Estado","Status","Status")}</h4><p class="small">{DRAFT} {T("Sitio en borrador: el contenido proviene de fuentes públicas, de las biografías del artista (2018 y 2022), de su archivo Promo y de su Instagram; lo marcado «por confirmar» debe ser aprobado por Fernando antes de publicar. No se ha publicado nada.","Draft site: content comes from public sources, the artist's biographies (2018 and 2022), his Promo archive and his Instagram; anything marked “to be confirmed” must be approved by Fernando before publishing. Nothing has been published.","Entwurf: Die Inhalte stammen aus öffentlichen Quellen, den Biografien des Künstlers (2018 und 2022), seinem Promo-Archiv und seinem Instagram; alles als „zu bestätigen“ Markierte muss Fernando vor der Veröffentlichung freigeben. Nichts wurde veröffentlicht.")}</p></div>
</div>
<p class="small">© {NAME}. {T("Algunos créditos fotográficos ya constan (p. ej. Ronald Spratte, Bert Herden); el resto pertenece a sus autores y queda por confirmar.","Some photograph credits are already recorded (e.g. Ronald Spratte, Bert Herden); the rest belong to their authors and remain to be confirmed.","Einige Bildnachweise stehen bereits fest (z. B. Ronald Spratte, Bert Herden); die übrigen gehören ihren Urheber*innen und bleiben zu bestätigen.")}</p>
</div>
</footer>
<div class="lb" role="dialog" aria-modal="true" aria-hidden="true" aria-label="Lightbox"><button type="button" class="x" aria-label="Cerrar" data-al-es="Cerrar" data-al-en="Close" data-al-de="Schließen">×</button><button type="button" class="p" aria-label="Anterior" data-al-es="Anterior" data-al-en="Previous" data-al-de="Zurück">‹</button><img alt=""><div class="cap"></div><button type="button" class="n" aria-label="Siguiente" data-al-es="Siguiente" data-al-en="Next" data-al-de="Weiter">›</button></div>
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js"></script>
</body>
</html>'''
