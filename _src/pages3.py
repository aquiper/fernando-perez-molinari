# -*- coding: utf-8 -*-
from lib import *
from gallery import *
from pages1 import head
import html as H

def strip(ns):
    return '<div class="mason" data-lbgroup style="columns:6 150px">'+''.join(tile(BYN[n]) for n in ns if n in BYN)+'</div>'

def escena():
    babels=[i['n'] for i in ALL if 'babelsberg' in i['tags'] and i['type']!='Video'][:12]
    return head(T("Escena & pantalla","Stage & screen","Bühne & Film"),T("Teatro de luz, performance y cine","Light theatre, performance and film","Lichttheater, Performance und Film"),
     T("Las figuras de Fernando no solo se exponen: actúan. Teatro de figuras, escuelas, hospitales, festivales y una película.","Fernando's figures are not only exhibited: they perform. Puppet theatre, schools, hospitals, festivals and a film.","Fernandos Figuren werden nicht nur ausgestellt: Sie spielen. Figurentheater, Schulen, Krankenhäuser, Festivals und ein Film."))+f'''
<section style="padding-top:20px"><div class="wrap">
 <div class="eyebrow">01 — Geschichten aus Licht</div>
 <div class="grid g2">
  <div class="card reveal"><h3>{T("Historias de luz","Stories from light","Geschichten aus Licht")}</h3>
   {P("Instalaciones y teatro de luz, con o sin actores: bajo ese título presentó «Noctiluca – Geschichten aus Licht» (Galerie Wedding, 2012–13) y «An/Aus. Geschichten aus Licht» (Theaterhaus Mitte, 2018).","Installations and light theatre, with or without actors: under that title he presented “Noctiluca – Geschichten aus Licht” (Galerie Wedding, 2012–13) and “An/Aus. Geschichten aus Licht” (Theaterhaus Mitte, 2018).","Installationen und Lichttheater, mit oder ohne Schauspieler: unter diesem Titel zeigte er „Noctiluca – Geschichten aus Licht“ (Galerie Wedding, 2012–13) und „An/Aus. Geschichten aus Licht“ (Theaterhaus Mitte, 2018).")}{src('wgf','aib','cv')}</div>
  <div class="card reveal"><h3>Elena y la luz secreta</h3>
   {P("Obra de teatro de figuras de luz (2013, escenario al aire libre en Spandau). De ella nace el personaje <em>Eclipse</em>, que luego actuó en las «Horrornächte» del Filmpark Babelsberg.","Light-figure play (2013, open-air stage in Spandau). The character <em>Eclipse</em> was born from it and later performed in the “Horrornächte” at Filmpark Babelsberg.","Lichtfiguren-Stück (2013, Freilichtbühne in Spandau). Aus ihm entstand die Figur <em>Eclipse</em>, die später bei den „Horrornächten“ im Filmpark Babelsberg auftrat.")}{src('cv','ig')}</div>
 </div>
 <h3 style="margin-top:60px">{T("Obras de teatro y proyectos escénicos (según su CV)","Theatre pieces and stage projects (according to his CV)","Theaterstücke und Bühnenprojekte (laut Lebenslauf)")}</h3>
 <div class="tablewrap"><table><thead><tr><th>{T("Año","Year","Jahr")}</th><th>{T("Título / proyecto","Title / project","Titel / Projekt")}</th><th>{T("Con / lugar","With / venue","Mit / Ort")}</th></tr></thead><tbody>
 <tr><td>2018</td><td>Feldkunst Festival — «Ecos de Luz»; «On/Off, Lights Stories»; «An/Aus. Geschichten aus Licht»</td><td>Tempelhofer Feld · ACUD Theater · Theater Haus Mitte, Berlín</td></tr>
 <tr><td>2016</td><td>Karneval der Kulturen; «Leila»</td><td>Tabea Langmann · Kultur Werkstadt Berlin</td></tr>
 <tr><td>2014</td><td>Ritmos de Luz II</td><td>Daniela Lungeanu, Javier Vela · Kultur Werkstatt Berlin</td></tr>
 <tr><td>2013</td><td>{T("La revuelta de la liebre mágica (cuento de Ariel Dorfman)","The revolt of the magic hare (fairy tale by Ariel Dorfman)","Der Aufstand des magischen Hasen (Märchen von Ariel Dorfman)")}</td><td>Vanessa Troya (Volksbühne) · {T("niños de la Peter-Petersen-Schule","children of the Peter-Petersen-Schule","Kinder der Peter-Petersen-Schule")}</td></tr>
 <tr><td>2013</td><td>Elena's Secret Light · Call of the Light · The magical garden</td><td>Spandau · Teufelsberg · Wilhelm-Hauff-, Erika-Mann-, Carl-Kraemer-Grundschule, KiTa Roko</td></tr>
 <tr><td>2011</td><td>{T("El tesoro del bosque","The treasure of the forest","Der Schatz des Waldes")} (Der Schatz des Waldes)</td><td>Dietrich-Bonhoeffer-Schule, Fachschule für Sozialwesen, Berlin-Teltow</td></tr>
 <tr><td>2010</td><td>{T("«El cumpleaños» (estreno mundial, Fráncfort); «Génesis, una pequeña interrupción en la creación»","“Der Geburtstag” (world premiere, Frankfurt); “Genesis, a small interruption in creation”","„Der Geburtstag“ (Uraufführung, Frankfurt); „Genesis, eine kleine Unterbrechung in der Schöpfung“")}</td><td>Jennifer Jefka · World Festival of Puppet Schools, St. Petersburg · Schule Am Gartenfeld</td></tr>
 <tr><td>2009</td><td>See Suite · Traumfänger</td><td>Laurie Randolph, Jennifer Jefka · Horst Luzian Becker</td></tr>
 </tbody></table></div>{src('cv','ck')}
</div></section>

<section style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow">02 — Filmpark Babelsberg · Horrornächte</div>
 <div class="grid g2" style="margin-bottom:40px">
  <div class="reveal">{P("Su Instagram documenta la participación de sus figuras y de él mismo como intérprete en las «Horrornächte» (noches de terror) del Filmpark Babelsberg, Potsdam, con Daniela Hurgin-Lungeanu, Amos Singarella y fotos de Melanie Tóth («Preparing for acting, 2019»).","His Instagram documents the participation of his figures, and of himself as performer, in the “Horrornächte” (horror nights) at Filmpark Babelsberg, Potsdam, with Daniela Hurgin-Lungeanu, Amos Singarella and photos by Melanie Tóth (“Preparing for acting, 2019”).","Sein Instagram dokumentiert den Auftritt seiner Figuren und von ihm selbst als Darsteller bei den „Horrornächten“ im Filmpark Babelsberg, Potsdam, mit Daniela Hurgin-Lungeanu, Amos Singarella und Fotos von Melanie Tóth („Preparing for acting, 2019“).")}{src('ig')}</div>
  <div class="reveal"><p>{T("<em>Eclipse</em> — personaje creado para «Elena y la luz secreta» y usado en esas noches. Su monólogo está reproducido en la <a href=\"index.html\">página de inicio</a>.","<em>Eclipse</em> — character created for “Elena and the Secret Light” and used on those nights. His monologue is reproduced on the <a href=\"index.html\">home page</a>.","<em>Eclipse</em> — Figur, geschaffen für „Elenas geheimes Licht“ und in diesen Nächten eingesetzt. Sein Monolog ist auf der <a href=\"index.html\">Startseite</a> wiedergegeben.")} <a href="https://www.instagram.com/p/B9gT4knImPs/" target="_blank" rel="noopener">Instagram ↗</a></p></div>
 </div>
 {strip(babels)}
</div></section>

<section><div class="wrap">
 <div class="eyebrow">03 — FoKo</div>
 <div class="grid g2"><div class="reveal">
  <h3>FoKo · Walking-Act</h3>
  {P("Acto ambulante de Luise Grell y Fernando Pérez Molinari, con figuras de Fernando. Según su descripción, «FoKo» captura la luz en su vuelo infinito por un instante para compartirla en forma corporal como reflexión cotidiana y nos recuerda que somos seres de luz; mezcla movimiento, arte de la máscara e interacción sutil para convertir lugares cotidianos en escenarios de fantasía. Duración: 0,5–3 h. Presentado en el Lichterfest Lettplatz (Berlín, nov. 2023) y en el Subardo Festival (Luppa, ago. 2025).","Walking act by Luise Grell and Fernando Pérez Molinari, with figures by Fernando. According to its description, “FoKo” captures light in its endless flight for a moment to share it in bodily form as an everyday reflection and reminds us that we are beings of light; it mixes movement, mask art and subtle interaction to turn everyday places into stages of fantasy. Duration: 0.5–3 h. Presented at the Lichterfest Lettplatz (Berlin, Nov 2023) and the Subardo Festival (Luppa, Aug 2025).","Walking-Act von Luise Grell und Fernando Pérez Molinari, mit Figuren von Fernando. Laut Beschreibung fängt „FoKo“ das Licht in seinem unendlichen Flug für einen Moment ein, um es in körperlicher Form als alltägliche Reflexion zu teilen, und erinnert uns daran, dass wir Wesen aus Licht sind; mit einer Mischung aus Bewegung, Maskenkunst und subtiler Interaktion verwandelt er alltägliche Orte in Bühnen der Fantasie. Dauer: 0,5–3 h. Gezeigt beim Lichterfest Lettplatz (Berlin, Nov. 2023) und beim Subardo Festival (Luppa, Aug. 2025).")}{src('lg')}
 </div>
 <div class="reveal"><h3>{T("Con niños y en el hospital","With children and in hospital","Mit Kindern und im Krankenhaus")}</h3>
  {P("Desde 2015 Fernando visita como titiritero, con guitarra y armónica, a niños en la Charité (Campus Virchow), en el marco del servicio ambulatorio de hospicio infantil y atención a familias de Cáritas. Se formó para ello durante un año (curso de 140 horas y prácticas).","Since 2015 Fernando visits children at the Charité (Campus Virchow) as a puppeteer, with guitar and harmonica, as part of the Caritas outpatient children's hospice and family visiting service. He trained for this for a year (a 140-hour course and a placement).","Seit 2015 besucht Fernando als Puppenspieler, mit Gitarre und Mundharmonika, Kinder an der Charité (Campus Virchow), im Rahmen des Ambulanten Kinderhospiz- und Familienbesuchsdienstes der Caritas. Darauf bereitete er sich ein Jahr lang vor (140-Stunden-Kurs und Praktikum).")}{src('caritas','bad')}
 </div></div>
</div></section>

<section style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow">04 — {T("Talleres y educación","Workshops and education","Workshops und Bildung")}</div>
 <div class="tablewrap"><table><thead><tr><th>{T("Año","Year","Jahr")}</th><th>{T("Proyecto","Project","Projekt")}</th></tr></thead><tbody>
 <tr><td>2021</td><td>{T("Talleres de figuras de papel y alambre, Tag des offenen Denkmals, Badingen","Paper-and-wire figure workshops, Tag des offenen Denkmals, Badingen","Workshops zu Papier-Draht-Figuren, Tag des offenen Denkmals, Badingen")}</td></tr>
 <tr><td>2018</td><td>META — Minorities Education Through Art Workshop, La Spezia (Italia) · {T("Taller de títeres para la Banda Internationale, Dresde (MUS-E)","Puppetry workshop for the Banda Internationale, Dresden (MUS-E)","Puppenspiel-Workshop für die Banda Internationale, Dresden (MUS-E)")}</td></tr>
 <tr><td>2016–17</td><td>MUS-E: Kurt-Tucholsky-Grundschule, Carl-Kraemer-Grundschule</td></tr>
 <tr><td>2014</td><td>Jugend im Museum · Talent Campus Neukölln · {T("Talleres «Licht als Individuum», Galerie Wedding","“Licht als Individuum” workshops, Galerie Wedding","Workshops „Licht als Individuum“, Galerie Wedding")}</td></tr>
 <tr><td>2013</td><td>«LICHT! Gestalten an der Schwelle zwischen Hell und Dunkel» (Jugend im Museum e. V.) · Kinder Kultur Monat</td></tr>
 <tr><td>2012–13</td><td>{T("Talleres abiertos para adultos y jóvenes en la Galerie Wedding, apoyados por el Bezirkskulturfonds y el Bezirksamt Mitte","Open workshops for adults and young people at Galerie Wedding, funded by the Bezirkskulturfonds and Bezirksamt Mitte","Offene Workshops für Erwachsene und Jugendliche in der Galerie Wedding, gefördert durch Bezirkskulturfonds und Bezirksamt Mitte")}</td></tr>
 <tr><td>2012</td><td>{T("Ángeles (Diakonie)","Angels (Diakonie)","Engel (Diakonie)")}</td></tr>
 <tr><td>1996–2003</td><td>{T("Docencia de arte en Perú; murales en Lima (2003); clases libres y talleres (1998–2003)","Art teaching in Peru; murals in Lima (2003); free classes and workshops (1998–2003)","Kunstunterricht in Peru; Wandmalereien in Lima (2003); freie Kurse und Workshops (1998–2003)")}</td></tr>
 </tbody></table></div>{src('cv','muse')}
 <p style="margin-top:26px"><a href="https://www.mus-e.de/international/" target="_blank" rel="noopener">mus-e.de/international ↗</a> · <a href="{SRC['yt1'][1]}" target="_blank" rel="noopener">{T("Videodocumentación 1","Video documentation 1","Videodokumentation 1")} ↗</a> · <a href="{SRC['yt2'][1]}" target="_blank" rel="noopener">{T("Videodocumentación 2","Video documentation 2","Videodokumentation 2")} ↗</a> <span class="small mute">({T("enlaces de su CV","links from his CV","Links aus seinem Lebenslauf")})</span></p>
</div></section>

<section id=""><div class="wrap">
 <div class="eyebrow">05 — {T("En pantalla","On screen","Auf der Leinwand")}</div>
 <div class="film reveal">
  <div><h3></h3>
   {P("« es el chico que todos desean, pero también es, secretamente, una tarántula gigante travestida de humano…»: así resume el Festival de San Sebastián esta película de ciencia ficción y terror con detectives, saunas brutalistas y pasillos de metro. Fernando Pérez Molinari figura en el reparto como «Segundo testigo».","“ is the boy everyone desires, but he is also, secretly, a giant tarantula disguised as a human…”: that is how the San Sebastián Film Festival summarises this sci-fi horror film with detectives, brutalist saunas and subway corridors. Fernando Pérez Molinari is credited in the cast as “Segundo testigo” (Second witness).","„ ist der Junge, den alle begehren, aber heimlich auch eine als Mensch verkleidete Riesentarantel …“: So fasst das Filmfestival San Sebastián diesen Science-Fiction-Horrorfilm mit Detektiven, brutalistischen Saunen und U-Bahn-Gängen zusammen. Fernando Pérez Molinari steht in der Besetzung als „Segundo testigo“ (Zweiter Zeuge).")}
   <p class="small mute">{T("Película para público adulto (+18 según NUMAX). Sinopsis traducida por nosotros del original en español.","Film for adult audiences (+18 per NUMAX). Synopsis translated by us from the Spanish original.","Film für erwachsenes Publikum (ab 18 laut NUMAX). Inhaltsangabe von uns aus dem spanischen Original übersetzt.")}</p>
   <p>{TOCONF} {T("Identidad del actor: coincide el nombre completo; Fernando debe confirmar su participación y el texto que quiere mostrar.","Identity of the actor: full name matches; Fernando must confirm his participation and the text he wants to show.","Identität des Darstellers: Der vollständige Name stimmt überein; Fernando muss seine Mitwirkung und den gewünschten Text bestätigen.")}</p></div>
  <div><dl class="d">
   <dt>{T("Título","Title","Titel")}</dt><dd></dd>
   <dt>{T("Dirección","Director","Regie")}</dt><dd>Ion de Sosa</dd>
   <dt>{T("Guion","Screenplay","Drehbuch")}</dt><dd>Ion de Sosa, Violeta Rodríguez, Mamen Díaz</dd>
   <dt>{T("Producción","Production","Produktion")}</dt><dd>{T("Alemania – España","Germany – Spain","Deutschland – Spanien")}</dd>
   <dt>{T("Año / duración","Year / runtime","Jahr / Laufzeit")}</dt><dd>2023 · 48–49 min</dd>
   <dt>{T("Rol de Fernando","Fernando's role","Fernandos Rolle")}</dt><dd>Segundo testigo</dd>
   <dt>{T("Estreno mundial","World premiere","Weltpremiere")}</dt><dd>71. Festival de San Sebastián — Zabaltegi-Tabakalera (22–30 {T("sept.","Sept.","Sept.")} 2023)</dd>
   <dt>{T("Otras proyecciones","Other screenings","Weitere Vorführungen")}</dt><dd>Sitges 2023 (Noves Visions — Petit Format)</dd>
  </dl>
  <p style="margin-top:20px">{src('imdb','imdbc','cinecom','playmax','ssiff','sitges','numax')}</p></div>
 </div>
</div></section>'''

