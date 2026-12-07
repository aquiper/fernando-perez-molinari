import re
# -*- coding: utf-8 -*-
from lib import *
from gallery import *
from content import *
import html as H

# ------------------------------------------------------------------ works helpers
def wimg_rel(spec):
    kind,ident,_,_=spec
    return ig_rel(ident) if kind=='ig' else f'img/p/{ident}.jpg'
def wimg_credit(spec):
    kind,ident,_,cr=spec
    if cr: return cr
    if kind=='ig' and ident in BYN: return BYN[ident]['credit']
    return None
def wcap(w, spec):
    cap=spec[2]
    t=title_html(w)
    extra=f' <span>{tt(cap)}</span>' if cap else ''
    return f'<b>{t}</b>{extra}<span>{photo_credit(wimg_credit(spec))}</span>'
def walt(w, k=0):
    if k==0 and w.get('alt'): return f'{title_plain(w)}: {tt(w["alt"])}'
    cap=w['imgs'][k][2]
    return f'{title_plain(w)}{" — "+strip_tags(tt(cap)) if cap else ""} — {NAME}'

def work_tile(w, sizes='(max-width:700px) 92vw, (max-width:1100px) 45vw, 360px', h='h3'):
    """card for grids: image + title both open the work page"""
    lead=w['imgs'][0]
    return f'''<article class="wcard">
<a class="wimg" href="{wu(w['slug'])}" tabindex="-1" aria-hidden="true">{img(wimg_rel(lead), walt(w), sizes)}</a>
<{h} class="wt"><a href="{wu(w['slug'])}">{title_html(w)}</a></{h}>
</article>'''

def enlarge_btn(w, k, label=None):
    spec=w['imgs'][k]
    lab=label or T('Ampliar foto','Enlarge photo','Foto vergrößern')
    return f'<button type="button" class="enl" data-lb data-src="{big(wimg_rel(spec))}" data-alt="{esc(walt(w,k))}" data-cap="{esc(wcap(w,spec))}">⤢ {lab}<span class="sr"> — {esc(title_plain(w))}{(" "+str(k+1)) if k else ""}</span></button>'

def video_block(v, title_attr=''):
    poster=big(v['poster'])
    lab=tt(v['label'])
    vid='vd-'+re.sub(r'[^a-z0-9]+','-',v['src'].rsplit('/',1)[-1].lower()).strip('-')
    return f'''<figure class="vwrap"><video controls preload="none" playsinline poster="{poster}" aria-label="{esc(strip_tags(lab))}" aria-describedby="{vid}"><source src="{v['src']}" type="video/mp4"></video>
<figcaption class="small mute" id="{vid}">{lab}. {tt(v['desc'])}</figcaption></figure>'''

# ------------------------------------------------------------------ HOME
HERO_LEAD=("Fernando Pérez Molinari es un artista visual limeño radicado en Berlín. Con papel y alambre crea esculturas y títeres de luz para exposiciones y espectáculos.",
           "Fernando Pérez Molinari is a visual artist from Lima based in Berlin. He makes sculptures and puppets of light from paper and wire, for galleries and the stage.",
           "Fernando Pérez Molinari ist bildender Künstler aus Lima und lebt in Berlin. Aus Papier und Draht schafft er Lichtskulpturen und Figuren für Ausstellungen und die Bühne.")

