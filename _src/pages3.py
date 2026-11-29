# -*- coding: utf-8 -*-
from lib import *
from gallery import *
from content import *
from pages1 import video_block
from pages2 import pgal
import html as H, os

def strip_tiles(ns):
    return '<div class="mason strip" data-lbgroup>'+''.join(tile(BYN[n]) for n in ns if n in BYN)+'</div>'

def project(pid, kicker, title, body, facts, media, links):
    fx=''.join(f'<dt>{tt(a)}</dt><dd>{tt(b)}</dd>' for a,b in facts)
    return f'''<article class="proj" id="{pid}">
<div class="proj-m">{media}</div>
<div class="proj-t"><div class="eyebrow">{tt(kicker)}</div><h3>{title}</h3>{body}<dl class="d">{fx}</dl>
<p class="actions">{links}</p></div>
</article>'''

def escena():
    babels=[n for n in (15,36,39,58) if n in BYN]
    wed_c=f'<b>NOCTILUCA – Geschichten aus Licht</b><span>Galerie Wedding, 2012</span><span>{photo_credit(BH)}</span>'
    wed_media=f'<figure data-lbgroup><a data-lb href="{big("img/p/wedding-1.jpg")}" data-cap="{esc(wed_c)}" aria-label="{esc(T("Ampliar","Enlarge","Vergrößern")+": Galerie Wedding 2012")}">{img("img/p/wedding-1.jpg", T("Vista de la exposición «NOCTILUCA – Geschichten aus Licht», Galerie Wedding, 2012","Exhibition view, “NOCTILUCA – Geschichten aus Licht”, Galerie Wedding, 2012","Ausstellungsansicht „NOCTILUCA – Geschichten aus Licht“, Galerie Wedding, 2012"), "(max-width:900px) 92vw, 40vw")}</a><figcaption>Galerie Wedding, 2012 · {photo_credit(BH)}</figcaption></figure>'
    foko_media=f'<blockquote class="sm">{T("Un walking act que mezcla movimiento, arte de la máscara e interacción sutil para convertir lugares cotidianos en escenarios de fantasía.","A walking act that mixes movement, mask art and subtle interaction to turn everyday places into stages of fantasy.","Ein Walking-Act, der Bewegung, Maskenkunst und subtile Interaktion verbindet und alltägliche Orte in Bühnen der Fantasie verwandelt.")}<cite>Luise Grell · FoKo</cite></blockquote>'
    papo_media=f'<blockquote class="sm" lang="de">Dies ist kein Licht, das man besitzen kann. Dies ist ein Licht zum Teilen.<cite>{T("«Papo und das Licht», guion de Fernando Pérez Molinari","“Papo und das Licht”, script by Fernando Pérez Molinari","„Papo und das Licht“, Skript von Fernando Pérez Molinari")}</cite></blockquote><p class="small mute">{T("«Esta no es una luz que se pueda poseer. Es una luz para compartir.»","“This is not a light one can possess. It is a light for sharing.”","")}</p>'
    cards=''.join([
     project('foko',('Festivales y espacio público','Festivals and public space','Festivals und öffentlicher Raum'),'FoKo · Walking-Act',
       P('Colaboración de Fernando Pérez Molinari con Luise Grell: un walking act, con figuras de Fernando. La luz se comparte en forma corporal, en movimiento, entre el público.','Fernando Pérez Molinari’s collaboration with Luise Grell: a walking act, with Fernando’s figures. Light is shared in bodily form, in motion, among the audience.','Die Zusammenarbeit von Fernando Pérez Molinari mit Luise Grell: ein Walking-Act, mit Figuren von Fernando. Licht wird in körperlicher Form, in Bewegung, mit dem Publikum geteilt.'),
       [(('Papel de Fernando','Fernando’s role','Fernandos Rolle'),('Figuras e interpretación','Figures and performance','Figuren und Spiel')),
        (('Con','With','Mit'),'Luise Grell'),
        (('Presentaciones','Performances','Auftritte'),('Lichterfest Lettplatz, Berlín (noviembre de 2023) · Subardo Festival, Luppa (agosto de 2025)','Lichterfest Lettplatz, Berlin (November 2023) · Subardo Festival, Luppa (August 2025)','Lichterfest Lettplatz, Berlin (November 2023) · Subardo Festival, Luppa (August 2025)')),
        (('Duración','Duration','Dauer'),('De 30 minutos a 3 horas','30 minutes to 3 hours','30 Minuten bis 3 Stunden'))],
       foko_media,
       f'<a class="btn" href="{ask("escena","FoKo Walking-Act")}">{T("Consultar por FoKo","Ask about FoKo","Zu FoKo anfragen")}</a> <a href="{SRC["lg"][1]}" target="_blank" rel="noopener">luisegrell.de ↗</a>'),
     project('papo',('Teatro de figuras','Figure theatre','Figurentheater'),'Papo und das Licht',
       P('Papo es un personaje de una obra de teatro de luz: un joven marinero que quiere ser héroe y emprende un largo viaje por el mar.','Papo is a character from a light-theatre piece: a young sailor who wants to become a hero and sets out on a long journey across the sea.','Papo ist eine Figur aus einem Lichttheaterstück: ein junger Seemann, der ein Held werden will und eine lange Reise über das Meer antritt.'),
       [(('Papel de Fernando','Fernando’s role','Fernandos Rolle'),('Idea, creación y dirección','Idea, creation and direction','Idee, Kreation und Regie')),
        (('Lugar','Venue','Ort'),'Filmpark Babelsberg, Potsdam'),
        (('Funciones','Performances','Aufführungen'),('2019: julio (Märchenhaftes Kinderfest, Alternative Volksbühnen-Gipfel) y agosto (Caligarihalle, Familienfest)','2019: July (Märchenhaftes Kinderfest, Alternative Volksbühnen-Gipfel) and August (Caligarihalle, Familienfest)','2019: Juli (Märchenhaftes Kinderfest, Alternative Volksbühnen-Gipfel) und August (Caligarihalle, Familienfest)')),
        (('Idioma','Language','Sprache'),('Alemán','German','Deutsch'))],
       papo_media,
       f'<a class="btn" href="{ask("escena","Papo und das Licht")}">{T("Consultar por esta pieza","Ask about this piece","Zu diesem Stück anfragen")}</a>'),
     project('galerie-wedding',('Talleres para escuelas','Workshops for schools','Workshops für Schulen'),T('Papel, alambre y luz · Galerie Wedding','Paper, wire and light · Galerie Wedding','Papier, Draht und Licht · Galerie Wedding'),
       P('Durante su exposición «NOCTILUCA – Geschichten aus Licht» (Galerie Wedding, Berlín, 2012–2013) se realizaron talleres para escuelas, con el apoyo del Bezirkskulturfonds Mitte. Los objetos creados en ellos se mostraron el 21 de diciembre de 2012 en una función de teatro de luz preparada para la ocasión. También hubo talleres abiertos para jóvenes y adultos.','During his exhibition “NOCTILUCA – Geschichten aus Licht” (Galerie Wedding, Berlin, 2012–2013), workshops for schools took place, funded by the Bezirkskulturfonds Mitte. The objects made in them were shown on 21 December 2012 in a light-theatre performance rehearsed for the occasion. There were also open workshops for young people and adults.','Während seiner Ausstellung „NOCTILUCA – Geschichten aus Licht“ (Galerie Wedding, Berlin, 2012–2013) fanden Workshops für Schulen statt, gefördert vom Bezirkskulturfonds Mitte. Die dabei entstandenen Objekte wurden am 21. Dezember 2012 in einer eigens einstudierten Lichttheater-Aufführung gezeigt. Außerdem gab es offene Workshops für Jugendliche und Erwachsene.'),
       [(('Papel de Fernando','Fernando’s role','Fernandos Rolle'),('Artista; talleres para escuelas','Artist; workshops for schools','Künstler; Workshops für Schulen')),
        (('Curadora','Curator','Kuratorin'),'Dr. Katia David'),
        (('Apoyo','Support','Förderung'),('Bezirkskulturfonds Mitte; patrocinio de la Embajada del Perú','Bezirkskulturfonds Mitte; patronage of the Embassy of Peru','Bezirkskulturfonds Mitte; Schirmherrschaft der Botschaft von Peru')),
        (('Fechas','Dates','Daten'),('16 de noviembre de 2012 – 12 de enero de 2013','16 November 2012 – 12 January 2013','16. November 2012 – 12. Januar 2013'))],
       wed_media,
       f'<a class="btn" href="{ask("taller","Papel, alambre y luz")}">{T("Consultar por un taller","Ask about a workshop","Zu einem Workshop anfragen")}</a> <a href="{SRC["aib"][1]}" target="_blank" rel="noopener">art-in-berlin.de ↗</a>'),
    ])
    rows=[
     ('2021','FOKO Figurentheaterprojekt','Luise Grell'),
     ('2021','TEMPO Tanz- und Figurentheater','Stephanie Day'),
     ('2019',f'«Papo und das Licht» {T("y otras historias","and other stories","und andere Geschichten")}',f'{T("Idea, creación y dirección","Idea, creation and direction","Idee, Kreation und Regie")}: Fernando Pérez Molinari · Filmpark Babelsberg'),
     ('2018','Feldkunst Festival — «Ecos de Luz»; «On/Off, Lights Stories»; «An/Aus. Geschichten aus Licht»',T('Tempelhofer Feld · ACUD Theater · Theaterhaus Mitte, Berlín','Tempelhofer Feld · ACUD Theater · Theaterhaus Mitte, Berlin','Tempelhofer Feld · ACUD Theater · Theaterhaus Mitte, Berlin')),
     ('2016',T('Karneval der Kulturen; «Leila»','Karneval der Kulturen; “Leila”','Karneval der Kulturen; „Leila“'),'Tabea Langmann · Kultur Werkstadt Berlin'),
     ('2014','Ritmos de Luz II','Daniela Lungeanu, Javier Vela · Kultur Werkstatt Berlin'),
     ('2013',T("La revuelta de la liebre mágica (cuento de Ariel Dorfman)","The revolt of the magic hare (fairy tale by Ariel Dorfman)","Der Aufstand des magischen Hasen (Märchen von Ariel Dorfman)"),f'Vanessa Troya (Volksbühne) · {T("con alumnos de la Peter-Petersen-Schule","with pupils of the Peter-Petersen-Schule","mit Schülern der Peter-Petersen-Schule")}'),
     ('2013',f'Elenas Heimliches Licht · Call of the Light / Ruf des Lichtes','Spandau · Kunst im Kiez, Charlottenburg · Teufelsberg'),
     ('2012','Der magische Garten','Wilhelm-Hauff-, Erika-Mann- und Carl-Kraemer-Grundschule, KiTa Roko'),
     ('2011',T("El tesoro del bosque (Der Schatz des Waldes)","The treasure of the forest (Der Schatz des Waldes)","Der Schatz des Waldes"),'Dietrich-Bonhoeffer-Schule, Fachschule für Sozialwesen, Berlin-Teltow'),
     ('2010',T("«El cumpleaños» (estreno mundial, Fráncfort); «Génesis, una pequeña interrupción en la creación»","“Der Geburtstag” (world premiere, Frankfurt); “Genesis, a small interruption in creation”","„Der Geburtstag“ (Uraufführung, Frankfurt); „Genesis, eine kleine Unterbrechung in der Schöpfung“"),'Jennifer Jefka · World Festival of Puppet Schools, St. Petersburg · Schule Am Gartenfeld'),
     ('2009','See Suite · Traumfänger','Laurie Randolph, Jennifer Jefka · Horst Luzian Becker'),
    ]
    trows=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in rows)
    wrows=[
     ('2024',T("Talleres de Pascua de Caritas: esculturas de arcilla y juegos musicales, 25 y 26 de marzo de 2024, Alt-Lietzow 31, Berlín.","Caritas Easter workshops: clay sculptures and musical games, 25 and 26 March 2024, Alt-Lietzow 31, Berlin.","Caritas-Osterferienworkshops: Tonskulpturen und musikalische Spiele, 25. und 26. März 2024, Alt-Lietzow 31, Berlin.")),
     ('2021',T("Talleres de figuras de papel y alambre, Tag des offenen Denkmals, Badingen","Paper-and-wire figure workshops, Tag des offenen Denkmals, Badingen","Workshops zu Papier-Draht-Figuren, Tag des offenen Denkmals, Badingen")),
     ('2020–2022','TUKI (Theater in Kindergärten)'),
     ('2019','Menuhin Foundation / MUS-E Deutschland e. V.'),
     ('2018',f'META — Minorities Education Through Art, La Spezia ({T("Italia","Italy","Italien")}) · {T("Taller de títeres para la Banda Internationale, Dresde (MUS-E)","Puppetry workshop for the Banda Internationale, Dresden (MUS-E)","Puppenspiel-Workshop für die Banda Internationale, Dresden (MUS-E)")}'),
     ('2016–2017','MUS-E: Kurt-Tucholsky-Grundschule, Carl-Kraemer-Grundschule'),
     ('2014',f'Jugend im Museum · Talent Campus Neukölln · {T("Talleres «Licht als Individuum», Galerie Wedding","“Licht als Individuum” workshops, Galerie Wedding","Workshops „Licht als Individuum“, Galerie Wedding")}'),
     ('2013','«LICHT! Gestalten an der Schwelle zwischen Hell und Dunkel» (Jugend im Museum e. V.) · Kinder Kultur Monat'),
     ('2012–2013',T("Talleres escolares y talleres abiertos para jóvenes y adultos en la Galerie Wedding, con el apoyo del Bezirkskulturfonds y el Bezirksamt Mitte","School workshops and open workshops for young people and adults at Galerie Wedding, funded by the Bezirkskulturfonds and Bezirksamt Mitte","Schulworkshops und offene Workshops für Jugendliche und Erwachsene in der Galerie Wedding, gefördert durch Bezirkskulturfonds und Bezirksamt Mitte")),
     ('2012',T("Ángeles (Diakonie)","Angels (Diakonie)","Engel (Diakonie)")),
     ('2005–2011',T("Dirección de proyectos en escuelas primarias y de educación especial de Berlín (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró, entre otras).","Project lead at primary and special-needs schools in Berlin (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró and others).","Projektleitung an Berliner Grund- und Sonderschulen (Dietrich-Bonhoeffer-Schule, Robert-Reinick-Grundschule, Schule Am Gartenfeld, Europa-Schule Joan Miró u. a.).")),
     ('1996–2003',T("Docencia de arte en el Perú; murales en Lima (2003); clases libres y talleres (1998–2003)","Art teaching in Peru; murals in Lima (2003); open classes and workshops (1998–2003)","Kunstunterricht in Peru; Wandmalereien in Lima (2003); freie Kurse und Workshops (1998–2003)")),
    ]
    wtab=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in wrows)
    aa=[('spratte-054','Ronald Spratte'),('spratte-077','Ronald Spratte'),('thm-dyv','Ronald Spratte'),('thm-dyv0','Ronald Spratte'),('acud-1',None)]
    aag=''
    for n,cr in aa:
        rel=f'img/p/{n}.jpg'
        c=f'<b>An/Aus. Geschichten aus Licht</b><span>Theaterhaus Mitte / ACUD, 2018</span><span>{photo_credit(cr)}</span>'
        aag+=f'<a data-lb href="{big(rel)}" data-cap="{esc(c)}" aria-label="{esc(T("Ampliar","Enlarge","Vergrößern")+": An/Aus 2018")}">{img(rel,"An/Aus. Geschichten aus Licht, 2018","(max-width:600px) 46vw, 220px")}</a>'
    return head(T("Escena y talleres","Stage & workshops","Bühne & Workshops"),T("Teatro de luz, performance y talleres","Light theatre, performance and workshops","Lichttheater, Performance und Workshops"),
     T("Las figuras de Fernando no solo se exponen: actúan. En festivales, teatros, escuelas y hospitales.","Fernando’s figures are not only exhibited: they perform. At festivals, in theatres, schools and hospitals.","Fernandos Figuren werden nicht nur ausgestellt: Sie spielen. Auf Festivals, in Theatern, Schulen und Krankenhäusern."))+f'''
<section class="tight" aria-labelledby="h-proj"><div class="wrap">
 <h2 class="eyebrow" id="h-proj">{T("Tres proyectos","Three projects","Drei Projekte")}</h2>
 {cards}
</div></section>

<section><div class="wrap">
 <h2 class="eyebrow">Geschichten aus Licht</h2>
 <div class="grid g2">
  <div>{P("Instalaciones y teatro de luz, con o sin actores. Con este título presentó «Noctiluca – Geschichten aus Licht» (Galerie Wedding, 2012–2013) y «An/Aus. Geschichten aus Licht» (Theaterhaus Mitte, 2018).","Installations and light theatre, with or without actors. Under this title he presented “Noctiluca – Geschichten aus Licht” (Galerie Wedding, 2012–2013) and “An/Aus. Geschichten aus Licht” (Theaterhaus Mitte, 2018).","Installationen und Lichttheater, mit oder ohne Schauspieler. Unter diesem Titel zeigte er „Noctiluca – Geschichten aus Licht“ (Galerie Wedding, 2012–2013) und „An/Aus. Geschichten aus Licht“ (Theaterhaus Mitte, 2018).")}
  {P("En 2018 presentó «An/Aus. Geschichten aus Licht» en el Theaterhaus Mitte y «On/Off, Lights Stories» en el ACUD Theater, Berlín, además de «Ecos de Luz» en el Feldkunst Festival (Tempelhofer Feld).","In 2018 he presented “An/Aus. Geschichten aus Licht” at Theaterhaus Mitte and “On/Off, Lights Stories” at ACUD Theater, Berlin, as well as “Ecos de Luz” at the Feldkunst Festival (Tempelhofer Feld).","2018 zeigte er „An/Aus. Geschichten aus Licht“ im Theaterhaus Mitte und „On/Off, Lights Stories“ im ACUD Theater, Berlin, sowie „Ecos de Luz“ beim Feldkunst Festival (Tempelhofer Feld).")}</div>
  <div><div class="pgal" data-lbgroup>{aag}</div><p class="small mute">{T("Fotos: Ronald Spratte (Theaterhaus Mitte, 16 de julio de 2018) y fotogramas de vídeo.","Photos: Ronald Spratte (Theaterhaus Mitte, 16 July 2018) and video stills.","Fotos: Ronald Spratte (Theaterhaus Mitte, 16. Juli 2018) und Video-Standbilder.")}</p></div>
 </div>
</div></section>

<section id="eclipse" class="band"><div class="wrap">
 <h2 class="eyebrow">Elena · Eclipse</h2>
 <div class="grid g2">
  <div>
   {P("De la obra de teatro de figuras de luz «Elenas Heimliches Licht» (2013, al aire libre en Spandau) nace el personaje <em>Eclipse</em>, que más tarde actuó en las «Horrornächte» del Filmpark Babelsberg. Su monólogo, escrito por Fernando:","The character <em>Eclipse</em> was born from the light-figure play “Elenas Heimliches Licht” (2013, open air in Spandau) and later performed in the “Horrornächte” at Filmpark Babelsberg. His monologue, written by Fernando:","Aus dem Lichtfiguren-Stück „Elenas Heimliches Licht“ (2013, unter freiem Himmel in Spandau) entstand die Figur <em>Eclipse</em>, die später bei den „Horrornächten“ im Filmpark Babelsberg auftrat. Ihr Monolog, geschrieben von Fernando:")}
   <blockquote class="sm">{T("Sabes exactamente quién soy. Porque tú me creaste, soy parte de ti… Soy yo, mi querida Elena, lo que creció en la sombra del olvido y la indiferencia… ¡el eclipse solar de tus sueños!","You know exactly who I am. Because you created me, I am part of you… It's me, my dear Elena, that which grew in the shadow of forgetfulness and indifference… the solar eclipse of your dreams!","Du weißt genau, wer ich bin. Weil du mich erschaffen hast, bin ich ein Teil von dir … Ich bin es, meine liebe Elena, was im Schatten des Vergessens und der Gleichgültigkeit gewachsen ist … die Sonnenfinsternis deiner Träume!")}
   <cite>Fernando Pérez Molinari{T(" (traducido del inglés)",""," (aus dem Englischen)")}</cite></blockquote>
   <p><a href="https://www.instagram.com/p/B9gT4knImPs/" target="_blank" rel="noopener">{T("Ver el vídeo de Eclipse en Instagram","Watch the Eclipse video on Instagram","Eclipse-Video auf Instagram ansehen")} ↗</a></p>
  </div>
  <div>{pgal(('eclipse-1','eclipse-2'), ('El eclipse en blanco','El eclipse en blanco','El eclipse en blanco'), None, '(max-width:600px) 46vw, 280px')}<p class="small mute">{T("El eclipse en blanco · fotogramas de vídeo","El eclipse en blanco · video stills","El eclipse en blanco · Video-Standbilder")}</p></div>
 </div>
 <h3 style="margin-top:50px">Filmpark Babelsberg · Horrornächte</h3>
 {P("Sus figuras, y él mismo como intérprete, en las «Horrornächte» del Filmpark Babelsberg, Potsdam, con Daniela Hurgin-Lungeanu y Amos Singarella.","His figures, and he himself as a performer, at the “Horrornächte” at Filmpark Babelsberg, Potsdam, with Daniela Hurgin-Lungeanu and Amos Singarella.","Seine Figuren, und er selbst als Darsteller, bei den „Horrornächten“ im Filmpark Babelsberg, Potsdam, mit Daniela Hurgin-Lungeanu und Amos Singarella.")}
 {strip_tiles(babels)}
</div></section>

<section><div class="wrap">
 <h2 class="eyebrow">{T("Obras de teatro y proyectos escénicos","Theatre pieces and stage projects","Theaterstücke und Bühnenprojekte")}</h2>
 <div class="tablewrap"><table><thead><tr><th>{T("Año","Year","Jahr")}</th><th>{T("Título / proyecto","Title / project","Titel / Projekt")}</th><th>{T("Con / lugar","With / venue","Mit / Ort")}</th></tr></thead><tbody>{trows}</tbody></table></div>
</div></section>

<section class="band" id="talleres"><div class="wrap">
 <h2 class="eyebrow">{T("Talleres y educación","Workshops and education","Workshops und Bildung")}</h2>
 <div class="grid g2" style="margin-bottom:34px">
  <div class="card"><h3>{T("Con niños y en el hospital","With children and in hospital","Mit Kindern und im Krankenhaus")}</h3>
  {P("Desde 2015 Fernando visita como titiritero a niños en la Charité (Campus Virchow), con el servicio ambulatorio de hospicio infantil y visitas a familias de Caritas.","Since 2015 Fernando has visited children at the Charité (Campus Virchow) as a puppeteer, with the Caritas outpatient children’s hospice and family visiting service.","Seit 2015 besucht Fernando als Puppenspieler Kinder an der Charité (Campus Virchow), mit dem Ambulanten Kinderhospiz- und Familienbesuchsdienst der Caritas.")}
  <p class="small"><a href="{u('acompanar')}">{T("Acompañar con el arte","Art and Companionship","Kunst als Begleitung")} →</a> · <a href="{SRC['caritas'][1]}" target="_blank" rel="noopener">Caritas Berlin ↗</a></p></div>
  <div class="card"><h3>{T("Talleres","Workshops","Workshops")}</h3>
  {P("Talleres de figuras de papel, alambre y luz en escuelas, museos y otros espacios, para niños, jóvenes y adultos.","Workshops on figures of paper, wire and light in schools, museums and other venues, for children, young people and adults.","Workshops zu Figuren aus Papier, Draht und Licht in Schulen, Museen und anderen Orten, für Kinder, Jugendliche und Erwachsene.")}
  <p><a class="btn" href="{ask('taller')}">{T("Consultar por un taller","Ask about a workshop","Zu einem Workshop anfragen")}</a></p></div>
 </div>
 <div class="tablewrap"><table><thead><tr><th>{T("Año","Year","Jahr")}</th><th>{T("Proyecto","Project","Projekt")}</th></tr></thead><tbody>{wtab}</tbody></table></div>
 <p style="margin-top:26px" class="small">{T("Documentación en vídeo","Video documentation","Videodokumentation")}: <a href="{SRC['yt1'][1]}" target="_blank" rel="noopener">YouTube 1 ↗</a> · <a href="{SRC['yt2'][1]}" target="_blank" rel="noopener">YouTube 2 ↗</a> · <a href="https://www.mus-e.de/international/" target="_blank" rel="noopener">MUS-E ↗</a></p>
</div></section>'''

