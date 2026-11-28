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
PAGES=[('index','Inicio','Home','Start'),('sobre','Biografía','Biography','Biografie'),('obras','Obras','Works','Werke'),('exposiciones','Exposiciones','Exhibitions','Ausstellungen'),('escena','Escena & pantalla','Stage & screen','Bühne & Film'),('prensa','Prensa & red','Press & web','Presse & Web'),('contacto','Contacto','Contact','Kontakt')]
def layout(slug, titles, body, desc, og_img='assets/img/B5opCfgHKAB.jpg', extra_head='', hero=False):
    es,en,de=titles
    nav=''.join(f'<a href="{s}.html"{" aria-current=page" if s==slug else ""}>{T(a,b,c)}</a>' for s,a,b,c in PAGES)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>try{{var l=localStorage.getItem('fpm-lang')||(navigator.language||'en').slice(0,2).toLowerCase();document.documentElement.setAttribute('data-lang',['es','en','de'].indexOf(l)<0?'en':l)}}catch(e){{}}</script>
<title>{es} — {NAME}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#07060a">
<meta property="og:title" content="{NAME}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og_img}">
<meta name="robots" content="noindex,nofollow"><!-- BORRADOR: quitar al publicar / remove when going live -->
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2307060a'/%3E%3Ccircle cx='16' cy='16' r='7' fill='%23f2b45a'/%3E%3C/svg%3E">
<link rel="preload" href="assets/fonts/cormorant-garamond-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
{extra_head}
</head>
<body data-tes="{es} — {NAME}" data-ten="{en} — {NAME}" data-tde="{de} — {NAME}">
<header class="top">
<a class="brand" href="index.html" aria-label="{NAME}">Fernando <b>Pérez</b> Molinari</a>
<nav class="main" id="nav">{nav}</nav>
<div style="display:flex;align-items:center;gap:6px">
<div class="lang" role="group" aria-label="Language / Idioma / Sprache"><button data-k="de" aria-pressed="false" lang="de" title="Deutsch">DE</button><button data-k="en" aria-pressed="false" lang="en" title="English">EN</button><button data-k="es" aria-pressed="true" lang="es" title="Español">ES</button></div>
<button class="burger" aria-label="Menu">☰</button></div>
</header>
<main>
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
<p class="small">© {NAME}. {T("Las imágenes pertenecen a sus autores; créditos por confirmar.","Images belong to their authors; credits to be confirmed.","Bilder gehören ihren Urheber*innen; Credits zu bestätigen.")}</p>
</div>
</footer>
<div class="lb" role="dialog" aria-modal="true"><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><img alt=""><div class="cap"></div><button class="n" aria-label="Next">›</button></div>
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js"></script>
</body>
</html>'''
