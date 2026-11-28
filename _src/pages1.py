# -*- coding: utf-8 -*-
from lib import *
from gallery import *
import html as H

def head(eyebrow, h1, lead=''):
    return f'<div class="pagehead"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h1 style="font-size:clamp(2.6rem,7vw,5.4rem)">{h1}</h1>{("<p class=lead>"+lead+"</p>") if lead else ""}</div></div>'

def tile_img(n,cls='',rel=''):
    i=BYN[n]; return i

def pcap(title, credit=None):
    cr = credit if credit else T("Archivo del artista (carpeta Promo)","Artist's archive (Promo folder)","Archiv des Künstlers (Ordner Promo)")
    return f'<b>{H.escape(title)}</b><span>{cr}</span>'

def pgal(names, title, credit=None, wide=False):
    imgs=''
    for n in names:
        imgs+=f'<a data-lb href="assets/img/p/{n}.jpg" data-cap="{H.escape(pcap(title, credit))}"><img loading="lazy" src="assets/img/p/t/{n}.jpg" alt="{H.escape(NAME+" · "+title)}"></a>'
    cls='pgal wide' if wide else 'pgal'
    return f'<div class="{cls}" data-lbgroup>{imgs}</div>'


def pgal_caps(items, wide=True):
    imgs=''
    for n, title, credit in items:
        imgs+=f'<a data-lb href="assets/img/p/{n}.jpg" data-cap="{H.escape(pcap(title, credit))}"><img loading="lazy" src="assets/img/p/t/{n}.jpg" alt="{H.escape(NAME+" · "+title)}"></a>'
    cls='pgal wide' if wide else 'pgal'
    return f'<div class="{cls}" data-lbgroup>{imgs}</div>'

def work_card(title, idxs=(), body_es='', body_en='', body_de='', srcs=(), meta=True, promo=(), credit=None):
    imgs=''
    for k,n in enumerate(idxs or ()):
        i=BYN[n]
        c=dict(i); c['title']=title
        imgs+=f'<a data-lb href="assets/img/{i["code"]}.jpg" data-cap="{H.escape(capsrc(c))}"><img loading="lazy" src="assets/img/{"" if k==0 else "t/"}{i["code"]}.jpg" alt="{H.escape(NAME+" · "+title)}"></a>'
    for k,n in enumerate(promo or ()):
        first = (not idxs) and k==0
        imgs+=f'<a data-lb href="assets/img/p/{n}.jpg" data-cap="{H.escape(pcap(title, credit))}"><img loading="lazy" src="assets/img/p/{"" if first else "t/"}{n}.jpg" alt="{H.escape(NAME+" · "+title)}"></a>'
    body=T(body_es,body_en,body_de) if body_es else ''
    metaline=f'<div class="meta">{T("Año · medidas · técnica · disponibilidad · precio:","Year · size · technique · availability · price:","Jahr · Maße · Technik · Verfügbarkeit · Preis:")} {TOCONF}</div>' if meta else ''
    s=src(*srcs) if srcs else ''
    ig=''
    if idxs:
        first=BYN[idxs[0]]
        ig=f'<span class="src">{T("Título tal como aparece en la publicación de Instagram","Title as it appears in the Instagram post","Titel wie im Instagram-Beitrag")}: <a href="{first["url"]}" target="_blank" rel="noopener">instagram.com/p/{first["code"]} ↗</a></span>'
    return f'<article class="work reveal"><div class="wi" data-lbgroup>{imgs}</div><div><h4>{T("Obra","Work","Werk")}</h4><h3>{title}</h3><p>{body}</p>{ig}{s}{metaline}</div></article>'