# ---------------------------------------------------------------- PRESS
PDFS=[('es','catalogo-es.pdf','Catálogo','Español'),('en','catalogue-en.pdf','Catalogue','English'),('de','katalog-de.pdf','Katalog','Deutsch')]
def mb(path):
    try: return f'{os.path.getsize(path)/1e6:.1f} MB'.replace('.',',' if LANG in ('es','de') else '.')
    except OSError: return ''

def prensa():
    def row(date,outlet,title,link,note=''):
        a=f'<a href="{link}" target="_blank" rel="noopener">{H.escape(title)} ↗</a>' if link else f'<cite>{H.escape(title)}</cite>'
        n=f' <span class="small mute">{tt(note)}</span>' if note else ''
        return f'<tr><td class="nw">{date}</td><td>{outlet}</td><td>{a}{n}</td></tr>'
    ARCH=('(archivo web)','(web archive)','(Webarchiv)')
    TRANS=('(entrevista; transcripción)','(interview; transcript)','(Interview; Transkript)')
    rows=''.join([
     row('13.09.2021','Märkischer Zeitungsverlag / Oranienburger Generalanzeiger','Lichtskulpturen in Badingen',SRC['bad'][1],('(reproducido en un blog)','(reprinted on a blog)','(in einem Blog wiedergegeben)')),
     row('2015','f-mp.de','LASERLINE bringt Papier zum Leuchten (Berlin leuchtet)',SRC['laser'][1]),
     row('02/2015','Blog Klausenerplatz-Kiez','Strahlende Geschichten in Schloss Charlottenburg …',SRC['bk15'][1]),
     row('03.09.2013','Berliner Woche (Spandau)','Peruanischer Künstler zieht durch Spandau',None),
     row('15.12.2012','Weddingweiser','„Galerie Wedding“: Geschichten aus Licht','https://web.archive.org/web/20121218092454/http://weddingweiser.wordpress.com/2012/12/15/galerie-wedding-geschichten-aus-licht/',ARCH),
     row('12/2012','BVG Plus','Licht im Dunkeln',None),
     row('20.11.2012','Diplomacia Pública Perú','Esculturas iluminadas de papel y …',SRC['dpp'][1]),
     row('11/2012','art-in-berlin.de','„Noctiluca“ – Geschichten aus Licht (Galerie Wedding)',SRC['aib'][1]),
     row('24.06.2012','rbb · Theodor','Theodor-Tipps: Meeresleuchten – Skulpturen aus Papier',SRC['rbb12'][1],ARCH),
     row('15.02.2012','Deutsche Welle · «Alemania con acento»','Nuevo país, nueva vida',SRC['dw'][1],TRANS),
     row('2012','meeting.basel.com','Das Lächeln am Fusse der Leiter',None),
     row('2012','nord-berliner.de','Wedding',None),
     row('18.11.2011','Der Tagesspiegel','Das Sein im schönen Schein','https://web.archive.org/web/20130729164622/http://www.tagesspiegel.de/zeitung/das-sein-im-schoenen-schein/5863106.html',ARCH),
     row('03.11.2011','charlottenburger-kiez.de','Ausstellung Fernando Pérez Molinari. Lichtfiguren',SRC['ck'][1]),
    ])
    feat=[
     ('Galerie Wedding · art-in-berlin.de','„Noctiluca“ – Geschichten aus Licht',T('La ficha de la exposición de 2012–2013: esculturas de luz, talleres escolares y teatro de luz.','The listing of the 2012–2013 exhibition: sculptures of light, school workshops and light theatre.','Der Eintrag zur Ausstellung 2012–2013: Lichtskulpturen, Schulworkshops und Lichttheater.'),SRC['aib'][1]),
     ('Caritas Berlin','„Die Kinder geben einem so viel Freude zurück“',T('Reportaje sobre su trabajo como titiritero con niños gravemente enfermos.','A feature on his work as a puppeteer with seriously ill children.','Eine Reportage über seine Arbeit als Puppenspieler mit schwer kranken Kindern.'),SRC['caritas'][1]),
     ('Deutsche Welle · Alemania con acento (2012)',T('Entrevista: «Nuevo país, nueva vida»','Interview: “Nuevo país, nueva vida”','Interview: „Nuevo país, nueva vida“'),T('Transcripción de la entrevista radial, en español.','Transcript of the radio interview, in Spanish.','Transkript des Radiointerviews, auf Spanisch.'),SRC['dw'][1]),
    ]
    fcards=''.join(f'<a class="card press" href="{l}" target="_blank" rel="noopener"><h4>{o}</h4><h3>{t}</h3><p class="small">{d}</p><span class="small">{T("Leer","Read","Lesen")} ↗</span></a>' for o,t,d,l in feat)
    dl=''
    for l,f,lab,lname in PDFS:
        size=mb(os.path.join(ROOT,'assets','pdf',f))
        dl+=f'<li><a href="/assets/pdf/{f}" hreflang="{l}" type="application/pdf" download>{lab} ({lname}) · PDF</a> <span class="small mute">{T("borrador","draft","Entwurf")} {CATALOG_VERSION} · {size}</span></li>'
    pres=[
     ('Instagram','@fernando_perez_molinari',INSTAGRAM,T("Perfil del artista.","The artist’s profile.","Profil des Künstlers.")),
     ('Wald Galerie Ferch','Fernando Pérez Molinari',SRC['wgf'][1],T("Página de la galería sobre el artista.","Gallery page on the artist.","Seite der Galerie über den Künstler.")),
     ('Luise Grell','FoKo Walking-Act',SRC['lg'][1],T("Página del proyecto.","Project page.","Projektseite.")),
     ('MUS-E Deutschland','Kurt-Tucholsky-Grundschule',SRC['muse'][1],T("Proyectos escolares 2016–2017.","School projects 2016–2017.","Schulprojekte 2016–2017.")),
     ('YouTube',T('Documentación en vídeo 1','Video documentation 1','Videodokumentation 1'),SRC['yt1'][1],''),
     ('YouTube',T('Documentación en vídeo 2','Video documentation 2','Videodokumentation 2'),SRC['yt2'][1],''),
    ]
    prow=''.join(f'<tr><td>{a}</td><td><a href="{l}" target="_blank" rel="noopener">{t} ↗</a></td><td>{d}</td></tr>' for a,t,l,d in pres)
    return head(T("Prensa","Press","Presse"),T("Prensa y descargas","Press and downloads","Presse und Downloads"),
      T("Artículos, entrevistas y material para descargar.","Articles, interviews and material to download.","Artikel, Interviews und Material zum Herunterladen."))+f'''
<section class="tight"><div class="wrap">
 <h2 class="eyebrow">{T("Destacados","Highlights","Auswahl")}</h2>
 <div class="grid g3">{fcards}</div>
</div></section>
<section id="descargas" class="band"><div class="wrap">
 <h2 class="eyebrow">{T("Descargas","Downloads","Downloads")}</h2>
 <ul class="clean dl">{dl}</ul>
 <p class="small mute">{T("Catálogo de obras, biografía, exposiciones y escena. Versión de vista previa.","Catalogue of works, biography, exhibitions and stage work. Preview version.","Werkkatalog, Biografie, Ausstellungen und Bühne. Vorschauversion.")}</p>
</div></section>
<section><div class="wrap">
 <h2 class="eyebrow">{T("Prensa y medios","Press and media","Presse und Medien")}</h2>
 <div class="tablewrap"><table><thead><tr><th>{T("Fecha","Date","Datum")}</th><th>{T("Medio","Outlet","Medium")}</th><th>{T("Título","Title","Titel")}</th></tr></thead><tbody>{rows}</tbody></table></div>
 <h3 style="margin-top:48px">{T("Reportaje de rbb (estudio)","rbb studio report","rbb-Studiobericht")}</h3>
 {P("Fotogramas de un reportaje de televisión de rbb sobre su taller y su técnica de alambre y papel.","Stills from an rbb television report on his studio and his wire-and-paper technique.","Standbilder aus einem rbb-Fernsehbericht über sein Atelier und seine Draht-und-Papier-Technik.")}
 {pgal(('rbb-1','rbb-2'), ('Reportaje de rbb, fotograma','rbb report, still','rbb-Bericht, Standbild'), None, '(max-width:600px) 46vw, 320px', credit=T('Fotograma de un reportaje de rbb','Still from an rbb report','Standbild aus einem rbb-Bericht'))}
</div></section>
<section class="band"><div class="wrap">
 <h2 class="eyebrow">{T("En la red","Online","Im Netz")}</h2>
 <div class="tablewrap"><table><thead><tr><th>{T("Sitio","Site","Seite")}</th><th>{T("Enlace","Link","Link")}</th><th>{T("Qué es","What it is","Was es ist")}</th></tr></thead><tbody>{prow}</tbody></table></div>
 <div class="qrrow"><img class="qr" src="/assets/img/docs/instagram-qr.png" alt="{T('Código QR del perfil de Instagram @fernando_perez_molinari','QR code for the Instagram profile @fernando_perez_molinari','QR-Code zum Instagram-Profil @fernando_perez_molinari')}" width="150" height="150"><p class="small mute">Instagram @fernando_perez_molinari</p></div>
</div></section>'''