def home():
    hero=BYSLUG['horse-of-light']
    cards=''.join(work_tile(w) for w in FEATURED)
    eluno=BYSLUG['el-uno']
    return f'''
<section class="hero">
 <div class="bg">{img('img/B5opCfgHKAB.jpg', 'Horse of light: '+tt(hero['alt']), '(max-width:900px) 92vw, 55vw', eager=True)}</div>
 <div class="wrap">
  <div class="eyebrow">{T("Lima · Berlín","Lima · Berlin","Lima · Berlin")}</div>
  <h1>Fernando<br><span>Pérez</span> Molinari</h1>
  <p class="lead">{T(*HERO_LEAD)}</p>
  <p class="cta"><a class="btn" href="{u('obras')}">{T("Ver las obras","See the works","Werke ansehen")}</a>
  <a class="btn ghost" href="{u('contacto')}">{T("Contacto","Contact","Kontakt")}</a></p>
 </div>
 <p class="credit">{T("Obra","Work","Werk")}: <a href="{wu('horse-of-light')}">{title_html(hero)}</a> · {T("Foto","Photo","Foto")}: Bert Herden (BERTinBERLIN.de)</p>
</section>

<section class="tight" aria-labelledby="h-sel"><div class="wrap">
 <div class="eyebrow">{T("Obras seleccionadas","Selected works","Ausgewählte Werke")}</div>
 <h2 id="h-sel" class="sr">{T("Obras seleccionadas","Selected works","Ausgewählte Werke")}</h2>
 <div class="wgrid">{cards}</div>
 <p class="more"><a class="btn" href="{u('obras')}">{T("Todas las obras","All works","Alle Werke")} →</a></p>
</div></section>

<section class="band" aria-labelledby="h-mov"><div class="wrap split">
 <div>
  <div class="eyebrow">{T("En movimiento","In motion","In Bewegung")}</div>
  <h2 id="h-mov"><a href="{wu('el-uno')}">{title_html(eluno)}</a></h2>
  <p>{T("Las figuras de Fernando no solo se exponen: también actúan. El Uno es un personaje recurrente de sus historias de luz.","Fernando’s figures are not only exhibited; they also perform. El Uno is a recurring character in his stories of light.","Fernandos Figuren werden nicht nur ausgestellt, sie treten auch auf. El Uno ist eine wiederkehrende Figur seiner Geschichten aus Licht.")}</p>
  <p><a href="{wu('el-uno')}">{T("Ver la obra","View the work","Zum Werk")} →</a> · <a href="{u('escena')}">{T("Escena y talleres","Stage & workshops","Bühne & Workshops")} →</a></p>
 </div>
 <div>{video_block(eluno['video'])}</div>
</div></section>

<section aria-labelledby="h-st"><div class="narrow">
 <div class="eyebrow">{T("Propuesta artística","Artist statement","Künstlerisches Statement")}</div>
 <h2 id="h-st" class="h-st">{T("Sombra y luz","Shadow and light","Schatten und Licht")}</h2>
 {P(*STMT['d1'])}
 <blockquote>{T(*STMT['jung'])}<cite>{STMT['jung_attr']}</cite></blockquote>
 <p><a href="{u('propuesta')}">{T("Leer la propuesta completa","Read the full statement","Das ganze Statement lesen")} →</a></p>
</div></section>

<section class="band center" aria-labelledby="h-ct"><div class="wrap">
 <div class="eyebrow">{T("Contacto","Contact","Kontakt")}</div>
 <h2 id="h-ct">{T("¿Una obra, una exposición, un taller?","An artwork, an exhibition, a workshop?","Ein Werk, eine Ausstellung, ein Workshop?")}</h2>
 <p>{T("Escríbale a Fernando por Instagram.","Write to Fernando on Instagram.","Schreiben Sie Fernando auf Instagram.")}</p>
 <p><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @fernando_perez_molinari ↗</a>
 <a class="btn ghost" href="{u('contacto')}">{T("Contacto","Contact","Kontakt")}</a></p>
</div></section>'''

# ------------------------------------------------------------------ WORK PAGE
def work_page(w):
    lead=w['imgs'][0]
    rest=w['imgs'][1:]
    meta=''
    if w['alias']:
        meta+=f'<dt>{T("También titulada","Also titled","Auch betitelt")}</dt><dd>{H.escape(w["alias"])}</dd>'
    for lab,val in w['meta']:
        meta+=f'<dt>{tt(lab)}</dt><dd>{tt(val)}</dd>'
    cr=photo_credit(wimg_credit(lead))
    meta+=f'<dt>{T("Fotografía","Photograph","Fotografie")}</dt><dd>{cr.replace(T("Foto: ","Photo: ","Foto: "),"")}</dd>'
    desc=P(*w['desc']) if w['desc'] else ''
    more=''
    if rest:
        figs=''
        for k,spec in enumerate(rest,1):
            cap=tt(spec[2]) if spec[2] else ''
            figs+=f'''<figure>{img(wimg_rel(spec), walt(w,k), '(max-width:700px) 92vw, 40vw')}
<figcaption>{cap+" · " if cap else ""}{photo_credit(wimg_credit(spec))} {enlarge_btn(w,k,T("Ampliar","Enlarge","Vergrößern"))}</figcaption></figure>'''
        more=f'<h2 class="h4">{T("Más fotografías","More photographs","Weitere Fotografien")}</h2><div class="wmore" data-lbgroup>{figs}</div>'
    vid=f'<h2 class="h4">{T("En movimiento","In motion","In Bewegung")}</h2>{video_block(w["video"])}' if w['video'] else ''
    lead_cap=f'{tt(lead[2])} · ' if lead[2] else ''
    idx=[x['slug'] for x in WORKS].index(w['slug'])
    prv=WORKS[idx-1]; nxt=WORKS[(idx+1)%len(WORKS)]
    return f'''
<article class="workpage" id="{w['slug']}">
<div class="wrap">
 <p class="crumb"><a href="{u('obras')}">{T("Obras","Works","Werke")}</a> / <a href="{u('obras')}#{w['slug']}">{T("en la lista","in the list","in der Liste")}</a></p>
 <div class="wp" data-lbgroup>
  <figure class="wp-lead">{img(wimg_rel(lead), walt(w), '(max-width:900px) 92vw, 58vw', eager=True)}
   <figcaption>{lead_cap}{cr} {enlarge_btn(w,0)}</figcaption></figure>
  <div class="wp-tx">
   <div class="eyebrow">{T("Obra","Work","Werk")}</div>
   <h1 class="wt1">{title_html(w)}</h1>
   {desc}
   <dl class="d">{meta}</dl>
   <p class="actions"><a class="btn" href="{ask('obra', w['title'])}">{T("Consultar por esta obra","Ask about this work","Zu diesem Werk anfragen")}</a></p>
   <p class="small mute"><a href="{wu(w['slug'])}" class="permalink">{SITE_BASE}{wu(w['slug'])}</a></p>
  </div>
 </div>
 {vid}
 {more}
 <nav class="pn" aria-label="{T('Otras obras','Other works','Weitere Werke')}"><a href="{wu(prv['slug'])}">← {title_html(prv)}</a><a href="{wu(nxt['slug'])}">{title_html(nxt)} →</a></nav>
</div>
</article>'''