def prensa():
    def row(date,outlet,title,link,status):
        a=f'<a href="{link}" target="_blank" rel="noopener">{H.escape(title)} ↗</a>' if link else H.escape(title)
        return f'<tr><td style="white-space:nowrap">{date}</td><td>{outlet}</td><td>{a}</td><td>{status}</td></tr>'
    ok=conf('hi'); nv=f'<span class="conf lo">{T("enlace de su CV, sin verificar","link from his CV, unverified","Link aus seinem Lebenslauf, ungeprüft")}</span>'
    rows=''.join([
     row('13.09.2021','Märkischer Zeitungsverlag / Oranienburger Generalanzeiger',"Lichtskulpturen in Badingen",SRC['bad'][1],ok),
     row('2017–18 (aprox.)','Caritas Berlin',"„Die Kinder geben einem so viel Freude zurück“",SRC['caritas'][1],ok),
     row('15.12.2012','Weddingweiser','Galerie Wedding: Geschichten aus Licht','http://weddingweiser.wordpress.com/2012/12/15/galerie-wedding-geschichten-aus-licht/',nv),
     row('20.11.2012','Diplomacia Pública Perú (Nota informativa 482-12)','Esculturas iluminadas de papel y …',SRC['dpp'][1],ok),
     row('11/2012','Galerie Wedding · art-in-berlin.de','“Noctiluca” – Geschichten aus Licht',SRC['aib'][1],ok),
     row('15.02.2012','Deutsche Welle · «Alemania con acento»','Nuevo país, nueva vida (entrevista; transcripción en blog)',SRC['dw'][1],ok),
     row('24.06.2012','RBB · Theodor','Theodor-Tipps','http://www.rbb-online.de/theodor/archiv/theodor_vom_24_06/theodor_tipps.html',nv),
     row('18.11.2011','Der Tagesspiegel','Das Sein im schönen Schein','http://www.tagesspiegel.de/zeitung/das-sein-im-schoenen-schein/5863106.html',nv),
     row('03.09.2013','Berliner Woche (Spandau)','Peruanischer Künstler zieht durch Spandau','http://www.berliner-woche.de/nachrichten/bezirk-spandau/spandau/artikel/24715-peruanischer-kuenstler-zieht-durch-spandau/',nv),
     row('12/2012','BVG Plus','«Licht im Dunkeln»','http://www.art-in-berlin.de/ausstellungs-text.php?id=1545',nv),
     row('2012','meeting.basel.com','Das Lächeln am Fusse der Leiter','http://meeting.basel.com/de/veranstaltung/das-l%C3%A4cheln-am-fusse-der-leiter',nv),
     row('2012','nord-berliner.de','Wedding','http://www.nord-berliner.de/index.php/wedding.html?page=11',nv),
     row('2011','charlottenburger-kiez.de','Ausstellung Fernando Pérez Molinari. Lichtfiguren — 03.11.2011',SRC['ck'][1],ok),
     row('02/2015','Blog Klausenerplatz-Kiez','Strahlende Geschichten in Schloss Charlottenburg …',SRC['bk15'][1],ok),
     row('2015','f-mp.de','LASERLINE bringt Papier zum Leuchten (Berlin leuchtet)',SRC['laser'][1],ok),
    ])
    pres=[
     ('ig','Instagram','@fernando_perez_molinari','https://www.instagram.com/fernando_perez_molinari/',T("Perfil público con unas 100 publicaciones; su bio: «visual artist, performer, illustrator, sculptures and puppets of LIGHT Berlin-Germany».","Public profile with about 100 posts; his bio: “visual artist, performer, illustrator, sculptures and puppets of LIGHT Berlin-Germany”.","Öffentliches Profil mit rund 100 Beiträgen; seine Bio: „visual artist, performer, illustrator, sculptures and puppets of LIGHT Berlin-Germany“.")),
     ('wgf','Wald Galerie Ferch','Fernando Pérez Molinari',SRC['wgf'][1],T("Página de la galería sobre el artista.","Gallery page about the artist.","Seite der Galerie über den Künstler.")),
     ('aib','art-in-berlin.de','Galerie Wedding · Noctiluca',SRC['aib'][1],T("Ficha de la exposición 2012–13.","Exhibition listing 2012–13.","Ausstellungseintrag 2012–13.")),
     ('lg','Luise Grell','FoKo Walking-Act',SRC['lg'][1],T("Cita su Instagram.","Cites his Instagram.","Nennt sein Instagram.")),
     ('imdb','IMDb',' (2023)',SRC['imdbc'][1],T("Ficha de reparto.","Cast listing.","Besetzungsliste.")),
     ('playmax','PlayMax','Fernando Pérez Molinari',SRC['playmax'][1],T("Filmografía: 1 título.","Filmography: 1 title.","Filmografie: 1 Titel.")),
     ('cinecom','cine.com',' · reparto',SRC['cinecom'][1],T("Ficha de reparto.","Cast listing.","Besetzungsliste.")),
     ('caritas','Caritas Berlin','Kinderhospizdienst',SRC['caritas'][1],T("Reportaje sobre su trabajo como titiritero.","Report on his work as puppeteer.","Reportage über seine Arbeit als Puppenspieler.")),
     ('muse','MUS-E Deutschland','Kurt-Tucholsky-Grundschule',SRC['muse'][1],T("Proyectos escolares 2016–17.","School projects 2016–17.","Schulprojekte 2016–17.")),
     ('yt1','YouTube','Videodocumentación 1 (de su CV)',SRC['yt1'][1],''),('yt2','YouTube','Videodocumentación 2 (de su CV)',SRC['yt2'][1],''),
    ]
    prow=''.join(f'<tr><td>{a}</td><td><a href="{u}" target="_blank" rel="noopener">{H.escape(t)} ↗</a></td><td>{d}</td></tr>' for _,a,t,u,d in pres)
    return head(T("Prensa & presencia en la red","Press & online presence","Presse & Web-Präsenz"),T("Lo que se ha dicho y dónde encontrarlo","What has been said, and where to find it","Was gesagt wurde und wo man es findet"),
      T("Cada mención lleva su enlace. Los enlaces antiguos procedentes del CV de Fernando se listan aunque ya no abran, y se marcan como no verificados.","Every mention carries its link. Old links taken from Fernando's CV are listed even if they no longer open, and are marked as unverified.","Jede Erwähnung trägt ihren Link. Alte Links aus Fernandos Lebenslauf sind aufgeführt, auch wenn sie nicht mehr öffnen, und als ungeprüft markiert."))+f'''
<section style="padding-top:20px"><div class="wrap">
 <div class="eyebrow">01 — {T("Prensa y medios","Press and media","Presse und Medien")}</div>
 <div class="tablewrap"><table><thead><tr><th>{T("Fecha","Date","Datum")}</th><th>{T("Medio","Outlet","Medium")}</th><th>{T("Título / enlace","Title / link","Titel / Link")}</th><th>{T("Estado","Status","Status")}</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow">02 — {T("Presencia en la red","Online presence","Web-Präsenz")}</div>
 <div class="tablewrap"><table><thead><tr><th>{T("Plataforma","Platform","Plattform")}</th><th>{T("Enlace","Link","Link")}</th><th>{T("Qué es","What it is","Was es ist")}</th></tr></thead><tbody>{prow}
 <tr><td>noktiluca.com</td><td>www.noktiluca.com</td><td>{T("Sitio antiguo del artista (citado en listados de 2011 y 2015). Hoy no carga.","Artist's former website (cited in 2011 and 2015 listings). Does not load today.","Frühere Website des Künstlers (in Einträgen von 2011 und 2015 genannt). Lädt heute nicht.")}</td></tr>
 <tr><td>Facebook</td><td>—</td><td>{T("Hay actividad suya en Facebook (álbum de la exposición Galerie Wedding 2012, talleres 2013, evento «Die Erscheinung» 2015).","He has had activity on Facebook (Galerie Wedding 2012 exhibition album, 2013 workshops, 2015 “Die Erscheinung” event).","Es gab Aktivität auf Facebook (Album zur Galerie-Wedding-Ausstellung 2012, Workshops 2013, Veranstaltung „Die Erscheinung“ 2015).")} {TOCONF}</td></tr>
 </tbody></table></div>
 <div style="display:flex;gap:30px;align-items:center;margin-top:40px;flex-wrap:wrap"><img class="qr" src="assets/img/docs/instagram-qr.png" alt="QR Instagram @fernando_perez_molinari" width="150"><p class="small mute" style="margin:0">{T("Código QR de su perfil de Instagram (@fernando_perez_molinari).","QR code of his Instagram profile (@fernando_perez_molinari).","QR-Code seines Instagram-Profils (@fernando_perez_molinari).")}</p></div>
</div></section>'''