# ---------------------------------------------------------------- CONTACT
def OPT(v, es,en,de, key):
    return f'<option value="{v}" data-k="{key}">{T(es,en,de)}</option>'

def contacto():
    hidden='' if FORM_ACTIVE else ' hidden'
    dis='' if FORM_ACTIVE else ' disabled'
    status=(T("El formulario de contacto todavía no está activo. Por ahora, escriba a Fernando por Instagram.","The contact form is not active yet. For now, please write to Fernando on Instagram.","Das Kontaktformular ist noch nicht aktiv. Schreiben Sie Fernando bitte vorerst auf Instagram.") if not FORM_ACTIVE else '')
    return head(T("Contacto","Contact","Kontakt"),T("Escribir a Fernando","Write to Fernando","Fernando schreiben"),
      T("Para comprar una obra, encargar una pieza, proponer una exposición, una función, un taller o un artículo.","To buy a work, commission a piece, or propose an exhibition, a performance, a workshop or an article.","Um ein Werk zu kaufen, ein Stück in Auftrag zu geben oder eine Ausstellung, eine Aufführung, einen Workshop oder einen Artikel vorzuschlagen."))+f'''
<section class="tight"><div class="wrap contact-grid">
 <div>
  <div class="status-box" role="status"{'' if not FORM_ACTIVE else ' hidden'}><p><strong>{status}</strong></p>
   <p><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @fernando_perez_molinari ↗</a></p></div>
  <p id="inq-ctx" class="small" hidden></p>
  <div id="fstatus" role="status" aria-live="polite"></div>
  <form class="contact" id="contactform" novalidate{hidden}>
  <fieldset{dis}>
   <legend class="sr">{T("Formulario de contacto","Contact form","Kontaktformular")}</legend>
   <label><span>{T("Nombre","Name","Name")}</span><input name="name" required autocomplete="name"></label>
   <label><span>{T("Correo electrónico","E-mail","E-Mail")}</span><input name="email" type="email" required autocomplete="email"></label>
   <label><span>{T("Motivo","Subject","Anliegen")}</span><select name="topic">
    {OPT("Compra / Kauf / Purchase","Comprar una obra","Buy a work","Ein Werk kaufen","obra")}
    {OPT("Encargo / Auftrag / Commission","Encargo","Commission","Auftrag","encargo")}
    {OPT("Exposición / Ausstellung / Exhibition","Exposición","Exhibition","Ausstellung","exposicion")}
    {OPT("Taller / Workshop","Taller / educación","Workshop / education","Workshop / Bildung","taller")}
    {OPT("Escena / Bühne / Stage","Teatro / performance / evento","Theatre / performance / event","Theater / Performance / Event","escena")}
    {OPT("Prensa / Presse / Press","Prensa","Press","Presse","prensa")}
    {OPT("Otro / Sonstiges / Other","Otro","Other","Sonstiges","otro")}</select></label>
   <label><span>{T("Obra o proyecto (opcional)","Work or project (optional)","Werk oder Projekt (optional)")}</span><input name="work" autocomplete="off"></label>
   <label><span>{T("Mensaje","Message","Nachricht")}</span><textarea name="message" required></textarea></label>
   <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
   <label class="chk"><input type="checkbox" name="consent" required><span>{T(f'Acepto que mis datos se usen para responder a mi mensaje (ver <a href="{u("impressum")}#datenschutz">Privacidad</a>).',f'I agree that my data is used to answer my message (see <a href="{u("impressum")}#datenschutz">Privacy</a>).',f'Ich bin einverstanden, dass meine Daten zur Beantwortung meiner Nachricht verwendet werden (siehe <a href="{u("impressum")}#datenschutz">Datenschutz</a>).')}</span></label>
   <div><button class="btn" type="submit">{T("Enviar mensaje","Send message","Nachricht senden")}</button></div>
  </fieldset>
  </form>
 </div>
 <div>
  <div class="card"><h4>{T("Correo","E-mail","E-Mail")}</h4>
   <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
   <p class="small mute">{T("Para consultas y contrataciones.","For enquiries and bookings.","Für Anfragen und Buchungen.")}</p></div>
  <div class="card" style="margin-top:22px"><h4>Instagram</h4><p><a href="{INSTAGRAM}" target="_blank" rel="noopener">@fernando_perez_molinari ↗</a></p>
   <p class="small mute">{T("Berlín, Alemania. Datos legales: ver","Berlin, Germany. Legal details: see","Berlin, Deutschland. Rechtliche Angaben: siehe")} <a href="{u('impressum')}">Impressum</a>.</p></div>
  <div class="card" style="margin-top:22px"><h4>{T("Formulario","Form","Formular")}</h4>
   {P("Los mensajes llegan a este mismo correo. También puede escribirle por Instagram.","Messages go to this same e-mail address. You can also write to him on Instagram.","Nachrichten gehen an dieselbe E-Mail-Adresse. Sie können ihm auch auf Instagram schreiben.")}</div>
 </div>
</div></section>'''