def work_title_short(w):
    """Page-language title without the original-title parenthetical (for <title> and schema)."""
    return title_tr(w) or w['title']

def _trim_meta(text, limit=155):
    text=' '.join(text.split())
    if len(text)<=limit: return text
    cut=text[:limit]
    for sep, extra, min_len in (('. ', 1, 80), ('; ', 0, 50), (', ', 0, 50), (' ', 0, 40)):
        i=cut.rfind(sep)
        if i>=min_len:
            return cut[:i+extra].strip()
    return cut.rstrip()

def work_desc(w):
    name=work_title_short(w)
    d=strip_tags(tt(w['desc'])) if w['desc'] else ''
    by=T(f'{name}, obra de {NAME}.', f'{name}, a work by {NAME}.', f'{name}, ein Werk von {NAME}.')
    if d and d[0].islower():
        d=d[0].upper()+d[1:]
    text=(by+' '+d).strip() if d else by
    if len(text)<80:
        text=text.rstrip('.')+T(', artista visual en Berlín.',', visual artist in Berlin.',', bildender Künstler in Berlin.')
    return _trim_meta(text, 155)

def work_schema(w):
    """VisualArtwork JSON-LD using only facts already on the work page."""
    name=work_title_short(w)
    canon=SITE_BASE+wu(w['slug'])
    path,wpx,hpx=og_info(wimg_rel(w['imgs'][0]))
    img=path if path.startswith('http') else SITE_BASE+path
    art={
        '@type':'VisualArtwork',
        '@id':canon+'#artwork',
        'name':name,
        'creator':{'@id':PERSON_ID},
        'url':canon,
        'image':img,
    }
    if name!=w['title']:
        art['alternateName']=w['title']
    elif w.get('alias'):
        art['alternateName']=w['alias']
    if w.get('desc'):
        art['description']=strip_tags(tt(w['desc']))
    for lab,val in (w.get('meta') or []):
        key=lab[1] if isinstance(lab,(tuple,list)) and len(lab)>1 else lab
        v=tt(val) if isinstance(val,(tuple,list)) else val
        if key=='Year':
            art['dateCreated']=str(v)
        elif key=='Material':
            art['artMedium']=v
    return art