def OPT(es,en,de):
    return f'data-es="{es}" data-en="{en}" data-de="{de}"'

def contacto():
    return head(T("Contacto","Contact","Kontakt"),T("Escríbele a Fernando","Write to Fernando","Schreibe Fernando"),
      T("Para comprar una obra, encargar una pieza, proponer una exposición, un taller o un artículo.","To buy a work, commission a piece, propose an exhibition, a workshop or an article.","Um ein Werk zu kaufen, ein Stück in Auftrag zu geben, eine Ausstellung, einen Workshop oder einen Artikel vorzuschlagen."))+f'''
<section style="padding-top:20px"><div class="wrap">
 <div class="grid" style="align-items:start;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">
 <div>
 <div id="fstatus" role="status" aria-live="polite"></div>
 <form class="contact" id="contactform" novalidate onsubmit="return false">
  <label><span>{T("Nombre","Name","Name")}</span><input name="name" required autocomplete="name"></label>
  <label><span>{T("Correo electrónico","E-mail","E-Mail")}</span><input name="email" type="email" required autocomplete="email"></label>
  <label><span>{T("Motivo","Subject","Anliegen")}</span><select name="topic">
   <option value="Compra / Kauf / Purchase" {OPT("Comprar una obra","Buy a work","Ein Werk kaufen")}>Comprar una obra</option>
   <option value="Encargo / Auftrag / Commission" {OPT("Encargo","Commission","Auftrag")}>Encargo</option>
   <option value="Exposición / Ausstellung / Exhibition" {OPT("Exposición","Exhibition","Ausstellung")}>Exposición</option>
   <option value="Taller / Workshop" {OPT("Taller / educación","Workshop / education","Workshop / Bildung")}>Taller / educación</option>
   <option value="Escena / Bühne / Stage" {OPT("Teatro / performance / evento","Theatre / performance / event","Theater / Performance / Event")}>Teatro / performance / evento</option>
   <option value="Prensa / Presse / Press" {OPT("Prensa","Press","Presse")}>Prensa</option>
   <option value="Otro / Sonstiges / Other" {OPT("Otro","Other","Sonstiges")}>Otro</option></select></label>
  <label><span>{T("Mensaje","Message","Nachricht")}</span><textarea name="message" required></textarea></label>
  <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <label class="chk"><input type="checkbox" name="consent" required><span>{T('Acepto que mis datos se usen para responder a mi mensaje (ver <a href="impressum.html#datenschutz">Privacidad</a>).','I agree that my data is used to answer my message (see <a href="impressum.html#datenschutz">Privacy</a>).','Ich bin einverstanden, dass meine Daten zur Beantwortung meiner Nachricht verwendet werden (siehe <a href="impressum.html#datenschutz">Datenschutz</a>).')}</span></label>
  <div><button class="btn" type="submit">{T("Enviar mensaje","Send message","Nachricht senden")}</button></div>
 </form></div>
 <div>
  <div class="card"><h4>{T("Cómo funciona","How it works","So funktioniert es")}</h4>
   {P("Tu mensaje llega al correo de Fernando y, al mismo tiempo, recibe un aviso en su teléfono.","Your message reaches Fernando's e-mail and, at the same time, he gets a notification on his phone.","Deine Nachricht erreicht Fernandos E-Mail und gleichzeitig erhält er eine Benachrichtigung auf dem Handy.")}
   <p><span class="draft">{T("modo demostración","demo mode","Demo-Modus")}</span> {T("El formulario aún no está activado; no se envía nada hasta que Fernando lo apruebe.","The form is not activated yet; nothing is sent until Fernando approves it.","Das Formular ist noch nicht aktiviert; es wird nichts gesendet, bis Fernando zustimmt.")}</p></div>
  <div class="card" style="margin-top:22px"><h4>Instagram</h4><p><a href="https://www.instagram.com/fernando_perez_molinari/" target="_blank" rel="noopener">@fernando_perez_molinari ↗</a></p>
   <p class="small mute">{T("Berlín, Alemania. Dirección de contacto y datos legales: ver Impressum.","Berlin, Germany. Contact address and legal details: see Impressum.","Berlin, Deutschland. Kontaktadresse und rechtliche Angaben: siehe Impressum.")}</p></div>
 </div></div>
</div></section>'''