def gracias():
    return head(T("Gracias","Thank you","Danke"),T("Mensaje recibido","Message received","Nachricht erhalten"),'')+f'<section><div class="wrap"><a class="btn" href="{u("index")}">{T("Volver al inicio","Back to home","Zur Startseite")}</a></div></section>'

def fuentes():
    keys=['ig','aib','dpp','ck','bk15','dw','wgf','lg','laser','muse','caritas','bss','bad','rbb12','yt1','yt2']
    li=''.join(f'<li>{ref(k)}</li>' for k in keys if ref(k))
    return head(T("Referencias","References","Referenzen"),T("Referencias públicas","Public references","Öffentliche Referenzen"),
     T("Páginas de galerías, medios, festivales y bases de datos que documentan su trabajo.","Pages of galleries, media, festivals and databases that document his work.","Seiten von Galerien, Medien, Festivals und Datenbanken, die seine Arbeit dokumentieren."))+f'''
<section class="tight"><div class="wrap"><ul class="clean">{li}</ul></div></section>'''

def impressum():
    return head('Impressum',T("Aviso legal y privacidad","Legal notice and privacy","Impressum und Datenschutz"),'')+f'''
<section class="tight"><div class="narrow">
 <h2 class="h3">Impressum</h2>
 <p>{T("Según § 5 DDG","Pursuant to § 5 DDG","Angaben gemäß § 5 DDG")}</p>
 <p>Fernando Pérez Molinari<br>Knobelsdorffstraße 48<br>14059 Berlin<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
 <h2 class="h3" id="datenschutz" style="margin-top:50px">{T("Privacidad","Privacy","Datenschutz")}</h2>
 {TB("<p><strong>Alojamiento:</strong> GitHub Pages (GitHub Inc., EE. UU.) puede registrar direcciones IP en los registros del servidor.</p><p><strong>Tipografías:</strong> alojadas en este mismo sitio; no se cargan fuentes de terceros.</p><p><strong>Idioma:</strong> su elección de idioma se guarda solo en su navegador (localStorage); no es una cookie de seguimiento.</p><p><strong>Formulario de contacto:</strong> el formulario está activo. Nombre, correo y mensaje se envían a FormSubmit (formsubmit.co) para entregarlos por correo a Fernando. Si hay un aviso al teléfono o a WhatsApp, ese aviso solo dirá que hay un mensaje nuevo, sin su nombre, su correo ni su mensaje. Los datos solo se usan para responderle.</p><p><strong>Enlaces externos:</strong> Instagram, YouTube y otros sitios tienen sus propias políticas.</p>",
 "<p><strong>Hosting:</strong> GitHub Pages (GitHub Inc., USA) may log IP addresses in server logs.</p><p><strong>Fonts:</strong> hosted on this site; no third-party fonts are loaded.</p><p><strong>Language:</strong> your language choice is stored only in your browser (localStorage); it is not a tracking cookie.</p><p><strong>Contact form:</strong> the form is active. Name, e-mail and message are sent to FormSubmit (formsubmit.co) to deliver them by e-mail to Fernando. If a phone or WhatsApp alert is also used, it will only say that there is a new message, without your name, e-mail or message. The data is used only to reply to you.</p><p><strong>External links:</strong> Instagram, YouTube and other sites have their own policies.</p>",
 "<p><strong>Hosting:</strong> GitHub Pages (GitHub Inc., USA) kann IP-Adressen in Server-Logs speichern.</p><p><strong>Schriften:</strong> auf dieser Website gehostet; es werden keine Schriften von Dritten geladen.</p><p><strong>Sprache:</strong> Ihre Sprachwahl wird nur in Ihrem Browser gespeichert (localStorage); es ist kein Tracking-Cookie.</p><p><strong>Kontaktformular:</strong> das Formular ist aktiv. Name, E-Mail und Nachricht werden an FormSubmit (formsubmit.co) gesendet, um sie per E-Mail an Fernando zuzustellen. Wird zusätzlich eine Benachrichtigung aufs Handy oder per WhatsApp genutzt, meldet sie nur, dass eine neue Nachricht eingegangen ist – ohne Ihren Namen, Ihre E-Mail oder Ihre Nachricht. Die Daten werden nur zur Beantwortung verwendet.</p><p><strong>Externe Links:</strong> Instagram, YouTube und andere Seiten haben eigene Datenschutzrichtlinien.</p>")}
</div></section>'''