# ------------------------------------------------------------------ STATEMENT
def propuesta():
    words=f'''
 <h2 class="h4" style="margin-top:64px">{T("En sus palabras","In his words","In seinen Worten")}</h2>
 <blockquote class="sm">{T("Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento.","I try to play with the light that ordinary people carry inside them, because light is movement.","Ich versuche, mit dem Licht zu spielen, das ganz normale Menschen in sich tragen, denn Licht ist Bewegung.")}
 <cite>Deutsche Welle, «Alemania con acento», 2012{T(""," (translated from Spanish)"," (aus dem Spanischen)")}</cite></blockquote>
 <blockquote class="sm">{T("Elaborar esculturas de luz significa crear un mundo. Un mundo en el que sus habitantes sintetizan el juego de la luz y de la claridad, la forma y el color, el ritmo, la armonía y el movimiento.","To work out sculptures of light is to make a world. A world in which its inhabitants synthesise the play of light and brightness, form and colour, rhythm, harmony and movement.","Die Ausarbeitung von Lichtskulpturen bedeutet die Herstellung einer Welt. Eine Welt, in der ihre Bewohner das Spiel des Lichts und der Helligkeit, die Form und die Farbe, den Rhythmus, die Harmonie und die Bewegung synthetisieren.")}
 <cite>{T("Programa «Geschichten aus Licht» (traducido del alemán)","Programme “Geschichten aus Licht” (translated from German)","Programm „Geschichten aus Licht“")}</cite></blockquote>
 <blockquote class="sm">{T("El color es nuestra huella personal, nuestra firma.","Colour is our personal fingerprint, our signature.","Die Farbe ist unser persönlicher Fingerabdruck, unsere Unterschrift.")}
 <cite>{T("Programa «Geschichten aus Licht» (traducido del alemán)","Programme “Geschichten aus Licht” (translated from German)","Programm „Geschichten aus Licht“")}</cite></blockquote>'''
    return head(T("Propuesta artística","Artist statement","Künstlerisches Statement"),T("Sombra y luz","Shadow and light","Schatten und Licht"),
                T("Instalaciones escultóricas y propuesta escénica","Sculptural installations and a stage proposal","Skulpturale Installationen und ein Bühnenvorschlag"))+f'''
<section class="tight"><div class="narrow">
 {P(*STMT['d1'])}
 {P(*STMT['d2'])}
 {P(*STMT['d3'])}
 <blockquote>{T(*STMT['jung'])}<cite>{STMT['jung_attr']}</cite></blockquote>
 <p class="small mute" style="margin-top:30px">— Fernando Pérez Molinari</p>
 <details class="orig"><summary>{T("Texto original breve (inglés)","Original short text (English)","Ursprünglicher Kurztext (Englisch)")}</summary>
  <div lang="en"><p>{STMT['p1'][1]}</p><p>{STMT['p2'][1]}</p><p>{STMT['orig_jung'][1]} — {STMT['jung_attr']}</p></div>
 </details>
 {words}
 <p style="margin-top:40px"><a href="{u('escena')}#eclipse">{T("El monólogo de Eclipse, en Escena y talleres","The Eclipse monologue, under Stage & workshops","Der Monolog von Eclipse, unter Bühne & Workshops")} →</a></p>
</div></section>'''

# ------------------------------------------------------------------ BIOGRAPHY
BIO_SHORT=("Fernando Pérez Molinari (Lima, 1972) es artista visual. Estudió Artes Plásticas, especialidad pintura, en la Pontificia Universidad Católica del Perú, y desde 2003 trabaja en Berlín como artista independiente. Desde 2002 crea esculturas y figuras de luz de papel y alambre, que muestra en exposiciones y lleva a escena en teatro de figuras, performances y festivales. Dirige talleres en escuelas y, desde 2015, trabaja como titiritero con niños y pacientes, entre otros en la Charité y con el servicio de hospicio infantil de Caritas.",
 "Fernando Pérez Molinari (Lima, 1972) is a visual artist. He studied fine arts, specialising in painting, at the Pontificia Universidad Católica del Perú, and since 2003 he has worked in Berlin as a freelance artist. Since 2002 he has made sculptures and figures of light from paper and wire, which he shows in exhibitions and brings to the stage in figure theatre, performances and festivals. He leads workshops in schools and, since 2015, has worked as a puppeteer with children and patients, among others at the Charité and with the Caritas children’s hospice service.",
 "Fernando Pérez Molinari (Lima, 1972) ist bildender Künstler. Er studierte Bildende Kunst mit Schwerpunkt Malerei an der Pontificia Universidad Católica del Perú und arbeitet seit 2003 als freischaffender Künstler in Berlin. Seit 2002 schafft er Skulpturen und Figuren aus Licht, aus Papier und Draht, die er in Ausstellungen zeigt und im Figurentheater, in Performances und auf Festivals auf die Bühne bringt. Er leitet Workshops an Schulen und arbeitet seit 2015 als Puppenspieler mit Kindern und Patienten, unter anderem an der Charité und im Kinderhospizdienst der Caritas.")