# ------------------------------------------------------------------ HOME
def home():
    pick=[0,33,16,14,47,70]
    cards=''
    names={0:T('Horse of light','Horse of light','Horse of light'),33:'«No, mofo, I\'m not Mary Poppins»',16:'El Uno',14:'The Rape of Europa',47:'The Labyrinth Guardian',70:T('Sin título (por confirmar)','Untitled (to be confirmed)','Ohne Titel (zu bestätigen)')}
    for n in pick:
        i=BYN[n]
        c=dict(i); c['title']=TITLES.get(n)
        cards+=f'<a class="card photo" data-lb href="assets/img/{i["code"]}.jpg" data-cap="{H.escape(capsrc(c))}" style="border-bottom-color:var(--line)"><div class="ph"><img loading="lazy" src="assets/img/t/{i["code"]}.jpg" alt="{NAME} · {i["date"]}"></div><div class="tx"><h3 style="margin:0;font-size:1.4rem">{names[n]}</h3></div></a>'
    return f'''
<section class="hero">
 <div class="bg"><img src="assets/img/B5opCfgHKAB.jpg" width="1100" height="1100" fetchpriority="high" decoding="async" alt="Horse of light — {NAME}, foto Bert Herden"></div>
 <div class="wrap">
  <div class="eyebrow">{T("Berlín · Lima","Berlin · Lima","Berlin · Lima")}</div>
  <h1>Fernando<br><span>Pérez</span> Molinari</h1>
  <p class="lead">{T("Artista visual, performer, ilustrador. Esculturas y títeres de luz.","Visual artist, performer, illustrator. Sculptures and puppets of light.","Bildender Künstler, Performer, Illustrator. Skulpturen und Puppen aus Licht.")}</p>
  <p class="small mute" style="margin:6px 0 28px">{T("Texto de la biografía de su propio perfil de Instagram.","Text from the bio of his own Instagram profile.","Text aus der Bio seines eigenen Instagram-Profils.")}</p>
  <a class="btn" href="obras.html">{T("Ver las obras","See the works","Werke ansehen")}</a>
  <a class="btn" style="margin-left:10px;border-color:var(--line);color:var(--ink)" href="contacto.html">{T("Contactar","Get in touch","Kontakt")}</a>
 </div>
 <div class="credit">{T("Foto: Bert Herden (BERTinBERLIN.de) · Obra: Horse of light","Photo: Bert Herden (BERTinBERLIN.de) · Work: Horse of light","Foto: Bert Herden (BERTinBERLIN.de) · Werk: Horse of light")}</div>
 <div class="scroll"></div>
</section>

<section><div class="narrow reveal">
 <div class="eyebrow">01 — {T("La luz","The light","Das Licht")}</div>
 <blockquote>{T("Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento.","I try to play with the light that ordinary people carry inside them, because light is movement.","Ich versuche, mit dem Licht zu spielen, das ganz normale Menschen in sich tragen, denn Licht ist Bewegung.")}
 <cite>Fernando Pérez Molinari · Deutsche Welle, «Alemania con acento», 2012 — {T("traducción a EN/DE nuestra","EN/DE translated by us","EN/DE von uns übersetzt")}</cite></blockquote>
 {src('dw')}
</div></section>

<section><div class="narrow reveal">
 <div class="eyebrow">{T("En sus palabras","In his words","In seinen Worten")}</div>
 <blockquote>{T("Elaborar esculturas de luz significa crear un mundo. Un mundo en el que sus habitantes sintetizan el juego de la luz y de la claridad, la forma y el color, el ritmo, la armonía y el movimiento.","To work out sculptures of light is to make a world. A world in which its inhabitants synthesise the play of light and brightness, form and colour, rhythm, harmony and movement.","Die Ausarbeitung von Lichtskulpturen bedeutet die Herstellung einer Welt. Eine Welt, in der ihre Bewohner das Spiel des Lichts und der Helligkeit, die Form und die Farbe, den Rhythmus, die Harmonie und die Bewegung synthetisieren.")}
 <cite>Fernando Pérez Molinari · {T("programa «Geschichten aus Licht» (archivo del artista). Traducción ES/EN nuestra.","programme “Geschichten aus Licht” (artist's archive). ES/EN translated by us.","Programm „Geschichten aus Licht“ (Archiv des Künstlers). ES/EN von uns übersetzt.")}</cite></blockquote>
 <blockquote style="margin-top:28px">{T("El color es nuestra huella personal, nuestra firma.","Colour is our personal fingerprint, our signature.","Die Farbe ist unser persönlicher Fingerabdruck, unsere Unterschrift.")}
 <cite>Fernando Pérez Molinari · {T("el mismo programa","the same programme","dasselbe Programm")}</cite></blockquote>
 {src('prog')}
</div></section>

<section style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow reveal">02 — {T("Trayectoria en cinco fechas","A career in five dates","Ein Werdegang in fünf Daten")}</div>
 <div class="facts reveal">
  <div class="fact"><b>1972</b><span>{T("Nace en Lima, Perú. Estudia Artes Plásticas en la Pontificia Universidad Católica del Perú.","Born in Lima, Peru. Studies Fine Arts at the Pontificia Universidad Católica del Perú.","Geboren in Lima, Peru. Studium der Bildenden Kunst an der Pontificia Universidad Católica del Perú.")}</span></div>
  <div class="fact"><b>2002</b><span>{T("Con el nombre «Noktiluca» empieza a producir esculturas de luz.","Under the name “Noktiluca” he begins to produce sculptures of light.","Unter dem Namen „Noktiluca“ beginnt er, Lichtskulpturen zu schaffen.")}</span></div>
  <div class="fact"><b>2003</b><span>{T("Artista independiente en Berlín.","Freelance artist in Berlin.","Freischaffender Künstler in Berlin.")}</span></div>
  <div class="fact"><b>2012</b><span>{T("«Noctiluca – Geschichten aus Licht», Galerie Wedding, Berlín, bajo el patrocinio de la Embajada del Perú.","“Noctiluca – Geschichten aus Licht”, Galerie Wedding, Berlin, under the patronage of the Embassy of Peru.","„Noctiluca – Geschichten aus Licht“, Galerie Wedding, Berlin, unter der Schirmherrschaft der Botschaft von Peru.")}</span></div>
  <div class="fact"><b>2023</b><span>{T("Aparece en la película «» (Ion de Sosa) como «Segundo testigo».","Appears in the film “” (Ion de Sosa) as “Second witness”.","Zu sehen im Film „“ (Ion de Sosa) als „Zweiter Zeuge“.")}</span></div>
 </div>
 {src('ck','cv','aib','imdb')}
 <p style="margin-top:22px"><a href="sobre.html">{T("Biografía completa →","Full biography →","Vollständige Biografie →")}</a></p>
</div></section>

<section><div class="wrap">
 <div class="eyebrow reveal">03 — {T("Esculturas de luz","Sculptures of light","Lichtskulpturen")}</div>
 <div class="narrow" style="margin:0 0 40px 0">
 {P("Figuras de papel y alambre, algunas casi a tamaño natural y en parte iluminadas desde dentro. Frágiles, dan según las fuentes «la sensación de vida y movimiento». Nacen de proyectos con niños y adultos que unen artes plásticas, danza y teatro; de ahí el nombre <em>noctiluca</em>: el organismo marino que brilla.","Figures of paper and wire, some nearly life-size and partly lit from within. Fragile, they give, as the sources put it, “the sense of life and movement”. They grew out of projects with children and adults that combine visual art, dance and theatre; hence the name <em>noctiluca</em>: the glowing marine organism.","Figuren aus Papier und Draht, teils lebensgroß und zum Teil von innen beleuchtet. Zerbrechlich, vermitteln sie laut Quellen „das Gefühl von Leben und Bewegung“. Sie entstanden aus Projekten mit Kindern und Erwachsenen, in denen sich Kunst, Tanz und Theater verbinden; daher der Name <em>Noctiluca</em>: das Meeresleuchttierchen.","reveal")}
 {src('aib','dpp','bk15')}
 </div>
 <div class="grid g3" data-lbgroup>{cards}</div>
 <p style="margin-top:34px"><a class="btn" href="obras.html">{T("Todas las obras →","All works →","Alle Werke →")}</a></p>
</div></section>

<section style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow reveal">04 — {T("Sombra y luz","Shadow and light","Schatten und Licht")}</div>
 <p class="reveal" style="margin:0 0 10px;font:300 1.35rem/1.3 var(--serif);color:#f1e8d7">{T("Instalaciones escultóricas y propuesta escénica","Sculptural installations and a stage proposal","Skulpturale Installationen und ein Bühnenvorschlag")}</p>
 <p class="small mute reveal">{T(*STMT['note'])}</p>
 <div class="reveal" style="max-width:62ch">
  {P(*STMT['d1'])}
  {P(*STMT['d2'])}
  {P(*STMT['d3'])}
 </div>
 <blockquote class="reveal">{T(*STMT['jung'])}
 <cite>{STMT['jung_attr']}</cite></blockquote>
 <div class="origbox reveal">
  <p class="small mute">{T(*STMT['orig_note'])}</p>
  {P(*STMT['p1'], 'small')}
  {P(*STMT['p2'], 'small')}
  <blockquote class="reveal">{T(*STMT['orig_jung'])}
  <cite>{STMT['jung_attr']}</cite></blockquote>
 </div>
 {src('stmt26','prog','dw')}
 <p class="reveal" style="max-width:62ch">{T("Lo que sí está documentado, en palabras suyas: el monólogo que escribió para el personaje <em>Eclipse</em>, creado para la obra «Elena y la luz secreta»:","What is documented, in his own words: the monologue he wrote for the character <em>Eclipse</em>, created for the play “Elena and the Secret Light”:","Was dokumentiert ist, in seinen eigenen Worten: der Monolog, den er für die Figur <em>Eclipse</em> schrieb, entstanden für das Stück „Elenas geheimes Licht“:")}</p>
 <blockquote class="reveal">{T("Sé exactamente quién soy. Porque tú me creaste, soy parte de ti… Soy yo, mi querida Elena, lo que creció en la sombra del olvido y la indiferencia… ¡el eclipse solar de tus sueños!","You know exactly who I am. Because you created me, I am part of you… It's me, my dear Elena, that which grew in the shadow of forgetfulness and indifference… the solar eclipse of your dreams!","Du weißt genau, wer ich bin. Weil du mich erschaffen hast, bin ich ein Teil von dir … Ich bin es, meine liebe Elena, was im Schatten des Vergessens und der Gleichgültigkeit gewachsen ist … die Sonnenfinsternis deiner Träume!")}
 <cite>{T("Fernando Pérez Molinari, texto original en inglés (Instagram, 9-mar-2020; ES/DE traducidos por nosotros)","Fernando Pérez Molinari, original text in English (Instagram, 9 Mar 2020; ES/DE translated by us)","Fernando Pérez Molinari, Originaltext auf Englisch (Instagram, 9.3.2020; ES/DE von uns übersetzt)")}</cite></blockquote>
 <span class="src"><a href="https://www.instagram.com/p/B9gT4knImPs/" target="_blank" rel="noopener">instagram.com/p/B9gT4knImPs ↗</a></span>
</div></section>

<section><div class="wrap">
 <div class="eyebrow reveal">05 — {T("En pantalla","On screen","Auf der Leinwand")}</div>
 <div class="film reveal">
  <div><h3></h3>
  {P("Mediometraje de ficción de Ion de Sosa (Alemania–España, 2023), estreno mundial en el Festival de San Sebastián (Zabaltegi-Tabakalera) y presentado en Sitges. Fernando Pérez Molinari figura en el reparto como «Segundo testigo».","Fiction medium-length film by Ion de Sosa (Germany–Spain, 2023), world premiere at the San Sebastián Film Festival (Zabaltegi-Tabakalera) and shown at Sitges. Fernando Pérez Molinari is credited in the cast as “Segundo testigo” (Second witness).","Fiktionaler Mittellanger Film von Ion de Sosa (Deutschland–Spanien, 2023), Weltpremiere beim Filmfestival San Sebastián (Zabaltegi-Tabakalera) und in Sitges gezeigt. Fernando Pérez Molinari steht in der Besetzung als „Segundo testigo“ (Zweiter Zeuge).")}
  <p><a href="escena.html#">{T("Ficha completa y fuentes →","Full details and sources →","Alle Angaben und Quellen →")}</a></p></div>
  <div><dl class="d"><dt>{T("Dirección","Director","Regie")}</dt><dd>Ion de Sosa</dd><dt>{T("Año","Year","Jahr")}</dt><dd>2023</dd><dt>{T("Rol","Role","Rolle")}</dt><dd>Segundo testigo</dd><dt>{T("Estreno","Premiere","Premiere")}</dt><dd>71. Festival de San Sebastián, 2023</dd></dl>
  {src('imdbc','ssiff','sitges')}</div>
 </div>
</div></section>

<section style="background:var(--bg2);border-top:1px solid var(--line)"><div class="wrap" style="text-align:center">
 <div class="eyebrow reveal" style="justify-content:center">06 — {T("Contacto","Contact","Kontakt")}</div>
 <h2 class="reveal">{T("¿Una obra, una exposición, un taller?","An artwork, an exhibition, a workshop?","Ein Werk, eine Ausstellung, ein Workshop?")}</h2>
 <p class="reveal" style="margin-inline:auto">{T("Escríbele a Fernando directamente desde la página.","Write to Fernando directly from this page.","Schreibe Fernando direkt über diese Seite.")}</p>
 <a class="btn" href="contacto.html">{T("Enviar mensaje","Send a message","Nachricht senden")}</a>
</div></section>'''