def p404():
    links=''.join(f'<a class="btn ghost" href="/{l}/" hreflang="{l}" lang="{l}">{n}</a> ' for l,n in (('es','Inicio'),('en','Home'),('de','Startseite')))
    return head('404',T("Esta luz se apagó","This light went out","Dieses Licht ist erloschen"),T("La página no existe o cambió de dirección.","The page does not exist or has moved.","Die Seite existiert nicht oder ist umgezogen."))+f'<section class="tight"><div class="wrap"><p>{links}</p></div></section>'


# ------------------------------------------------------------------ ACOMPAÑAR CON EL ARTE
ACOMP_TITLE=("Acompañar con el arte","Art and Companionship","Kunst als Begleitung")
def acompanar():
    t,url=SRC['caritas']
    return head("Fernando Pérez Molinari",T(*ACOMP_TITLE),
                T("Titiritero y acompañante de hospicio en Berlín","Puppeteer and hospice companion in Berlin","Puppenspieler und Hospizbegleiter in Berlin"))+f'''
<section class="tight"><div class="narrow">
 {P("En una sala de espera del Virchow-Klinikum de Berlín, con la guitarra a la espalda, Fernando saca uno tras otro sus títeres de mano de una bolsa y les propone a los niños una adivinanza: ¿qué animal es? Luego deja que el títere les hable. Juega con ellos, los hace asombrarse y reír. Otras veces, un niño tiene algo que contarle al muñeco. Fernando también dedica tiempo a escuchar a los padres que esperan en el pasillo.",
    "In a waiting room at Berlin’s Virchow-Klinikum, a guitar on his back, Fernando takes his hand puppets out of a bag one after another and sets the children a riddle: which animal is it? Then he lets the puppet speak to them. He plays with them and makes them marvel and laugh. At other times, a child has something to tell the puppet. Fernando also takes time to listen to the parents waiting in the corridor.",
    "In einem Wartezimmer des Berliner Virchow-Klinikums holt Fernando, die Gitarre auf dem Rücken, nacheinander seine Handpuppen aus einer Tasche und gibt den Kindern ein Rätsel auf: Welches Tier ist das? Dann lässt er die Puppe zu ihnen sprechen. Er spielt mit ihnen, bringt sie zum Staunen und zum Lachen. Manchmal hat ein Kind der Puppe etwas zu erzählen. Fernando nimmt sich auch Zeit, den Eltern zuzuhören, die auf dem Flur warten.",'lead-p')}
 {P("Como parte del servicio ambulatorio de hospicio infantil y visitas a familias de Cáritas en Berlín, Fernando ha visitado a niños en el hospital y en sus casas. Al Virchow-Klinikum acudía cada jueves, a la consulta externa y el hospital de día de oncología infantil.",
    "As part of the Caritas outpatient children’s hospice and family visiting service in Berlin, Fernando has visited children in hospital and at home. At the Virchow-Klinikum he came every Thursday to the paediatric oncology outpatient clinic and day clinic.",
    "Im Auftrag des Ambulanten Kinderhospiz- und Familienbesuchsdienstes der Caritas in Berlin hat Fernando Kinder in der Klinik und zu Hause besucht. In die kinderonkologische Ambulanz und Tagesklinik des Virchow-Klinikums kam er jeden Donnerstag.")}
 {P("Los títeres se vuelven a veces confidentes. Una vez, un niño le dijo de pronto al perro de peluche de Fernando que podía morir en cualquier momento. El perro respondió algo así como: «Sí, todos vamos en el mismo viaje».",
    "The puppets sometimes become confidants. Once, a child suddenly told Fernando’s stuffed dog that they could die at any moment. The dog answered something like: “Yes, we are all on the same journey.”",
    "Die Puppen werden manchmal zu Vertrauten. Einmal sagte ein Kind plötzlich zu Fernandos Stoffhund, es könne jeden Moment sterben. Der Hund antwortete so etwas wie: „Ja, wir sind alle auf der gleichen Reise.“")}
 {P("Para este trabajo como acompañante de hospicio se preparó durante más de un año, con un curso de formación de 140 horas y unas prácticas.",
    "He prepared for this work as a hospice companion for over a year, with a 140-hour training course and a placement.",
    "Auf seine Aufgabe als Hospizbegleiter bereitete er sich über ein Jahr lang vor, in einem 140-stündigen Ausbildungskurs und einem Praktikum.")}
 {P("En 2023, la Björn Schulz Stiftung lo anunció en el programa de su fiesta de verano «Abtauchen! Sommerfest», el 27 de agosto en Berlín, como musicoterapeuta de sus servicios ambulatorios.",
    "In 2023, the Björn Schulz Stiftung announced him in the programme of its summer festival “Abtauchen! Sommerfest”, on 27 August in Berlin, as a music therapist with its outpatient services.",
    "2023 kündigte die Björn Schulz Stiftung ihn im Programm ihres Sommerfests „Abtauchen! Sommerfest“ am 27. August in Berlin als ambulanten Musiktherapeuten an.")}
 <h2 class="h4" style="margin-top:64px">{T("En sus palabras","In his words","In seinen Worten")}</h2>
 <blockquote class="sm">{T("Muchos me dicen que ellos no podrían hacer algo así… y es verdad que es algo duro y un desafío. Pero estoy totalmente agradecido por ello. Los niños te devuelven tanta energía, tanta alegría.",
    "Many people tell me they couldn’t do something like this … and it really is hard, and a challenge. But I am truly grateful for it. The children give you back so much energy, so much joy.",
    "Viele sagen zu mir, dass sie so etwas nicht machen könnten … und es ist tatsächlich eine harte Sache und eine Herausforderung. Aber ich bin total dankbar dafür. Die Kinder geben einem so viel Energie, so viel Freude zurück.")}
 <cite>Fernando Pérez Molinari{T(" (traducido del alemán)"," (translated from German)","")}</cite></blockquote>
 <p class="small" style="margin-top:40px"><span class="mute">{T("Reportaje","Feature","Reportage")}:</span> <a href="{url}" target="_blank" rel="noopener">{esc(t)} ↗</a><br>
 <span class="mute">{T("Programa","Programme","Programm")}:</span> <a href="{SRC['bss'][1]}" target="_blank" rel="noopener">{esc(SRC['bss'][0])} ↗</a></p>
 <p class="small"><a href="{u('sobre')}">{T("Biografía","Biography","Biografie")} →</a> · <a href="{u('escena')}">{T("Escena y talleres","Stage & workshops","Bühne & Workshops")} →</a></p>
</div></section>'''