BIO_2022=("Nacido en 1972 en Lima, Perú, Fernando Pérez Molinari terminó la facultad de arte de la Pontificia Universidad Católica del Perú con el bachillerato en artes plásticas, especialidad pintura. Desde sus estudios participó en diversas exposiciones en el Perú y en 1997 comenzó una formación como pedagogo del arte. Fue profesor y docente de arte en varios colegios y universidades, e ilustrador en el ámbito periodístico. También trabajó con distintos grupos de teatro peruanos como escenógrafo y figurinista. En 2002 empezó a hacer esculturas de luz bajo el nombre «NOKTILUCA». Desde 2003 es artista independiente en Berlín y, además de exposiciones, realiza proyectos de arte y de teatro, entre otros para escuelas primarias y de educación especial. Desde 2015 trabaja también como titiritero y, con su programa de animación, visita a niños y pacientes en la Charité Campus Virchow-Klinikum, en el hospicio infantil de Cáritas y en residencias como Life Cure y Haus 1, en Berlín.",
 "Born in 1972 in Lima, Peru, Fernando Pérez Molinari completed the art faculty of the Pontificia Universidad Católica del Perú with a bachelor’s degree in fine arts, specialising in painting. From his student years he took part in various exhibitions in Peru and in 1997 began training as an art educator. He taught art at various schools and universities and worked as an illustrator in journalism. He also worked with various theatre groups in Peru as a set and costume designer. In 2002 he began making sculptures of light under the name “NOKTILUCA”. Since 2003 he has been a freelance artist in Berlin and, besides exhibitions, makes art and theatre projects, including for primary and special-needs schools. Since 2015 he has also worked as a puppeteer and, with his animation programme, visits children and patients at the Charité Campus Virchow-Klinikum, in the Caritas children’s hospice and in care homes such as Life Cure and Haus 1, in Berlin.",
 "1972 in Lima, Peru, geboren, schloss Fernando Pérez Molinari die Kunstfakultät der Pontificia Universidad Católica del Perú mit dem Bachelor in Bildender Kunst, Schwerpunkt Malerei, ab. Seit seinem Studium nahm er an diversen Ausstellungen in Peru teil und begann 1997 eine Ausbildung als Kunstpädagoge. Er unterrichtete als Kunstlehrer und Dozent an diversen Schulen und Universitäten und war als Illustrator im publizistischen Bereich tätig. Daneben arbeitete er zusammen mit verschiedenen Theatergruppen in Peru als Bühnenbildner und Kostümdesigner. 2002 begann er unter dem Namen „NOKTILUCA“ Lichtskulpturen zu machen. Seit 2003 ist Fernando Pérez Molinari freischaffender Künstler in Berlin und macht neben Ausstellungen Kunst- und Theaterprojekte, u. a. für Grund- und Sonderschulen. Seit 2015 arbeitet er auch als Puppenspieler und mit seinem Animationsprogramm besucht er Kinder und Patienten in der Charité Campus Virchow-Klinikum als Mitarbeit im Caritas-Kinderhospiz und in Pflegeheimen wie Life Cure und Haus 1, in Berlin.")
# Bio-only (not used in the catalogue). Secondary to the art; no organisations, titles or children named.
BIO_ALSO=("También acompaña a personas en Berlín con su arte y su música.",
 "He also accompanies people in Berlin through his art and his music.",
 "Mit seiner Kunst und seiner Musik begleitet er außerdem Menschen in Berlin.")

ATWORK=[
 ('artista-taller-1',('Pintando una escultura de luz de papel.','Painting a paper sculpture of light.','Beim Bemalen einer Lichtskulptur aus Papier.')),
 ('artista-taller-3',('Trabajando en una escultura de papel.','Working on a paper sculpture.','Bei der Arbeit an einer Papierskulptur.')),
 ('artista-papel',('Preparando el papel.','Preparing the paper.','Beim Vorbereiten des Papiers.')),
 ('artista-taller-2',('Trabajando el alambre.','Working the wire.','Bei der Arbeit mit Draht.')),
 ('artista-estudio-2019a',('En el taller, entre esculturas de papel.','In the studio, among paper sculptures.','Im Atelier, zwischen Papierskulpturen.')),
 ('artista-estudio-2019b',('Con una figura de papel en el taller.','With a paper figure in the studio.','Mit einer Papierfigur im Atelier.')),
]
def atwork_gallery(items=ATWORK):
    figs=''
    for name,cap in items:
        c=f'<b>{NAME}</b><span>{tt(cap)}</span><span>{photo_credit(None)}</span>'
        figs+=f'<a data-lb href="{big(f"img/p/{name}.jpg")}" data-cap="{esc(c)}" aria-label="{esc(T("Ampliar","Enlarge","Vergrößern")+": "+strip_tags(tt(cap)))}">{img(f"img/p/{name}.jpg", NAME+" — "+strip_tags(tt(cap)), "(max-width:600px) 46vw, 300px")}<span class="ttl">{tt(cap)}</span></a>'
    return f'<div class="mason atwork" data-lbgroup>{figs}</div>'