# ------------------------------------------------------------------ SOBRE
def sobre():
    def ev(year,title,desc,srcs):
        return f'<div class="yr reveal"><h3>{year}</h3><div class="ev"><div class="t">{title}</div><div class="m">{desc}</div>{src(*srcs)}</div></div>'
    tl=''.join([
     ev('1972',T('Nace en Lima, Perú','Born in Lima, Peru','Geboren in Lima, Peru'),T('Año de nacimiento según todas las fuentes consultadas (la fecha exacta se omite aquí a propósito).','Birth year according to all sources consulted (the exact date is deliberately left out here).','Geburtsjahr laut allen konsultierten Quellen (das genaue Datum wird hier bewusst weggelassen).'),('ck','aib','cv')),
     ev('1996–2002',T('Docente de arte en Perú','Art teacher in Peru','Kunstlehrer in Peru'),T('Profesor de arte en colegios y universidades de Perú (entre otros: Universidad Católica, Universidad San Martín de Porras, Colegio Alexander von Humboldt, San Ignacio de Recalde). Además ilustrador en el ámbito periodístico y diseñador de escenografía y vestuario con grupos de teatro peruanos.','Art teacher at schools and universities in Peru (among others: Universidad Católica, Universidad San Martín de Porras, Alexander-von-Humboldt German-Peruvian School, San Ignacio de Recalde). Also illustrator in journalism and stage and costume designer with Peruvian theatre groups.','Kunstlehrer an Schulen und Universitäten in Peru (u. a. Universidad Católica, Universidad San Martín de Porras, Deutsch-Peruanische Alexander-von-Humboldt-Schule, San Ignacio de Recalde). Außerdem Illustrator im publizistischen Bereich sowie Bühnen- und Kostümbildner bei peruanischen Theatergruppen.'),('cv','ck')),
     ev('1996–1998',T('Bienal de Lima','Bienal de Lima','Bienal de Lima'),T('Organización de la Bienal de Lima (bienal de arte).','Organisation of the Bienal de Lima (art biennial).','Organisation der Bienal de Lima (Kunstbiennale).'),('cv',)),
     ev('2001–2004',T('Primeras exposiciones en Lima','First exhibitions in Lima','Erste Ausstellungen in Lima'),T('«Transiciones» (Casa Mariátegui, 2001), «Peces y Soles» (Exponatale, 2002), «Luces» y «Jirafas y Peces» (Galería Dédalo / Artco, 2003), «Mi laberinto» (Galería Dédalo, 2004).','“Transiciones” (Casa Mariátegui, 2001), “Peces y Soles” (Exponatale, 2002), “Luces” and “Jirafas y Peces” (Gallery Dédalo / Artco, 2003), “Mi laberinto” (Gallery Dédalo, 2004).','„Transiciones“ (Casa Mariátegui, 2001), „Peces y Soles“ (Exponatale, 2002), „Luces“ und „Jirafas y Peces“ (Galerie Dédalo / Artco, 2003), „Mi laberinto“ (Galerie Dédalo, 2004).'),('cv',)),
     ev('2002',T('Nace «Noktiluca»','“Noktiluca” is born','„Noktiluca“ entsteht'),T('Con ese nombre empieza a producir esculturas de luz. La idea surge de proyectos con niños y adultos que combinan artes plásticas, danza y teatro; <em>noctiluca</em> significa «animalito luminoso del mar».','Under that name he begins to produce sculptures of light. The idea grows out of projects with children and adults that combine visual arts, dance and theatre; <em>noctiluca</em> means “sea sparkle”, the luminous marine organism.','Unter diesem Namen beginnt er, Lichtskulpturen zu schaffen. Die Idee entsteht aus Projekten mit Kindern und Erwachsenen, die Kunst, Tanz und Theater verbinden; <em>Noctiluca</em> bedeutet „Meeresleuchttierchen“.'),('aib','ck','bk15')),
     ev('2003',T('Berlín','Berlin','Berlin'),T('Desde 2003 trabaja en Berlín como artista independiente: exposiciones, proyectos de arte y de teatro.','Since 2003 he works in Berlin as a freelance artist: exhibitions, art and theatre projects.','Seit 2003 arbeitet er in Berlin als freischaffender Künstler: Ausstellungen, Kunst- und Theaterprojekte.'),('cv','ck')),
     ev('2005–2011',T('Proyectos en escuelas de Berlín','School projects in Berlin','Schulprojekte in Berlin'),T('Dirección de proyectos en escuelas primarias y de educación especial (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró, entre otras). Desde 2005 usa sus figuras de luz en puestas en escena de teatro.','Project lead at primary and special-needs schools (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró and others). From 2005 he uses his light figures in theatre productions.','Projektleitung an Grund- und Sonderschulen (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró u. a.). Seit 2005 setzt er seine Leuchtfiguren in Theaterinszenierungen ein.'),('cv','ck')),
     ev('2006',T('Primera exposición en Berlín','First exhibition in Berlin','Erste Ausstellung in Berlin'),T('«Heiliges Spiel», Galerie Noir, Berlín-Schöneberg, junto a Daniela Duarte.','“Heiliges Spiel”, Galerie Noir, Berlin-Schöneberg, together with Daniela Duarte.','„Heiliges Spiel“, Galerie Noir, Berlin-Schöneberg, gemeinsam mit Daniela Duarte.'),('ck','cv')),
     ev('2012–2013',T('Galerie Wedding','Galerie Wedding','Galerie Wedding'),T('«Noctiluca – Geschichten aus Licht» («Historias de luz»), exposición con talleres escolares y función de teatro de luz; patrocinio de la Embajada del Perú.','“Noctiluca – Geschichten aus Licht” (“Stories from light”), exhibition with school workshops and a light-theatre performance; patronage of the Embassy of Peru.','„Noctiluca – Geschichten aus Licht“, Ausstellung mit Schulworkshops und Lichttheater-Aufführung; Schirmherrschaft der Botschaft von Peru.'),('aib','dpp','inv12')),
     ev('2015 →',T('Titiritero en la Charité y en residencias','Puppeteer at the Charité and in care homes','Puppenspieler an der Charité und in Pflegeheimen'),T('Desde 2015 trabaja como titiritero y, con su programa de animación, visita a niños y pacientes en la Charité (Campus Virchow-Klinikum), en el servicio de hospicio infantil de Cáritas, y en residencias como Life Cure y Haus 1, en Berlín. Su biografía de 2022 precisa también un acompañamiento musical-terapéutico en la planta de oncología infantil y con familias y pacientes adultos que necesitan cuidados.','Since 2015 he works as a puppeteer and, with his animation programme, visits children and patients at the Charité (Campus Virchow-Klinikum), in the Caritas children’s hospice service, and in care homes such as Life Cure and Haus 1, in Berlin. His 2022 biography also specifies musical-therapeutic accompaniment on the children’s oncology ward and with families and adult patients in need of care.','Seit 2015 arbeitet er als Puppenspieler und besucht mit seinem Animationsprogramm Kinder und Patienten an der Charité (Campus Virchow-Klinikum), im Caritas-Kinderhospiz und in Pflegeheimen wie Life Cure und Haus 1 in Berlin. Seine Biografie von 2022 nennt zudem eine musikalisch-therapeutische Begleitung auf der Kinderkrebsstation sowie bei Familien und erwachsenen Patienten, die Pflege brauchen.'),('cv22','caritas')),
     ev('2019',T('«Papo und das Licht»','“Papo und das Licht”','„Papo und das Licht“'),T('Idea, creación y dirección suyas, en el Filmpark Babelsberg, junto con «otras historias». La biografía de 2020 detalla funciones en julio (Märchenhaftes Kinderfest, Alternative Volksbühnen-Gipfel), agosto (Caligarihalle, Familienfest) y octubre/noviembre (Horrornächte).','His idea, creation and direction, at Filmpark Babelsberg, together with “other stories”. The 2020 biography details performances in July (Märchenhaftes Kinderfest, Alternative Volksbühnen-Gipfel), August (Caligarihalle, Familienfest) and October/November (Horrornächte).','Idee, Kreation und Regie von ihm, im Filmpark Babelsberg, zusammen mit „anderen Geschichten“. Die Biografie von 2020 nennt Aufführungen im Juli (Märchenhaftes Kinderfest, Alternative Volksbühnen-Gipfel), August (Caligarihalle, Familienfest) und Oktober/November (Horrornächte).'),('cv22','promo')),
     ev('2020–2022',T('TUKI y otros proyectos','TUKI and other projects','TUKI und andere Projekte'),T('TUKI (Theater in Kindergärten), 2020–2022. En 2021: proyecto de teatro de figuras FOKO con Luise Grell, y TEMPO Tanz- und Figurentheater con Stephanie Day. En 2019, Menuhin Foundation / MUS-E Deutschland e. V.','TUKI (theatre in kindergartens), 2020–2022. In 2021: the FOKO figure-theatre project with Luise Grell, and TEMPO dance and figure theatre with Stephanie Day. In 2019, Menuhin Foundation / MUS-E Deutschland e. V.','TUKI (Theater in Kindergärten), 2020–2022. 2021: Figurentheaterprojekt FOKO mit Luise Grell und TEMPO Tanz- und Figurentheater mit Stephanie Day. 2019 Menuhin Foundation / MUS-E Deutschland e. V.'),('cv22',)),
     ev('2023',T('«»','“”','„“'),T('Reparto de la película de Ion de Sosa como «Segundo testigo».','Cast of Ion de Sosa’s film as “Segundo testigo”.','Besetzung im Film von Ion de Sosa als „Segundo testigo“.'),('imdbc','cinecom')),
     ev('2026',T('Corea del Sur','South Korea','Südkorea'),T('Una publicación de Instagram (23-jul-2026) agradece al festival de mimo de Chuncheon y a Fernando «por construir la máscara». '+'','An Instagram post (23 Jul 2026) thanks the Chuncheon mime festival and Fernando “for building the mask”. ','Ein Instagram-Beitrag (23.7.2026) bedankt sich beim Mime-Festival Chuncheon und bei Fernando „für den Bau der Maske“. ')+' '+TOCONF,('ig',)),
    ])
    return head(T("Biografía","Biography","Biografie"),T("Un artista que da cuerpo a la luz","An artist who gives light a body","Ein Künstler, der dem Licht einen Körper gibt"),
      T("Nacido en Lima, vive y trabaja en Berlín. El texto que abre esta página es el de su biografía de 2022, en sus propias palabras (alemán) y en traducción nuestra (ES/EN).","Born in Lima, he lives and works in Berlin. The text that opens this page is from his 2022 biography, in his own words (German) and in our translation (ES/EN).","Geboren in Lima, lebt und arbeitet er in Berlin. Der Text, der diese Seite eröffnet, stammt aus seiner Biografie von 2022, in seinen eigenen Worten (Deutsch) und in unserer Übersetzung (ES/EN)."))+f'''
<section><div class="wrap">
 <div class="narrow reveal" style="margin-bottom:56px">
  <div class="eyebrow">{T("Biografía 2022, en sus palabras","2022 biography, in his words","Biografie 2022, in seinen Worten")}</div>
  {P("Nacido en 1972 en Lima, Perú, Fernando Pérez Molinari terminó la facultad de arte de la Pontificia Universidad Católica del Perú con el bachillerato en artes plásticas, especialidad pintura. Desde sus estudios participó en diversas exposiciones en el Perú y en 1997 comenzó una formación como pedagogo del arte. Fue profesor y docente de arte en varios colegios y universidades, e ilustrador en el ámbito periodístico. También trabajó con distintos grupos de teatro peruanos como escenógrafo y figurinista. En 2002 empezó a hacer esculturas de luz bajo el nombre «NOKTILUCA». Desde 2003 es artista independiente en Berlín y, además de exposiciones, realiza proyectos de arte y de teatro, entre otros para escuelas primarias y de educación especial. Desde 2015 trabaja también como titiritero y, con su programa de animación, visita a niños y pacientes en la Charité Campus Virchow-Klinikum, en el hospicio infantil de Cáritas y en residencias como Life Cure y Haus 1, en Berlín.","Born in 1972 in Lima, Peru, Fernando Pérez Molinari completed the art faculty of the Pontificia Universidad Católica del Perú with a bachelor’s degree in fine arts, specialising in painting. From his student years he took part in various exhibitions in Peru and in 1997 began training as an art educator. He taught art at various schools and universities and worked as an illustrator in journalism. He also worked with various theatre groups in Peru as a set and costume designer. In 2002 he began making sculptures of light under the name “NOKTILUCA”. Since 2003 he has been a freelance artist in Berlin and, besides exhibitions, makes art and theatre projects, including for primary and special-needs schools. Since 2015 he has also worked as a puppeteer and, with his animation programme, visits children and patients at the Charité Campus Virchow-Klinikum, in the Caritas children’s hospice and in care homes such as Life Cure and Haus 1, in Berlin.","1972 in Lima, Peru, geboren, schloss Fernando Pérez Molinari die Kunstfakultät der Pontificia Universidad Católica del Perú mit dem Bachelor in Bildender Kunst, Schwerpunkt Malerei, ab. Seit seinem Studium nahm er an diversen Ausstellungen in Peru teil und begann 1997 eine Ausbildung als Kunstpädagoge. Er unterrichtete als Kunstlehrer und Dozent an diversen Schulen und Universitäten und war als Illustrator im publizistischen Bereich tätig. Daneben arbeitete er zusammen mit verschiedenen Theatergruppen in Peru als Bühnenbildner und Kostümdesigner. 2002 begann er unter dem Namen „NOKTILUCA“ Lichtskulpturen zu machen. Seit 2003 ist Fernando Pérez Molinari freischaffender Künstler in Berlin und macht neben Ausstellungen Kunst- und Theaterprojekte, u. a. für Grund- und Sonderschulen. Seit 2015 arbeitet er auch als Puppenspieler und mit seinem Animationsprogramm besucht er Kinder und Patienten in der Charité Campus Virchow-Klinikum als Mitarbeit im Caritas-Kinderhospiz und in Pflegeheimen wie Life Cure und Haus 1, in Berlin.")}
  <p class="small mute">{T("Texto de su biografía de 2022 (alemán original; ES/EN, traducción nuestra). El CV escribe «Universidad Katholika»; aquí se usa el nombre oficial de la universidad. No se reproducen teléfono, correo ni dirección.","Text from his 2022 biography (original German; ES/EN translated by us). The CV writes “Universidad Katholika”; the university’s official name is used here. Telephone, e-mail and address are not reproduced.","Text aus seiner Biografie von 2022 (deutsches Original; ES/EN von uns übersetzt). Der Lebenslauf schreibt „Universidad Katholika“; hier steht der offizielle Name der Universität. Telefon, E-Mail und Adresse werden nicht wiedergegeben.")} {src('cv22')}</p>
 </div>
 <div class="eyebrow" style="margin-top:10px">{T("En el taller","In the workshop","In der Werkstatt")}</div>
 <p>{T("Fotografías del archivo Promo en las que se le ve pintando y trabajando. Solo aparecen adultos; no se publican fotografías de talleres con niños.","Photographs from the Promo archive in which he is seen painting and at work. Only adults appear; workshop photographs of children are not published here.","Fotografien aus dem Promo-Archiv, die ihn beim Malen und bei der Arbeit zeigen. Es sind nur Erwachsene zu sehen; Workshop-Fotografien von Kindern werden hier nicht veröffentlicht.")}</p>
 {pgal_caps([
    ('artista-taller-1', 'Fernando Pérez Molinari', T(
        "Pintando una escultura de luz de papel en el taller. Fecha en los metadatos del archivo (Adobe Photoshop): 26 de noviembre de 2011 (probable). Crédito fotográfico por confirmar. Archivo Promo.",
        "Painting a paper light sculpture in the workshop. Date in the file metadata (Adobe Photoshop): 26 November 2011 (probable). Photographer credit to be confirmed. Promo archive.",
        "Beim Bemalen einer Lichtskulptur aus Papier in der Werkstatt. Datum in den Dateimetadaten (Adobe Photoshop): 26. November 2011 (wahrscheinlich). Fotocredit zu bestätigen. Promo-Archiv.")),
    ('artista-taller-3', 'Fernando Pérez Molinari', T(
        "Trabajando en una escultura de papel en el taller. Misma sesión probable (metadatos de Photoshop: 26 de noviembre de 2011). Crédito fotográfico por confirmar. Archivo Promo.",
        "Working on a paper sculpture in the workshop. Probable same session (Photoshop metadata: 26 November 2011). Photographer credit to be confirmed. Promo archive.",
        "Bei der Arbeit an einer Papierskulptur in der Werkstatt. Wahrscheinlich dieselbe Sitzung (Photoshop-Metadaten: 26. November 2011). Fotocredit zu bestätigen. Promo-Archiv.")),
    ('artista-papel', 'Fernando Pérez Molinari', T(
        "Preparando papel en el taller. La fecha no consta en el archivo. Crédito fotográfico por confirmar. Archivo Promo.",
        "Preparing paper in the workshop. The file has no date. Photographer credit to be confirmed. Promo archive.",
        "Beim Vorbereiten von Papier in der Werkstatt. Die Datei enthält kein Datum. Fotocredit zu bestätigen. Promo-Archiv.")),
    ('artista-taller-2', 'Fernando Pérez Molinari', T(
        "Trabajando el alambre. Fecha de la cámara (Panasonic DMC-TZ10): 24 de noviembre de 2011. La otra persona y el lugar no están identificados en el archivo. Crédito fotográfico por confirmar. Archivo Promo.",
        "Working with wire. Camera date (Panasonic DMC-TZ10): 24 November 2011. The other person and the place are not identified in the archive. Photographer credit to be confirmed. Promo archive.",
        "Bei der Arbeit mit Draht. Kameradatum (Panasonic DMC-TZ10): 24. November 2011. Die zweite Person und der Ort sind im Archiv nicht identifiziert. Fotocredit zu bestätigen. Promo-Archiv.")),
    ('artista-estudio-2019a', 'Fernando Pérez Molinari', T(
        "En el taller, entre esculturas de papel. Selfie (cámara frontal de un iPhone SE). Fecha de la cámara: 24 de septiembre de 2019. Archivo Promo.",
        "In the workshop, among paper sculptures. Selfie (iPhone SE front camera). Camera date: 24 September 2019. Promo archive.",
        "In der Werkstatt, zwischen Papierskulpturen. Selfie (Frontkamera eines iPhone SE). Kameradatum: 24. September 2019. Promo-Archiv.")),
    ('artista-estudio-2019b', 'Fernando Pérez Molinari', T(
        "Con una figura de papel en el taller. Selfie (iPhone SE). Fecha de la cámara: 1 de octubre de 2019. Archivo Promo.",
        "With a paper figure in the workshop. Selfie (iPhone SE). Camera date: 1 October 2019. Promo archive.",
        "Mit einer Papierfigur in der Werkstatt. Selfie (iPhone SE). Kameradatum: 1. Oktober 2019. Promo-Archiv.")),
  ], wide=True)}
 {src('promo')}
 <div class="grid g2" style="margin-bottom:70px">
  <div class="card reveal"><h4>{T("Nombre y nombres de trabajo","Name and working names","Name und Arbeitsnamen")}</h4>
   <p>{T("Fernando Pérez Molinari (también escrito «Fernando Perez»). Según su CV, en 2002 empezó a hacer esculturas de luz bajo el nombre <em>Noktiluca / Noctiluca</em>, y ha firmado con ese nombre exposiciones y proyectos, a menudo con la escultora Daniela Duarte (Lima). La propuesta actual de instalaciones escultóricas y de escena la presenta a su propio nombre.","Fernando Pérez Molinari (also written “Fernando Perez”). According to his CV, in 2002 he began making sculptures of light under the name <em>Noktiluca / Noctiluca</em>, and that name appears in exhibition and project titles, often with the sculptor Daniela Duarte (Lima). He now presents the current proposal of sculptural installations and stage work under his own name.","Fernando Pérez Molinari (auch „Fernando Perez“). Laut Lebenslauf begann er 2002 unter dem Namen <em>Noktiluca / Noctiluca</em>, Lichtskulpturen zu schaffen; der Name steht in Ausstellungs- und Projekttiteln, oft mit der Bildhauerin Daniela Duarte (Lima). Den jetzigen Vorschlag skulpturaler Installationen und Bühnenarbeit stellt er unter seinem eigenen Namen vor.")}</p>{src('ck','cv','bk15')}</div>
  <div class="card reveal"><h4>{T("Formación","Education","Ausbildung")}</h4>
   <p>{T("Bachiller en Artes Plásticas (pintura), Pontificia Universidad Católica del Perú. En 1997 inicia una formación en educación artística.","Bachelor in Fine Arts (painting), Pontificia Universidad Católica del Perú. In 1997 he begins training in art education.","Bachelor in Bildender Kunst (Schwerpunkt Malerei), Pontificia Universidad Católica del Perú. 1997 beginnt er eine Ausbildung zum Kunstpädagogen.")}</p>{src('ck','aib','cv')}</div>
  <div class="card reveal"><h4>{T("Palabras clave de su obra","Keywords of his work","Schlagwörter seiner Arbeit")}</h4>
   <p><span class="pill">Geschichten aus Licht</span><span class="pill">Historias de luz</span><span class="pill">Sculptures of light</span><span class="pill">Figurentheater</span><span class="pill">Lichtfiguren</span><span class="pill">Puppet theater</span><span class="pill">Light art</span></p>
   <p class="small mute">{T("Son los términos y hashtags que él mismo usa en sus publicaciones y textos.","These are the terms and hashtags he himself uses in his posts and texts.","Das sind die Begriffe und Hashtags, die er selbst in Beiträgen und Texten verwendet.")}</p>{src('ig','cv')}</div>
  <div class="card reveal"><h4>{T("Personas y espacios con los que ha trabajado","People and venues he has worked with","Menschen und Orte, mit denen er gearbeitet hat")}</h4>
   <p class="small">Daniela Duarte · Luise Grell («FoKo») · Stephanie Day («TEMPO») · Daniela Hurgin-Lungeanu · Tabea Langmann · Pantelis Sabaliotis · Jennifer Jefka · Laurie Randolph · Horst Luzian Becker · Vanessa Troya · Javier Vela · Daniela Lungeanu · Dr. Katia David ({T("curadora","curator","Kuratorin")}) · Bert Herden · Ronald Spratte ({T("fotógrafos","photographers","Fotografen")}) · Galerie Wedding · Wassergalerie · Kultur-Club Westend · WerkStadt · Theaterhaus Mitte · ACUD · Filmpark Babelsberg · Charité · Cáritas · MUS-E · TUKI · Banda Internationale · Ankerplatz e. V.</p>{src('cv','cv22','aib','lg','mail15','promo')}</div>
 </div>
 <div class="eyebrow">{T("Cronología","Timeline","Zeitleiste")}</div>
 <div class="tl">{tl}</div>
 <div class="draftbox reveal"><p>{DRAFT}</p>{P("Faltan por completar con Fernando: premios y becas (no se encontró ninguno en fuentes públicas), colecciones y obras vendidas, medidas, técnica y precios, y créditos de algunas fotos. Los proyectos de 2019 a 2024 que figuran en su biografía de 2022 y en su archivo Promo ya están incorporados.","To be completed with Fernando: awards and grants (none found in public sources), collections and sold works, sizes, technique and prices, and credits for some photographs. Projects from 2019 to 2024 that appear in his 2022 biography and his Promo archive are now included.","Mit Fernando zu ergänzen: Preise und Stipendien (in öffentlichen Quellen keine gefunden), Sammlungen und verkaufte Werke, Maße, Technik und Preise sowie Credits einiger Fotos. Die Projekte von 2019 bis 2024 aus seiner Biografie 2022 und seinem Promo-Archiv sind jetzt aufgenommen.")}</div>
</div></section>'''