def gracias():
    return head(T("Gracias","Thank you","Danke"),T("Mensaje recibido","Message received","Nachricht erhalten"),'')+f'<section><div class="wrap"><a class="btn" href="index.html">{T("Volver al inicio","Back to home","Zur Startseite")}</a></div></section>'

def fuentes():
    items=[('ig',),('cv',),('aib',),('dpp',),('ck',),('bk15',),('dw',),('wgf',),('lg',),('laser',),('muse',),('caritas',),('bad',),('imdbc',),('cinecom',),('playmax',),('ssiff',),('sitges',),('numax',),('lbx',),('yt1',),('yt2',)]
    li=''.join(f'<li>{src(*k)}</li>' for k in items)
    return head(T("Fuentes","Sources","Quellen"),T("De dónde sale cada dato","Where each fact comes from","Woher jede Angabe stammt"),
     T("Esta página existe para que nada quede «inventado»: lista las fuentes, qué se verificó y qué falta.","This page exists so that nothing is “made up”: it lists the sources, what was verified and what is missing.","Diese Seite gibt es, damit nichts „erfunden“ ist: Sie listet die Quellen, was verifiziert wurde und was fehlt."))+f'''
<section style="padding-top:20px"><div class="wrap">
 <div class="grid g2">
  <div class="card"><h4>{T("Método","Method","Methode")}</h4>
   {P("Todo el contenido procede de: (1) el CV del artista de 2018; (2) su perfil público de Instagram; (3) invitaciones y flyers que él mismo envió; (4) páginas públicas de galerías, medios, festivales y bases de datos de cine. Cuando una afirmación depende de una sola fuente se marca; cuando es una interpretación (por ejemplo, que una foto corresponde a una obra de su CV) se dice y se marca «por confirmar». Las traducciones EN/DE de citas son nuestras.","All content comes from: (1) the artist's 2018 CV; (2) his public Instagram profile; (3) invitations and flyers he sent himself; (4) public pages of galleries, media, festivals and film databases. When a claim rests on a single source it is flagged; when it is an interpretation (e.g. that a photo corresponds to a work in his CV) this is stated and marked “to be confirmed”. EN/DE translations of quotes are our own.","Alle Inhalte stammen aus: (1) dem Lebenslauf des Künstlers von 2018; (2) seinem öffentlichen Instagram-Profil; (3) Einladungen und Flyern, die er selbst verschickt hat; (4) öffentlichen Seiten von Galerien, Medien, Festivals und Filmdatenbanken. Beruht eine Angabe auf nur einer Quelle, wird sie markiert; ist sie eine Interpretation (z. B. dass ein Foto zu einem Werk aus seinem Lebenslauf gehört), wird das gesagt und als „zu bestätigen“ markiert. EN/DE-Übersetzungen von Zitaten sind von uns.")}</div>
  <div class="card"><h4>{T("Pendiente de Fernando","Pending from Fernando","Ausstehend von Fernando")}</h4>
   <ul class="clean small"><li>{T("Texto de artista (concepto: Jung, sombra y luz) con sus palabras","Artist's statement (concept: Jung, shadow and light) in his own words","Künstler-Statement (Konzept: Jung, Schatten und Licht) in seinen Worten")}</li>
   <li>{T("Fotos originales en alta resolución y créditos de cada fotógrafo","High-resolution original photos and credits for each photographer","Hochauflösende Originalfotos und Credits der Fotografen")}</li>
   <li>{T("Lista de obras: título, año, medidas, materiales, disponibilidad, precio","Works list: title, year, size, materials, availability, price","Werkliste: Titel, Jahr, Maße, Materialien, Verfügbarkeit, Preis")}</li>
   <li>{T("Exposiciones y proyectos 2019–hoy; confirmar «Beings» (Houston 2018)","Exhibitions and projects 2019–today; confirm “Beings” (Houston 2018)","Ausstellungen und Projekte 2019–heute; „Beings“ (Houston 2018) bestätigen")}</li>
   <li>{T("Confirmar su papel en «» y el texto que desea mostrar","Confirm his role in “” and the text he wants to show","Seine Rolle in „“ bestätigen und den gewünschten Text")}</li>
   <li>{T("Datos para el Impressum, dominio y activación del formulario","Impressum data, domain and form activation","Angaben für das Impressum, Domain und Aktivierung des Formulars")}</li>
   <li>{T(", máscara en Corea 2026, Facebook: confirmar",", mask in Korea 2026, Facebook: confirm",", Maske in Korea 2026, Facebook: bestätigen")}</li></ul></div>
 </div>
 <h3 style="margin-top:50px">{T("Fuentes consultadas","Sources consulted","Konsultierte Quellen")}</h3>
 <ul class="clean">{li}</ul>
</div></section>'''