def sobre():
    def ev(year,title,desc):
        return f'<div class="yr"><h3>{year}</h3><div class="ev"><div class="t">{title}</div><div class="m">{desc}</div></div></div>'
    tl=''.join([
     ev('2026',T('Chuncheon (Corea del Sur)','Chuncheon (South Korea)','Chuncheon (Südkorea)'),T('Construye la máscara para el festival de mimo de Chuncheon.','He builds the mask for the Chuncheon mime festival.','Er baut die Maske für das Mime-Festival Chuncheon.')),
     ev('2020–2022',T('TUKI y otros proyectos','TUKI and other projects','TUKI und andere Projekte'),T('TUKI (Theater in Kindergärten), 2020–2022. En 2021, el proyecto de teatro de figuras FOKO con Luise Grell y TEMPO Tanz- und Figurentheater con Stephanie Day.','TUKI (theatre in kindergartens), 2020–2022. In 2021, the FOKO figure-theatre project with Luise Grell and TEMPO dance and figure theatre with Stephanie Day.','TUKI (Theater in Kindergärten), 2020–2022. 2021 das Figurentheaterprojekt FOKO mit Luise Grell und TEMPO Tanz- und Figurentheater mit Stephanie Day.')),
     ev('2019',T('«Papo und das Licht»','“Papo und das Licht”','„Papo und das Licht“'),T('Idea, creación y dirección de la pieza, presentada en el Filmpark Babelsberg junto con otras historias. Ese año también trabaja con la Menuhin Foundation / MUS-E Deutschland e. V.','Idea, creation and direction of the piece, presented at Filmpark Babelsberg together with other stories. That year he also works with the Menuhin Foundation / MUS-E Deutschland e. V.','Idee, Kreation und Regie des Stücks, gezeigt im Filmpark Babelsberg zusammen mit anderen Geschichten. Im selben Jahr arbeitet er mit der Menuhin Foundation / MUS-E Deutschland e. V.')),
     ev('2015 –',T('Titiritero en la Charité y en residencias','Puppeteer at the Charité and in care homes','Puppenspieler an der Charité und in Pflegeheimen'),T('Visita como titiritero a niños y pacientes en la Charité (Campus Virchow-Klinikum), con el servicio de hospicio infantil de Caritas, y en residencias como Life Cure y Haus 1, en Berlín.','As a puppeteer he visits children and patients at the Charité (Campus Virchow-Klinikum), with the Caritas children’s hospice service, and in care homes such as Life Cure and Haus 1, in Berlin.','Als Puppenspieler besucht er Kinder und Patienten an der Charité (Campus Virchow-Klinikum), im Kinderhospizdienst der Caritas und in Pflegeheimen wie Life Cure und Haus 1 in Berlin.')),
     ev('2012–2013',T('Galerie Wedding','Galerie Wedding','Galerie Wedding'),T('«Noctiluca – Geschichten aus Licht», exposición con talleres escolares y función de teatro de luz, bajo el patrocinio de la Embajada del Perú.','“Noctiluca – Geschichten aus Licht”, an exhibition with school workshops and a light-theatre performance, under the patronage of the Embassy of Peru.','„Noctiluca – Geschichten aus Licht“, Ausstellung mit Schulworkshops und Lichttheater-Aufführung, unter der Schirmherrschaft der Botschaft von Peru.')),
     ev('2006',T('Primera exposición en Berlín','First exhibition in Berlin','Erste Ausstellung in Berlin'),T('«Heiliges Spiel», Galerie Noir, Berlín-Schöneberg, junto a Daniela Duarte.','“Heiliges Spiel”, Galerie Noir, Berlin-Schöneberg, together with Daniela Duarte.','„Heiliges Spiel“, Galerie Noir, Berlin-Schöneberg, gemeinsam mit Daniela Duarte.')),
     ev('2005–2011',T('Proyectos en escuelas de Berlín','School projects in Berlin','Schulprojekte in Berlin'),T('Dirección de proyectos en escuelas primarias y de educación especial (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró, entre otras). Desde 2005 usa sus figuras de luz en puestas en escena de teatro.','Project lead at primary and special-needs schools (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró and others). From 2005 he uses his light figures in theatre productions.','Projektleitung an Grund- und Sonderschulen (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró u. a.). Seit 2005 setzt er seine Leuchtfiguren in Theaterinszenierungen ein.')),
     ev('2003',T('Berlín','Berlin','Berlin'),T('Desde 2003 trabaja en Berlín como artista independiente: exposiciones, proyectos de arte y de teatro.','Since 2003 he has worked in Berlin as a freelance artist: exhibitions, art and theatre projects.','Seit 2003 arbeitet er in Berlin als freischaffender Künstler: Ausstellungen, Kunst- und Theaterprojekte.')),
     ev('2002',T('Esculturas de luz','Sculptures of light','Lichtskulpturen'),T('Empieza a producir esculturas de luz bajo el nombre «Noktiluca». La idea surge de proyectos con niños y adultos que combinan artes plásticas, danza y teatro; <em>noctiluca</em> es el organismo marino luminoso.','He begins to produce sculptures of light under the name “Noktiluca”. The idea grows out of projects with children and adults that combine visual arts, dance and theatre; <em>noctiluca</em> is the luminous marine organism, sea sparkle.','Er beginnt, unter dem Namen „Noktiluca“ Lichtskulpturen zu schaffen. Die Idee entsteht aus Projekten mit Kindern und Erwachsenen, die Kunst, Tanz und Theater verbinden; <em>Noctiluca</em> ist das Meeresleuchttierchen.')),
     ev('2001–2004',T('Primeras exposiciones en Lima','First exhibitions in Lima','Erste Ausstellungen in Lima'),T('«Transiciones» (Casa Mariátegui, 2001), «Peces y Soles» (Exponatale, 2002), «Luces» y «Jirafas y Peces» (Galería Dédalo / Artco, 2003), «Mi laberinto» (Galería Dédalo, 2004).','“Transiciones” (Casa Mariátegui, 2001), “Peces y Soles” (Exponatale, 2002), “Luces” and “Jirafas y Peces” (Galería Dédalo / Artco, 2003), “Mi laberinto” (Galería Dédalo, 2004).','„Transiciones“ (Casa Mariátegui, 2001), „Peces y Soles“ (Exponatale, 2002), „Luces“ und „Jirafas y Peces“ (Galería Dédalo / Artco, 2003), „Mi laberinto“ (Galería Dédalo, 2004).')),
     ev('1996–2002',T('Docente de arte en el Perú','Art teacher in Peru','Kunstlehrer in Peru'),T('Profesor de arte en colegios y universidades del Perú (entre otros: Universidad Católica, Universidad San Martín de Porres, Colegio Alexander von Humboldt, San Ignacio de Recalde). Ilustrador en el ámbito periodístico y escenógrafo y figurinista con grupos de teatro peruanos. Entre 1996 y 1998 participa en la organización de la Bienal de Lima.','Art teacher at schools and universities in Peru (among others: Universidad Católica, Universidad San Martín de Porres, Alexander von Humboldt School, San Ignacio de Recalde). Illustrator in journalism, and set and costume designer with Peruvian theatre groups. Between 1996 and 1998 he takes part in organising the Bienal de Lima.','Kunstlehrer an Schulen und Universitäten in Peru (u. a. Universidad Católica, Universidad San Martín de Porres, Alexander-von-Humboldt-Schule, San Ignacio de Recalde). Illustrator im publizistischen Bereich sowie Bühnen- und Kostümbildner bei peruanischen Theatergruppen. 1996–1998 wirkt er an der Organisation der Bienal de Lima mit.')),
     ev('1972',T('Lima','Lima','Lima'),T('Nace en Lima, Perú.','Born in Lima, Peru.','Geboren in Lima, Peru.')),
    ])
    lead_c=f'<b>{NAME}</b><span>{T(*ATWORK[0][1])}</span><span>{photo_credit(None)}</span>'
    return head(T("Biografía","Biography","Biografie"),NAME,'')+f'''
<section class="tight"><div class="wrap split bio-lead">
 <div>{P(*BIO_SHORT,'lead-p')}
  <p><a href="{u('exposiciones')}">{T("Exposiciones","Exhibitions","Ausstellungen")} →</a> · <a href="{u('escena')}">{T("Escena y talleres","Stage & workshops","Bühne & Workshops")} →</a></p></div>
 <figure data-lbgroup>{img('img/p/artista-taller-1.jpg', NAME+' — '+strip_tags(tt(ATWORK[0][1])), '(max-width:900px) 92vw, 45vw', eager=True)}
  <figcaption>{tt(ATWORK[0][1])} {photo_credit(None)}. <button type="button" class="enl" data-lb data-src="{big('img/p/artista-taller-1.jpg')}" data-alt="{esc(NAME)}" data-cap="{esc(lead_c)}">⤢ {T("Ampliar","Enlarge","Vergrößern")}</button></figcaption></figure>
</div></section>

<section class="band" aria-labelledby="h-facts"><div class="wrap">
 <div class="eyebrow" id="h-facts">{T("Trayectoria en cinco fechas","A career in five dates","Ein Werdegang in fünf Daten")}</div>
 <div class="facts">
  <div class="fact"><b>1972</b><span>{T("Nace en Lima, Perú. Estudia Artes Plásticas en la Pontificia Universidad Católica del Perú.","Born in Lima, Peru. Studies fine arts at the Pontificia Universidad Católica del Perú.","Geboren in Lima, Peru. Studium der Bildenden Kunst an der Pontificia Universidad Católica del Perú.")}</span></div>
  <div class="fact"><b>2002</b><span>{T("Empieza a producir esculturas de luz.","Begins producing sculptures of light.","Beginnt, Lichtskulpturen zu schaffen.")}</span></div>
  <div class="fact"><b>2003</b><span>{T("Artista independiente en Berlín.","Freelance artist in Berlin.","Freischaffender Künstler in Berlin.")}</span></div>
  <div class="fact"><b>2012</b><span>{T("«Noctiluca – Geschichten aus Licht», Galerie Wedding, Berlín, bajo el patrocinio de la Embajada del Perú.","“Noctiluca – Geschichten aus Licht”, Galerie Wedding, Berlin, under the patronage of the Embassy of Peru.","„Noctiluca – Geschichten aus Licht“, Galerie Wedding, Berlin, unter der Schirmherrschaft der Botschaft von Peru.")}</span></div>
  <div class="fact"><b>2015</b><span>{T("Empieza a visitar con sus títeres a niños y pacientes en hospitales y residencias de Berlín.","Begins visiting children and patients in Berlin hospitals and care homes with his puppets.","Beginnt, mit seinen Figuren Kinder und Patienten in Berliner Kliniken und Pflegeheimen zu besuchen.")}</span></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="narrow-l">
  <div class="eyebrow">{T("Biografía","Biography","Biografie")}</div>
  {P(*BIO_2022)}
  {P(*BIO_ALSO)}
 </div>
 <div class="eyebrow" style="margin-top:50px">{T("En el taller","In the studio","Im Atelier")}</div>
 {atwork_gallery()}
 <div class="grid g2" style="margin:60px 0 70px">
  <div class="card"><h4>{T("Formación","Education","Ausbildung")}</h4>
   <p>{T("Bachiller en Artes Plásticas (pintura), Pontificia Universidad Católica del Perú. En 1997 inicia una formación en educación artística.","Bachelor in Fine Arts (painting), Pontificia Universidad Católica del Perú. In 1997 he begins training in art education.","Bachelor in Bildender Kunst (Schwerpunkt Malerei), Pontificia Universidad Católica del Perú. 1997 beginnt er eine Ausbildung zum Kunstpädagogen.")}</p></div>
  <div class="card"><h4>{T("Nombre artístico","Working name","Künstlername")}</h4>
   <p>{T("Desde 2002 firmó exposiciones y proyectos como <em>Noktiluca / Noctiluca</em>, a menudo junto a la escultora Daniela Duarte (Lima). Su propuesta actual la presenta con su propio nombre.","From 2002 he signed exhibitions and projects as <em>Noktiluca / Noctiluca</em>, often together with the sculptor Daniela Duarte (Lima). He presents his current proposal under his own name.","Ab 2002 zeichnete er Ausstellungen und Projekte als <em>Noktiluca / Noctiluca</em>, oft gemeinsam mit der Bildhauerin Daniela Duarte (Lima). Seinen aktuellen Vorschlag stellt er unter eigenem Namen vor.")}</p></div>
  <div class="card"><h4>{T("Palabras clave","Keywords","Schlagwörter")}</h4>
   <p><span class="pill">Geschichten aus Licht</span><span class="pill">Historias de luz</span><span class="pill">Sculptures of light</span><span class="pill">Figurentheater</span><span class="pill">Lichtfiguren</span><span class="pill">Puppet theater</span><span class="pill">Light art</span></p></div>
  <div class="card"><h4>{T("Colaboraciones y espacios","Collaborators and venues","Zusammenarbeit und Orte")}</h4>
   <p class="small">Daniela Duarte · Luise Grell («FoKo») · Stephanie Day («TEMPO») · Daniela Hurgin-Lungeanu · Tabea Langmann · Pantelis Sabaliotis · Jennifer Jefka · Laurie Randolph · Horst Luzian Becker · Vanessa Troya · Javier Vela · Daniela Lungeanu · Dr. Katia David ({T("curadora","curator","Kuratorin")}) · Bert Herden · Ronald Spratte ({T("fotógrafos","photographers","Fotografen")}) · Galerie Wedding · Wassergalerie · Kultur-Club Westend · WerkStadt · Theaterhaus Mitte · ACUD · Filmpark Babelsberg · Charité · Caritas · MUS-E · TUKI · Banda Internationale · Ankerplatz e. V.</p></div>
 </div>
 <div class="eyebrow">{T("Cronología","Timeline","Zeitleiste")}</div>
 <div class="tl">{tl}</div>
</div></section>'''