def impressum():
    return head('Impressum',T("Aviso legal y privacidad","Legal notice and privacy","Impressum und Datenschutz"),'')+f'''
<section style="padding-top:10px"><div class="narrow">
 <div class="draftbox"><p>{DRAFT}</p>{P("Borrador sin valor legal. Fernando debe completar sus datos y el texto debe revisarse antes de publicar (obligación de Impressum según §5 DDG para sitios en Alemania).","Draft without legal effect. Fernando must fill in his details and the text must be reviewed before going live (Impressum obligation under §5 DDG for sites in Germany).","Entwurf ohne Rechtswirkung. Fernando muss seine Angaben ergänzen und der Text muss vor der Veröffentlichung geprüft werden (Impressumspflicht nach §5 DDG für Websites in Deutschland).")}</div>
 <h3>Impressum</h3>
 <p>Fernando Pérez Molinari<br>[{T("Calle y número","Street and number","Straße und Hausnummer")}]<br>[PLZ] Berlin<br>[{T("Correo electrónico","E-mail","E-Mail")}]</p>
 <h3 id="datenschutz" style="margin-top:50px">{T("Privacidad","Privacy","Datenschutz")}</h3>
 {TB("<p><strong>Alojamiento:</strong> GitHub Pages (GitHub Inc., EE. UU.) puede registrar direcciones IP en los registros del servidor.</p><p><strong>Tipografías:</strong> alojadas en este mismo sitio; no se cargan fuentes de terceros.</p><p><strong>Idioma:</strong> tu elección DE/EN/ES se guarda solo en tu navegador (localStorage); no es una cookie de seguimiento.</p><p><strong>Formulario de contacto:</strong> al enviarlo, nombre, correo y mensaje se transmiten a FormSubmit (formsubmit.co) para entregarlos por correo a Fernando, y un aviso corto se envía al servicio de notificaciones push ntfy.sh. Solo se usan para responderte.</p><p><strong>Enlaces externos:</strong> Instagram, YouTube y otros sitios tienen sus propias políticas.</p>","<p><strong>Hosting:</strong> GitHub Pages (GitHub Inc., USA) may log IP addresses in server logs.</p><p><strong>Fonts:</strong> hosted on this site; no third-party fonts are loaded.</p><p><strong>Language:</strong> your DE/EN/ES choice is stored only in your browser (localStorage); it is not a tracking cookie.</p><p><strong>Contact form:</strong> when you submit it, name, e-mail and message are transmitted to FormSubmit (formsubmit.co) to deliver them by e-mail to Fernando, and a short notice is sent to the push-notification service ntfy.sh. They are used only to reply to you.</p><p><strong>External links:</strong> Instagram, YouTube and other sites have their own policies.</p>","<p><strong>Hosting:</strong> GitHub Pages (GitHub Inc., USA) kann IP-Adressen in Server-Logs speichern.</p><p><strong>Schriften:</strong> auf dieser Website selbst gehostet; es werden keine Drittanbieter-Schriften geladen.</p><p><strong>Sprache:</strong> Deine DE/EN/ES-Auswahl wird nur in deinem Browser gespeichert (localStorage); es ist kein Tracking-Cookie.</p><p><strong>Kontaktformular:</strong> Beim Absenden werden Name, E-Mail und Nachricht an FormSubmit (formsubmit.co) übermittelt, um sie per E-Mail an Fernando zuzustellen; zusätzlich geht eine kurze Mitteilung an den Push-Dienst ntfy.sh. Sie werden nur zur Beantwortung verwendet.</p><p><strong>Externe Links:</strong> Instagram, YouTube und andere Seiten haben eigene Richtlinien.</p>")}
</div></section>'''

def p404():
    return head('404',T("Esta luz se apagó","This light went out","Dieses Licht ist erloschen"),'')+f'<section><div class="wrap"><a class="btn" href="index.html">{T("Volver al inicio","Back to home","Zur Startseite")}</a></div></section>'
