# -*- coding: utf-8 -*-
from lib import *
from gallery import *
from pages1 import head, work_card, pgal, pcap
import html as H

def obras():
    W=[]
    W.append(work_card('Horse of light',[0],
      "Caballo de luz en papel. La foto es de Bert Herden. Un caballo de luz ilustra también la invitación a «Lichtskulpturen» (Galerie Café Tirree, 2014).",
      "A paper horse of light. Photo by Bert Herden. A horse of light also illustrates the invitation to “Lichtskulpturen” (Galerie Café Tirree, 2014).",
      "Ein Lichtpferd aus Papier. Foto von Bert Herden. Ein Lichtpferd illustriert auch die Einladung zu „Lichtskulpturen“ (Galerie Café Tirree, 2014).",('inv14',)))
    W.append(work_card('The Labyrinth Guardian',[32,47,44,46],
      "Serie de fotos de Bert Herden en la Galerie Wedding. Su CV registra una obra de título afín: «El guardián del laberinto invisible, sus demonios y sus dioses» (Spiegel Salon, Berlín, 2011).",
      "Series of photos by Bert Herden at Galerie Wedding. His CV lists a work with a related title: “The Guardian of the Invisible Labyrinth, his demons and his gods” (Spiegel Salon, Berlin, 2011).",
      "Fotoserie von Bert Herden in der Galerie Wedding. Sein Lebenslauf nennt ein Werk mit verwandtem Titel: „Der Wächter des unsichtbaren Labyrinths, seine Dämonen und seine Götter“ (Spiegel Salon, Berlin, 2011).",('cv',)))
    W.append(work_card('Cloud woman',[26,28,29,30],
      "Fotos «at work» (hashtag #atwork). Su CV registra «Wolken … Woman» (2011), una obra creada ante el público en el proyecto «Artist at Work» (JungArt Berlin). Que las fotos correspondan a ese evento queda por confirmar.",
      "Photos “at work” (hashtag #atwork). His CV lists “Wolken … Woman” (2011), an artwork created in front of an audience in the “Artist at Work” project (JungArt Berlin). Whether the photos belong to that event is to be confirmed.",
      "Fotos „at work“ (Hashtag #atwork). Sein Lebenslauf nennt „Wolken … Woman“ (2011), ein vor Publikum geschaffenes Werk im Projekt „Artist at Work“ (JungArt Berlin). Ob die Fotos zu diesem Ereignis gehören, ist zu bestätigen.",('cv',)))
    W.append(work_card('El Uno',[16,95],
      "Personaje recurrente de las «historias de luz»: «mensajero y depositario de la esperanza universal» (así lo describe él mismo en Instagram, 10-mar-2020). Aparece junto a «Luna», obra de Daniela Duarte. Su archivo Promo incluye más fotografías (fecha EXIF 30.10.2014 y fecha de archivo 15.07.2014) y un vídeo, «El Uno en movimiento». La figura existía como muy tarde en el verano de 2014.",
      "Recurring character in the “stories of light”: “messenger and depositary of universal hope” (his own description on Instagram, 10 Mar 2020). Shown next to “Luna”, a work by Daniela Duarte. His Promo archive includes further photographs (EXIF date 30 October 2014 and file date 15 July 2014) and a video, “El Uno en movimiento”. The figure existed by the summer of 2014 at the latest.",
      "Wiederkehrende Figur der „Geschichten aus Licht“: „Bote und Verwahrer der universellen Hoffnung“ (seine eigene Beschreibung auf Instagram, 10.3.2020). Gezeigt neben „Luna“, einem Werk von Daniela Duarte. Sein Promo-Archiv enthält weitere Fotografien (EXIF-Datum 30.10.2014 und Dateidatum 15.07.2014) und ein Video, „El Uno in Bewegung“. Die Figur existierte spätestens im Sommer 2014.",('promo',), promo=('el-uno-solo','el-uno-dibujo','el-uno-089','el-uno-092','el-uno-mov-poster')))
    W.append(work_card('The Rape of Europa · The Rapture of Europa',[14],"","","",()))
    W.append(work_card('Angel dance',[9],"","","",()))
    W.append(work_card('Pez de luz · Rana de luz',[19,20],
      "El archivo Promo incluye también «Pez Yoko» (anotado como trabajo anterior; fecha EXIF 05.12.2004, DateTimeOriginal) y «rana voladora» (fecha de archivo 05.01.2006, sin DateTimeOriginal). Esas fechas indican que las obras existían como muy tarde entonces; los años exactos de creación siguen por confirmar.",
      "The Promo archive also includes “Pez Yoko” (labelled as an earlier work; EXIF date 5 December 2004, DateTimeOriginal) and “rana voladora” (file date 5 January 2006, no DateTimeOriginal). Those dates indicate the works existed by then at the latest; the exact years of creation remain to be confirmed.",
      "Das Promo-Archiv enthält außerdem „Pez Yoko“ (als frühere Arbeit gekennzeichnet; EXIF-Datum 05.12.2004, DateTimeOriginal) und „rana voladora“ (Dateidatum 05.01.2006, ohne DateTimeOriginal). Diese Daten zeigen, dass die Werke spätestens dann existierten; die genauen Entstehungsjahre bleiben zu bestätigen.",
      ('promo',), promo=('pez-yoko','rana-voladora')))
    W.append(work_card('Milagros paralelos',[10,35],
      "El archivo Promo reúne varias fotografías de esta obra, bajo el mismo título que en Instagram. Una tiene fecha EXIF 13.07.2007 (DateTimeOriginal); otra, fecha de archivo 19.11.2009. Es probable que la obra existiera ya en 2007; el año exacto de creación sigue por confirmar.",
      "The Promo archive brings together several photographs of this work, under the same title as on Instagram. One has EXIF date 13 July 2007 (DateTimeOriginal); another has a file date of 19 November 2009. The work probably already existed in 2007; the exact year of creation remains to be confirmed.",
      "Das Promo-Archiv versammelt mehrere Fotografien dieses Werks, unter demselben Titel wie auf Instagram. Eine trägt das EXIF-Datum 13.07.2007 (DateTimeOriginal); eine andere das Dateidatum 19.11.2009. Das Werk existierte wahrscheinlich bereits 2007; das genaue Entstehungsjahr bleibt zu bestätigen.",
      ('promo','ig'), promo=('milagros-3','milagros-4','milagros-d1')))
    W.append(work_card('Citizen with migrant past · Ciudadana de pasado migrante',[11,12],
      "En el archivo Promo las fotografías llevan el título en español «Ciudadana de pasado migrante» (en Instagram, el título en inglés). Las fotos tienen fecha EXIF 12.07.2007 (DateTimeOriginal, Sony DSC-P92): la obra existía como muy tarde entonces; el año exacto de creación, medidas y técnica siguen por confirmar.",
      "In the Promo archive the photographs are titled in Spanish “Ciudadana de pasado migrante” (on Instagram, the English title). The photos have EXIF date 12 July 2007 (DateTimeOriginal, Sony DSC-P92): the work existed by then at the latest; the exact year of creation, size and technique remain to be confirmed.",
      "Im Promo-Archiv tragen die Fotografien den spanischen Titel „Ciudadana de pasado migrante“ (auf Instagram der englische Titel). Die Fotos tragen das EXIF-Datum 12.07.2007 (DateTimeOriginal, Sony DSC-P92): das Werk existierte spätestens dann; genaues Entstehungsjahr, Maße und Technik bleiben zu bestätigen.",
      ('promo','ig'), promo=('ciudadana-1','ciudadana-2')))
    W.append(work_card('Drinker',[21,22],"","","",()))
    W.append(work_card('Lamp · Insomnia · Mittel gegen die Schlaflosigkeit',[8],
      "En el archivo Promo, una fotografía de esta lámpara se titula «Mittel gegen die Schlaflosigkeit». Fecha de archivo 06.01.2006 (sin DateTimeOriginal): es probable que existiera ya entonces; el año exacto sigue por confirmar.",
      "In the Promo archive, a photograph of this lamp is titled “Mittel gegen die Schlaflosigkeit”. File date 6 January 2006 (no DateTimeOriginal): it probably already existed then; the exact year remains to be confirmed.",
      "Im Promo-Archiv trägt eine Fotografie dieser Lampe den Titel „Mittel gegen die Schlaflosigkeit“. Dateidatum 06.01.2006 (ohne DateTimeOriginal): existierte wahrscheinlich bereits dann; das genaue Jahr bleibt zu bestätigen.",
      ('promo','ig'), promo=('insomnio',)))
    W.append(work_card("«No, mofo, I'm not Mary Poppins»",[33],"","","",()))
    W.append(work_card("When the sun doesn't shine",[53,54],
      "La segunda foto lleva la leyenda «the Bismarck spider, small puppet» (marioneta pequeña).",
      "The second photo is captioned “the Bismarck spider, small puppet”.",
      "Das zweite Foto trägt die Bildunterschrift „the Bismarck spider, small puppet“.",()))
    W.append(work_card('Ser de mi bosque · Paiche · Samurai crab costume',[25,31,49],
      "«Paiche» es también el título de un documento con fotografía en el archivo Promo (el paiche es un pez amazónico). Año, medidas y técnica por confirmar.",
      "“Paiche” is also the title of a document with a photograph in the Promo archive (the paiche is an Amazonian fish). Year, size and technique to be confirmed.",
      "„Paiche“ ist auch der Titel eines Dokuments mit Fotografie im Promo-Archiv (der Paiche ist ein amazonischer Fisch). Jahr, Maße und Technik zu bestätigen.",
      ('promo','ig'), promo=('paiche',)))
    W.append(work_card('Mujeres azules · Diego, el viaje de regreso',[86,97],
      "«Mujeres azules» se describe como una instalación surrealista improvisada («improvised surreal installation»). El archivo Promo incluye una fotografía adicional de la obra.",
      "“Mujeres azules” is described as an improvised surreal installation. The Promo archive includes an additional photograph of the work.",
      "„Mujeres azules“ wird als improvisierte surreale Installation beschrieben. Das Promo-Archiv enthält eine weitere Fotografie des Werks.",
      ('promo','ig'), promo=('mujeres-azules',)))
    W.append(work_card('Picaflor de los Andes · Andenkolibri',(),
      "Según el programa «Geschichten aus Licht»: «Picaflor de los andes oder Andenkolibri, Noktiluca 2005 (Auftrag für den Karneval der Kulturen, Berlin)». Escultura de alambre.",
      "According to the programme “Geschichten aus Licht”: “Picaflor de los andes oder Andenkolibri, Noktiluca 2005 (commission for the Carnival of Cultures, Berlin)”. A wire sculpture.",
      "Laut dem Programm „Geschichten aus Licht“: „Picaflor de los andes oder Andenkolibri, Noktiluca 2005 (Auftrag für den Karneval der Kulturen, Berlin)“. Eine Drahtskulptur.",
      ('prog',), promo=('picaflor',)))
    W.append(work_card('Fliegende Kuh',(),
      "«Fliegende Kuh Lichtskulptur Noktiluca 2007», según la leyenda del mismo programa.",
      "“Fliegende Kuh Lichtskulptur Noktiluca 2007”, according to the caption in the same programme.",
      "„Fliegende Kuh Lichtskulptur Noktiluca 2007“, laut Bildunterschrift desselben Programms.",
      ('prog',), promo=('fliegende-kuh',)))
    W.append(work_card('Melken',(),
      "«Melken Lichtskulptur Noktiluca. Ausstellung Heiliges Spiel 2006 Galerie Noir, Berlin», según la leyenda del programa «Geschichten aus Licht».",
      "“Melken Lichtskulptur Noktiluca. Ausstellung Heiliges Spiel 2006 Galerie Noir, Berlin”, according to the caption in the programme “Geschichten aus Licht”.",
      "„Melken Lichtskulptur Noktiluca. Ausstellung Heiliges Spiel 2006 Galerie Noir, Berlin“, laut Bildunterschrift im Programm „Geschichten aus Licht“.",
      ('prog',), promo=('melken',)))
    W.append(work_card('Otorongo',(),
      "El archivo Promo incluye un documento ilustrado titulado «otorongo» (el jaguar andino-amazónico). Año, medidas y técnica por confirmar.",
      "The Promo archive includes an illustrated document titled “otorongo” (the Andean-Amazonian jaguar). Year, size and technique to be confirmed.",
      "Das Promo-Archiv enthält ein bebildertes Dokument mit dem Titel „otorongo“ (der andin-amazonische Jaguar). Jahr, Maße und Technik zu bestätigen.",
      ('promo',), promo=('otorongo',)))
    W.append(work_card('Últimas noticias',(),
      "El archivo Promo reúne fotografías tituladas «últimas noticias», una de ellas anotada «ohne Licht» (sin luz). Fecha EXIF 12.07.2007 (DateTimeOriginal): la obra existía como muy tarde entonces; el año exacto, medidas y técnica siguen por confirmar.",
      "The Promo archive brings together photographs titled “últimas noticias”, one of them annotated “ohne Licht” (without light). EXIF date 12 July 2007 (DateTimeOriginal): the work existed by then at the latest; the exact year, size and technique remain to be confirmed.",
      "Das Promo-Archiv versammelt Fotografien mit dem Titel „últimas noticias“, eine davon mit dem Vermerk „ohne Licht“. EXIF-Datum 12.07.2007 (DateTimeOriginal): das Werk existierte spätestens dann; genaues Jahr, Maße und Technik bleiben zu bestätigen.",
      ('promo',), promo=('ultimas-2','ultimas-ohne')))
    W.append(work_card('Angel guardián',(),
      "Fotografía del archivo Promo titulada «Angel guardián», en el grupo «Frühere Arbeiten», con fecha de archivo 11.01.2006 (sin DateTimeOriginal). Puede haberse mostrado en «Angeles de la Guardia» (Diakonie Mahlow, 2012), pero no está confirmado; la fecha hace poco probable que se creara para esa exposición.",
      "Photograph from the Promo archive titled “Angel guardián”, in the “Frühere Arbeiten” group, with file date 11 January 2006 (no DateTimeOriginal). It may have been shown in “Angeles de la Guardia” (Diakonie Mahlow, 2012), but that is not confirmed; the date makes it unlikely that it was created for that exhibition.",
      "Fotografie aus dem Promo-Archiv mit dem Titel „Angel guardián“, in der Gruppe „Frühere Arbeiten“, mit Dateidatum 11.01.2006 (ohne DateTimeOriginal). Sie könnte in „Angeles de la Guardia“ (Diakonie Mahlow, 2012) gezeigt worden sein, das ist nicht bestätigt; das Datum macht eine Entstehung eigens für diese Ausstellung unwahrscheinlich.",
      ('promo',), promo=('angel-guardian',)))
    W.append(work_card('Einschulung', [51,52],
      "El archivo Promo incluye el par «con luz» / «sin luz» de esta figura, bajo el mismo título alemán que en Instagram. Fecha EXIF 12.07.2007 (DateTimeOriginal): existía como muy tarde entonces; el año exacto de creación sigue por confirmar.",
      "The Promo archive includes the “with light” / “without light” pair of this figure, under the same German title as on Instagram. EXIF date 12 July 2007 (DateTimeOriginal): it existed by then at the latest; the exact year of creation remains to be confirmed.",
      "Das Promo-Archiv enthält das Paar „mit Licht“ / „ohne Licht“ dieser Figur, unter demselben deutschen Titel wie auf Instagram. EXIF-Datum 12.07.2007 (DateTimeOriginal): existierte spätestens dann; das genaue Entstehungsjahr bleibt zu bestätigen.",
      ('promo','ig'), promo=('einschulung-licht','einschulung-ohne')))
    works=''.join(W)
    extra_obras = (
        '<div class="eyebrow" style="margin-top:70px">' + T("En movimiento, desde el archivo","In motion, from the archive","In Bewegung, aus dem Archiv") + '</div>'
        '<div class="grid g2"><div class="reveal"><h3>' + T("Esculturas (vídeo de presentación)","Sculptures (presentation video)","Skulpturen (Vorstellungsvideo)") + '</h3>'
        + P("Vídeo del archivo Promo en el que se ven varias de sus esculturas de luz en movimiento.","Video from the Promo archive showing several of his sculptures of light in motion.","Video aus dem Promo-Archiv, in dem mehrere seiner Lichtskulpturen in Bewegung zu sehen sind.")
        + src('promo')
        + '<div class="vwrap"><video controls preload="metadata" poster="assets/img/p/promo-skulpturen-poster.jpg" src="assets/video/promo-skulpturen.mp4" title="Skulpturen aus Licht" data-al-es="Vídeo: esculturas de luz" data-al-en="Video: sculptures of light" data-al-de="Video: Skulpturen aus Licht" aria-label="Skulpturen aus Licht"></video></div></div>'
        '<div class="reveal"><h3>El Uno ' + T("en movimiento","in motion","in Bewegung") + '</h3>'
        + P("Vídeo corto del personaje El Uno, en el archivo Promo.","Short video of the character El Uno, in the Promo archive.","Kurzes Video der Figur El Uno, im Promo-Archiv.")
        + src('promo')
        + '<div class="vwrap"><video controls preload="metadata" poster="assets/img/p/el-uno-mov-poster.jpg" src="assets/video/el-uno-movimiento.mp4" title="El Uno en movimiento" data-al-es="Vídeo: El Uno en movimiento" data-al-en="Video: El Uno in motion" data-al-de="Video: El Uno in Bewegung" aria-label="El Uno en movimiento"></video></div></div></div>'
        '<div class="eyebrow" style="margin-top:40px">' + T("El artista en el taller","The artist at work","Der Künstler bei der Arbeit") + '</div>'
        + P("Fotografías del archivo Promo en las que se le ve trabajando (adultos). No se publican aquí fotografías de talleres con niños.","Photographs from the Promo archive in which he is seen at work (adults). Workshop photographs of children are not published here.","Fotografien aus dem Promo-Archiv, die ihn bei der Arbeit zeigen (Erwachsene). Workshop-Fotografien von Kindern werden hier nicht veröffentlicht.")
        + pgal(('artista-taller-1','artista-taller-2','artista-taller-3','taller-adulto'), 'Fernando Pérez Molinari', T("Foto: crédito por confirmar · archivo Promo","Photo: credit to be confirmed · Promo archive","Foto: Credit zu bestätigen · Promo-Archiv"), wide=True)
        + src('promo')
    )

    tiles=''.join(tile(i) for i in ALL)
    filt=[('all',T('Todas','All','Alle')),('wedding','Galerie Wedding'),('babelsberg','Filmpark Babelsberg'),('figuren',T('Teatro de figuras','Puppet theatre','Figurentheater')),('atwork',T('En el taller / «at work»','At work','Bei der Arbeit')),('video','Video')]
    fb=''.join(f'<button data-f="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in filt)
    return head(T("Obras","Works","Werke"),T("Figuras de papel, alambre y luz","Figures of paper, wire and light","Figuren aus Papier, Draht und Licht"),
      T("Las obras proceden de su Instagram, de su archivo Promo y de las leyendas de su programa «Geschichten aus Licht». Los títulos son los que él mismo escribió; medidas, técnica y precios quedan por completar.","The works come from his Instagram, his Promo archive and the captions in his programme “Geschichten aus Licht”. Titles are those he wrote himself; sizes, technique and prices are still to be completed.","Die Werke stammen aus seinem Instagram, seinem Promo-Archiv und den Bildunterschriften in seinem Programm „Geschichten aus Licht“. Die Titel sind die, die er selbst geschrieben hat; Maße, Technik und Preise sind noch zu ergänzen."))+f'''
<section style="padding-top:30px"><div class="wrap">
 <div class="grid g2" style="margin-bottom:70px">
  <div class="card reveal"><h4>{T("Técnica (según fuentes)","Technique (according to sources)","Technik (laut Quellen)")}</h4>
   {P("Figuras huecas de papel y alambre, parte de ellas iluminadas desde dentro. En los talleres que dirige se trabaja con malla de alambre, papel de arquitecto y engrudo de papel pintado; la luz es una vela de té o un LED. Algunas piezas son «más altas que un hombre», otras pequeñas y frágiles. Hay máscaras, esculturas y títeres que se mueven y han actuado en teatro.","Hollow figures of paper and wire, partly lit from inside. In the workshops he leads, participants work with wire mesh, architect's paper and wallpaper paste; the light is a tealight or an LED. Some pieces are “taller than a man”, others small and fragile. There are masks, sculptures and puppets that move and have performed in theatre.","Hohle Figuren aus Papier und Draht, zum Teil von innen beleuchtet. In seinen Workshops wird mit Kaninchendraht, Architektenpapier und Tapetenkleister gearbeitet; das Licht ist ein Teelicht oder eine LED. Manche Stücke sind „übermannshoch“, andere klein und zerbrechlich. Es gibt Masken, Skulpturen und bewegliche Puppen, die im Theater aufgetreten sind.")}
   {src('bad','aib')}</div>
  <div class="card reveal"><h4>{T("Sobre las fechas","About the dates","Zu den Daten")}</h4>
   {P("Casi todas las fotos se subieron a Instagram entre diciembre de 2019 y marzo de 2020 (parece un volcado de archivo). <strong>La fecha mostrada es la de publicación, no la de creación de la obra.</strong> Años, medidas, materiales, disponibilidad y precios los aportará Fernando.","Almost all photos were uploaded to Instagram between December 2019 and March 2020 (it looks like an archive upload). <strong>The date shown is the posting date, not the year the work was made.</strong> Years, sizes, materials, availability and prices will be supplied by Fernando.","Fast alle Fotos wurden zwischen Dezember 2019 und März 2020 auf Instagram hochgeladen (wirkt wie ein Archiv-Upload). <strong>Das angezeigte Datum ist das Veröffentlichungsdatum, nicht das Entstehungsjahr des Werks.</strong> Jahre, Maße, Materialien, Verfügbarkeit und Preise liefert Fernando.")}
   {src('ig')}</div>
 </div>
 <div class="eyebrow">{T("Obras con título","Titled works","Werke mit Titel")}</div>
 <p class="mute small" style="margin-bottom:50px">{TOCONF} {T("Los títulos están tomados de las leyendas y hashtags de sus publicaciones de Instagram y de su CV; Fernando debe confirmarlos o corregirlos.","Titles are taken from the captions and hashtags of his Instagram posts and from his CV; Fernando must confirm or correct them.","Die Titel stammen aus Bildunterschriften und Hashtags seiner Instagram-Beiträge und aus seinem Lebenslauf; Fernando muss sie bestätigen oder korrigieren.")}</p>
 {works}
</div></section>
{extra_obras}
<section id="archivo" style="background:var(--bg2);border-top:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow">{T("Archivo en imágenes","Image archive","Bildarchiv")} · {len(ALL)}</div>
 <p class="small mute" style="max-width:70ch">{T("Todas las imágenes del Instagram de Fernando (@fernando_perez_molinari) que muestran su trabajo. Clic para ampliar; la ficha incluye el crédito (cuando él lo indicó) y el enlace a la publicación original. Los filtros usan los hashtags y lugares que él mismo escribió.","All images from Fernando's Instagram (@fernando_perez_molinari) that show his work. Click to enlarge; the caption gives the credit (where he stated one) and a link to the original post. Filters use hashtags and places he wrote himself.","Alle Bilder aus Fernandos Instagram (@fernando_perez_molinari), die seine Arbeit zeigen. Zum Vergrößern klicken; die Bildunterschrift nennt das Credit (wo er eines angegeben hat) und verlinkt auf den Originalbeitrag. Die Filter nutzen Hashtags und Orte, die er selbst geschrieben hat.")}</p>
 <div class="filters">{fb}</div>
 <div class="mason" data-lbgroup>{tiles}</div>
 <p class="small mute" style="margin-top:30px">{DRAFT} {T("Las fotos de Instagram son de baja resolución; para el catálogo y la web definitiva se necesitan los originales y autorización de uso de cada fotógrafo (Bert Herden, Artur Gerke, Melanie Tóth, otros).","Instagram photos are low resolution; for the catalogue and the final site the originals and permission from each photographer (Bert Herden, Artur Gerke, Melanie Tóth, others) are needed.","Instagram-Fotos haben geringe Auflösung; für Katalog und endgültige Website werden die Originale und die Erlaubnis der jeweiligen Fotografen (Bert Herden, Artur Gerke, Melanie Tóth, weitere) benötigt.")}</p>
</div></section>'''

# ---------------------------------------------------------------- EXPOSICIONES
EX=[ # (year, kind, title, place, extra(es,en,de) or None, srcs, conf)
 ('2026','perf','Chuncheon (Corea del Sur)',('Festival de mimo',),("Publicación de Instagram del 23-jul-2026: agradece al festival de mimo «@mimefestival» y a Fernando «por construir la máscara». Festival, fecha y autoría por confirmar.","Instagram post of 23 Jul 2026 thanks the mime festival “@mimefestival” and Fernando “for building the mask”. Festival, date and credit to be confirmed.","Instagram-Beitrag vom 23.7.2026 bedankt sich beim Mime-Festival „@mimefestival“ und bei Fernando „für den Bau der Maske“. Festival, Datum und Urheberschaft zu bestätigen."),('ig',),'lo'),
 ('2025','perf','FoKo Walking-Act · Subardo Festival',('Luppa',),("Acto ambulante con Luise Grell (agosto 2025); figuras de Fernando.","Walking act with Luise Grell (August 2025); figures by Fernando.","Walking-Act mit Luise Grell (August 2025); Figuren von Fernando."),('lg',),'hi'),
 ('2023','perf','FoKo Walking-Act · Lichterfest Lettplatz',('Berlín',),("Acto ambulante con Luise Grell (noviembre 2023): movimiento, arte de la máscara e interacción sutil; figuras de Fernando.","Walking act with Luise Grell (November 2023): movement, mask art and subtle interaction; figures by Fernando.","Walking-Act mit Luise Grell (November 2023): Bewegung, Maskenkunst und subtile Interaktion; Figuren von Fernando."),('lg',),'hi'),
 ('2023','film','',('Ion de Sosa',),("Película (Alemania–España). Reparto: «Segundo testigo».","Film (Germany–Spain). Cast: “Segundo testigo”.","Film (Deutschland–Spanien). Besetzung: „Segundo testigo“."),('imdbc','ssiff'),'hi'),
 ('2024','school','Workshops in den Osterferien (Cáritas)',('Alt-Lietzow 31, Berlín',),("25 y 26 de marzo de 2024, 10:00–13:00: esculturas de arcilla y juegos musicales; los padres son bienvenidos. Según el flyer del archivo del artista.","25 and 26 March 2024, 10:00–13:00: clay sculptures and musical games; parents are welcome. According to the flyer in the artist's archive.","25. und 26. März 2024, 10:00–13:00 Uhr: Tonskulpturen und musikalische Spiele; Eltern sind willkommen. Laut Flyer im Archiv des Künstlers."),('car24',),'hi'),
 ('2021','solo','Lichtskulpturen · Tag des offenen Denkmals',('Badingen (Brandenburg)',),("Apertura de la exposición de esculturas de luz a las 20:00 y talleres de figuras de papel y alambre en el «Festen Haus» (septiembre 2021).","Opening of the light-sculpture exhibition at 8 pm and paper-and-wire figure workshops at the “Festes Haus” (September 2021).","Eröffnung der Lichtskulpturen-Ausstellung um 20 Uhr und Workshops zu Papier-Draht-Figuren im „Festen Haus“ (September 2021)."),('bad',),'hi'),
 ('2021','perf','FOKO Figurentheaterprojekt',('con Luise Grell',),None,('cv22',),'mid'),
 ('2021','perf','TEMPO Tanz- und Figurentheater',('con Stephanie Day',),None,('cv22',),'mid'),
 ('2020–2022','school','TUKI — Theater in Kindergärten',('Berlín',),None,('cv22',),'mid'),
 ('2019','perf','«Papo und das Licht» und andere Geschichten',('Filmpark Babelsberg',),("Idea, creación y dirección de Fernando Pérez Molinari. La biografía de 2020 detalla: julio, Märchenhaftes Kinderfest y Alternative Volksbühnen-Gipfel; agosto, Caligarihalle y Familienfest; octubre y noviembre, Horrornächte.","Idea, creation and direction by Fernando Pérez Molinari. The 2020 biography details: July, Märchenhaftes Kinderfest and Alternative Volksbühnen-Gipfel; August, Caligarihalle and Familienfest; October and November, Horrornächte.","Idee, Kreation und Regie von Fernando Pérez Molinari. Die Biografie von 2020 nennt: Juli, Märchenhaftes Kinderfest und Alternative Volksbühnen-Gipfel; August, Caligarihalle und Familienfest; Oktober und November, Horrornächte."),('cv22','promo'),'mid'),
 ('2019','school','Menuhin Foundation / MUS-E Deutschland e. V.',('Alemania',),("Según su biografía de 2022, la Fundación Menuhin, difundida en Alemania de forma exclusiva por MUS-E Deutschland e. V.","According to his 2022 biography, the Menuhin Foundation, organised in Germany exclusively by MUS-E Deutschland e. V.","Laut seiner Biografie 2022 die Menuhin Foundation, in Deutschland exklusiv vom Verein MUS-E Deutschland e. V. verbreitet und organisiert."),('cv22',),'mid'),
 ('2018','solo','Beings',('Disegno Studio, Houston (TX)',),("Figuran en sus currículums (a veces escrito «Housto»). Disegno Studio existía en Houston en 2018 (Sawyer Yards); su participación sigue constando solo en su CV.","They appear in his CVs (sometimes written “Housto”). Disegno Studio existed in Houston in 2018 (Sawyer Yards); his participation is still attested only in his CV.","Sie stehen in seinen Lebensläufen (manchmal „Housto“ geschrieben). Disegno Studio existierte 2018 in Houston (Sawyer Yards); seine Teilnahme ist weiterhin nur durch seinen Lebenslauf belegt."),('cv',),'mid'),
 ('2018','solo','Der Wald leuchtet',('Wald Galerie Ferch (Potsdam)',),("La Wald Galerie Ferch tiene página propia sobre el artista y lo presenta como inventor de «una nueva forma de escultura: las esculturas de luz».","The Wald Galerie Ferch has its own page on the artist and presents him as inventor of “a new form of sculpture: sculptures of light”.","Die Wald Galerie Ferch hat eine eigene Seite zum Künstler und stellt ihn als Erfinder „einer neuen Form der Skulptur: der Lichtskulpturen“ vor."),('cv','wgf'),'mid'),
 ('2018','solo','Bühne am Bundesplatz',('Ergotherapie und Ankerplatz e. V., Bundesplatz 1, Berlín',),("Así figura en su biografía de 2022.","As it appears in his 2022 biography.","So in seiner Biografie von 2022 angegeben."),('cv22',),'mid'),
 ('2018','perf','Feldkunst Festival · «Ecos de Luz»',('Tempelhofer Feld, Berlín',),None,('cv',),'mid'),
 ('2018','perf','«An/Aus. Geschichten aus Licht» / «On/Off, Lights Stories»',('Theaterhaus Mitte / ACUD Theater, Berlín',),("Fotos de Ronald Spratte, Theaterhaus Mitte, 16 de julio de 2018, en el archivo del artista. También un corte de vídeo de ACUD.","Photographs by Ronald Spratte, Theaterhaus Mitte, 16 July 2018, in the artist's archive. Also a video excerpt from ACUD.","Fotos von Ronald Spratte, Theaterhaus Mitte, 16. Juli 2018, im Archiv des Künstlers. Außerdem ein Videoausschnitt aus dem ACUD."),('cv','promo'),'mid'),
 ('2018','school','META — Minorities Education Through Art',('La Spezia, Italia',),None,('cv22',),'mid'),
 ('2018','school','Workshop para la Banda Internationale · títeres para la educación musical',('Dresde · MUS-E',),None,('cv22','muse'),'mid'),
 ('2016','duo','Alles fließt – Ta panta rei',('Wassergalerie, Stralauer Str. 33, Berlín — con Pantelis Sabaliotis',),("17-dic-2015 a 29-ene-2016; curadora Dr. Katia David; performance «Erscheinung» el 2-ene-2016.","17 Dec 2015 – 29 Jan 2016; curator Dr. Katia David; performance “Erscheinung” on 2 Jan 2016.","17.12.2015 – 29.1.2016; Kuratorin Dr. Katia David; Performance „Erscheinung“ am 2.1.2016."),('cv','mail15'),'hi'),
 ('2016','perf','Karneval der Kulturen · «Leila» (con Tabea Langmann, Kultur Werkstadt)',('Berlín',),None,('cv',),'mid'),
 ('2016–17','school','MUS-E · Kurt-Tucholsky-Grundschule / Carl-Kraemer-Grundschule',('Berlín',),("Proyectos «Die Künste in der Schule»; títeres y máscaras luminosas.","“Die Künste in der Schule” projects; puppets and luminous masks.","Projekte „Die Künste in der Schule“; Puppen und leuchtende Masken."),('cv','muse'),'hi'),
 ('2015','duo','Noktiluca · Poesie',('Kultur-Club Westend, Meerscheidtstr. 9–11, Berlín — con Daniela Duarte',),("14-feb a 15-mar-2015.","14 Feb – 15 Mar 2015.","14.2. – 15.3.2015."),('bk15','cv'),'hi'),
 ('2015','perf','Berlin leuchtet · «Papierlichtspiele»',('LASERLINE Lounge, Berlín',),("8-oct-2015.","8 Oct 2015.","8.10.2015."),('laser',),'hi'),
 ('2015','perf','Die Erscheinung (Geschichte aus Licht)',('Berlín',),("Evento de septiembre de 2015.","Event of September 2015.","Veranstaltung im September 2015."),('cv',),'lo'),
 ('2014','solo','Erscheinung / Apariciones',('WerkStadt Kulturverein, Emser Str. 124, Berlín-Neukölln',),("Vernissage vie 28-nov-2014, 19:00; abierta del 29-nov-2014 al 3-ene-2015, martes a sábado desde las 19:00. Con el apoyo de la Stiftung Pfefferwerk.","Opening Fri 28 Nov 2014, 7 pm; open 29 Nov 2014 – 3 Jan 2015, Tuesday to Saturday from 7 pm. Supported by Stiftung Pfefferwerk.","Vernissage Fr 28.11.2014, 19 Uhr; geöffnet 29.11.2014 – 3.1.2015, Dienstag bis Samstag ab 19 Uhr. Mit freundlicher Unterstützung der Stiftung Pfefferwerk."),('fly14',),'hi'),
 ('2014','solo','Lichtskulpturen (La Luz)',('Galerie Café Tirree, Birkenstraße 46, Berlín',),("18-jul a 28-ago-2014.","18 Jul – 28 Aug 2014.","18.7. – 28.8.2014."),('inv14','cv'),'hi'),
 ('2014','perf','Basura Plática [sic] · Berlin leuchtet · Neues Kanzler Eck',('Berlín',),("Título tal como figura en su CV.","Title as it appears in his CV.","Titel wie im Lebenslauf angegeben."),('cv',),'mid'),
 ('2014','perf','Ritmos de Luz II',('Kultur Werkstatt, Berlín — con Daniela Lungeanu y Javier Vela',),None,('cv',),'mid'),
 ('2014','school','Jugend im Museum · Talent Campus Neukölln',('Berlín',),None,('cv22',),'mid'),
 ('2014','school','Talleres «Licht als Individuum»',('Galerie Wedding, Berlín',),None,('cv22',),'mid'),
 ('2013','solo','Y se hizo la luz',('Kulturhaus Spandau',),None,('cv',),'mid'),
 ('2013','solo','Fernando Pérez Molinari',('Galerie Café Tirrée, Berlín',),None,('cv',),'mid'),
 ('2013','school','Exposición y talleres · Fondo Cultural del Distrito',('Bajo el patrocinio de la Embajada de la República del Perú',),None,('cv',),'mid'),
 ('2013','school','«LICHT! Gestalten an der Schwelle zwischen Hell und Dunkel» · Kinder Kultur Monat',('Jugend im Museum e. V., Berlín',),None,('cv22',),'mid'),
 ('2013','perf','Elenas Heimliches Licht · Call of the Light',('Spandau · Teufelsberg (Día del Monumento Abierto) · Kunst im Kiez, Charlottenburg',),("Teatro de figuras de luz: «Elenas Heimliches Licht» (así en la biografía de 2022; en el CV de 2018, «Elena's Secret Light»), escenario al aire libre en Spandau y Kunst im Kiez, Charlottenburg; «Call of the Light» / «Ruf des Lichtes» en el Teufelsberg.","Light-figure theatre: “Elenas Heimliches Licht” (so in the 2022 biography; in the 2018 CV, “Elena's Secret Light”), open-air stage in Spandau and Kunst im Kiez, Charlottenburg; “Call of the Light” / “Ruf des Lichtes” at the Teufelsberg.","Lichtfiguren-Theater: „Elenas Heimliches Licht“ (so in der Biografie 2022; im Lebenslauf 2018 „Elena's Secret Light“), Freilichtbühne Spandau und Kunst im Kiez, Charlottenburg; „Call of the Light“ / „Ruf des Lichtes“ am Teufelsberg."),('cv','cv22'),'mid'),
 ('2012–13','solo','NOCTILUCA – Geschichten aus Licht',('Galerie Wedding «Kunst & Interkultur», Müllerstr. 146/147, Berlín',),("Vernissage 16-nov-2012 hasta 12-ene-2013; patrocinio de la Representación de la Embajada del Perú; saludo de Sabine Weißler (concejala de Cultura), introducción de la curadora Dr. Katia David; talleres escolares apoyados por el Bezirkskulturfonds Mitte; función de teatro de luz el viernes 21-dic-2012.","Opening 16 Nov 2012 until 12 Jan 2013; patronage of the Representation of the Embassy of Peru; greeting by Sabine Weißler (district councillor for culture), introduction by curator Dr. Katia David; school workshops funded by the Bezirkskulturfonds Mitte; light-theatre performance on Friday 21 Dec 2012.","Vernissage 16.11.2012 bis 12.1.2013; Schirmherrschaft der Repräsentanz der Botschaft der Republik Peru; Grußwort von Sabine Weißler (Bezirksstadträtin), Einführung durch Kuratorin Dr. Katia David; Schulworkshops gefördert durch den Bezirkskulturfonds Mitte; Lichttheater-Aufführung am Freitag, 21.12.2012."),('aib','dpp','inv12'),'hi'),
 ('2012','perf','Der magische Garten',('Wilhelm-Hauff-, Erika-Mann- und Carl-Kraemer-Grundschule, KiTa Roko, Berlín',),("Teatro de figuras de luz, financiado por el Bezirkskulturfonds Mitte. La biografía de 2022 lo fecha en 2012; el CV de 2018 lo agrupaba con los proyectos de 2013.","Light-figure theatre, funded by the Bezirkskulturfonds Mitte. The 2022 biography dates it to 2012; the 2018 CV grouped it with the 2013 projects.","Lichtfiguren-Theaterstück, gefördert vom Bezirkskulturfonds Mitte. Die Biografie 2022 datiert es auf 2012; der Lebenslauf 2018 ordnete es den Projekten von 2013 zu."),('cv22',),'mid'),
 ('2012','solo','The smile at the foot of the light',('Theater Tableau, Basilea (Suiza)',),("En la biografía de 2022: «Das Lächeln am Fuße des Lichtes», Gallery Theater Tableau, Basilea.","In the 2022 biography: “Das Lächeln am Fuße des Lichtes”, Gallery Theater Tableau, Basel.","In der Biografie 2022: „Das Lächeln am Fuße des Lichtes“, Gallery Theater Tableau, Basel."),('cv','cv22'),'mid'),
 ('2012','duo','La Canción de la Noktiluca / Objekte des Lichts / Meeresleuchten',('Galerie Schwarz und Weiss, Lawitz bei Eisenhüttenstadt — con Daniela Duarte',),("El 24.06.2012, «Theodor-Tipps» de rbb anunció «Meeresleuchten – Skulpturen aus Papier» de Fernando Pérez Molinari en la Galerie «schwarz-weiß», Lawitz bei Eisenhüttenstadt, hasta el 5 de agosto, fines de semana de 10 a 18. El archivo incluye una Objektliste «Objekte des Lichts», 20.04.2012, objetos 01–47 (título, medidas, técnica y precio en blanco). Su CV llama a esa exposición de 2012 «La Canción de la Noktiluca» (con Daniela Duarte). Es probable que sean la misma muestra (misma galería y año; rbb menciona a Duarte); el título en la puerta no está confirmado.","On 24 June 2012, rbb’s “Theodor-Tipps” announced “Meeresleuchten – Skulpturen aus Papier” by Fernando Pérez Molinari at Galerie “schwarz-weiß”, Lawitz near Eisenhüttenstadt, until 5 August, weekends 10 a.m.–6 p.m. The archive includes an object list “Objekte des Lichts”, 20 April 2012, objects 01–47 (title, size, technique and price blank). His CV names that 2012 exhibition “La Canción de la Noktiluca” (with Daniela Duarte). It is probable they are the same show (same gallery and year; rbb mentions Duarte); the door title is not confirmed.","Am 24.06.2012 kündigte rbb in den „Theodor-Tipps“ „Meeresleuchten – Skulpturen aus Papier“ von Fernando Pérez Molinari in der Galerie „schwarz-weiß“, Lawitz bei Eisenhüttenstadt, bis zum 5. August, am Wochenende 10–18 Uhr, an. Im Archiv liegt eine Objektliste „Objekte des Lichts“ vom 20.04.2012 mit den Objekten 01–47 (Titel, Maße, Technik und Preis leer). Sein Lebenslauf nennt diese Ausstellung 2012 „La Canción de la Noktiluca“ (mit Daniela Duarte). Wahrscheinlich dieselbe Schau (dieselbe Galerie und dasselbe Jahr; rbb erwähnt Duarte); der Titel an der Tür ist nicht bestätigt."),('rbb12','objl','cv','cv22'),'hi'),
 ('2012','solo','Angeles de la Guardia',('Diakonie Mahlow',),None,('cv',),'mid'),
 ('2011','solo','Lichtfiguren',('Spiegelsalon, Friedbergstr. 29, Berlín',),("Vernissage jueves 3-nov-2011.","Opening Thursday 3 Nov 2011.","Vernissage Donnerstag, 3.11.2011."),('ck',),'hi'),
 ('2011','solo','Stories from light',('Schloss Charlottenburg, Berlín',),None,('cv','bk15'),'mid'),
 ('2011','solo','The Guardian of the Invisible Labyrinth, his demons and his gods',('Spiegel Salon, Berlín',),None,('cv',),'mid'),
 ('2011','perf','Wolken … Woman — «Artist at Work»',('JungArt Berlin',),("Creación de una obra ante el público, por encargo de la Santa Fe Natural Tobacco Company.","Creation of an artwork in front of an audience, commissioned by the Santa Fe Natural Tobacco Company.","Schaffen eines Kunstwerks vor Publikum, im Auftrag der Santa Fe Natural Tobacco Company."),('cv',),'mid'),
 ('2010','solo','Wasserwelten und Lichtgestalten',('Therapiezentrum Alte Wäscherei, Berlín',),None,('ck','cv'),'hi'),
 ('2010','solo','Angel Solitario',('Tokio, Japón',),None,('cv',),'mid'),
 ('2009','solo','Storys of Light',('Galerie Spiegel Salon, Berlín',),None,('ck','cv'),'hi'),
 ('2008','solo','Winterlicht',('Galerie Zingelhof',),None,('cv',),'mid'),
 ('2008','solo','Angels',('Sophienstraße, Berlín',),None,('cv',),'mid'),
 ('2007','solo','Figures',('Sophienstraße, Berlín',),None,('cv',),'mid'),
 ('2006','duo','Heiliges Spiel',('Galerie Noir, Berlín-Schöneberg — con Daniela Duarte',),("Primera exposición en Berlín.","First exhibition in Berlin.","Erste Ausstellung in Berlin."),('ck','cv'),'hi'),
 ('2005','group','Kunst im Kiez',('Exposición colectiva, Berlín',),None,('cv',),'mid'),
 ('2004','solo','Mi laberinto',('Galería Dédalo, Lima',),None,('cv',),'mid'),
 ('2003','solo','Luces',('Galería Dédalo, Lima',),None,('cv',),'mid'),
 ('2003','solo','Jirafas y Peces',('Galería Artco, Lima',),None,('cv',),'mid'),
 ('2002','solo','Peces y Soles',('Galería Exponatale, Lima',),None,('cv',),'mid'),
 ('2001','solo','Transiciones (pinturas)',('Casa Mariátegui, Lima',),None,('cv',),'mid'),
 ('1995–2000','group','Varias exposiciones colectivas',('Lima y América Latina',),None,('cv',),'mid'),
]
KIND={'solo':('Exposición','Exhibition','Ausstellung'),'duo':('Con colaboración','With collaborator','Mit Kollaboration'),'group':('Colectiva','Group show','Gruppenausstellung'),'perf':('Performance / proyecto','Performance / project','Performance / Projekt'),'school':('Taller / educación','Workshop / education','Workshop / Bildung'),'film':('Cine','Film','Film')}
def exposiciones():
    years=[]
    for e in EX:
        if not years or years[-1][0]!=e[0]: years.append((e[0],[]))
        years[-1][1].append(e)
    tl=''
    for y,evs in years:
        tl+=f'<div class="yr reveal"><h3>{y}</h3>'
        for (yy,k,title,place,extra,srcs,cf) in evs:
            ex=f'<div class="m">{T(*extra)}</div>' if extra else ''
            tl+=f'<div class="ev"><div class="t">{title}</div><div class="m"><span class="kind">{T(*KIND[k])}</span>{place[0]}{conf(cf)}</div>{ex}{src(*srcs)}</div>'
        tl+='</div>'
    docs=f'''<div class="docs" data-lbgroup>
 <figure><a data-lb href="assets/img/docs/inv2012.jpg" data-cap="{H.escape('<b>Galerie Wedding 2012</b>'+T('Invitación «Noctiluca — Geschichten aus Licht»','Invitation “Noctiluca — Geschichten aus Licht”','Einladung „Noctiluca — Geschichten aus Licht“'))}"><img loading="lazy" src="assets/img/docs/inv2012.jpg" alt="Invitation Galerie Wedding 2012"></a><figcaption>{T('Invitación Galerie Wedding, 2012','Invitation Galerie Wedding, 2012','Einladung Galerie Wedding, 2012')}</figcaption></figure>
 <figure><a data-lb href="assets/img/docs/inv2014.jpg" data-cap="{H.escape('<b>Lichtskulpturen — Galerie Café Tirree 2014</b>')}"><img loading="lazy" src="assets/img/docs/inv2014.jpg" alt="Einladung Lichtskulpturen 2014"></a><figcaption>{T('Invitación «Lichtskulpturen», Galerie Café Tirree, 2014','Invitation “Lichtskulpturen”, Galerie Café Tirree, 2014','Einladung „Lichtskulpturen“, Galerie Café Tirree, 2014')}</figcaption></figure>
 <figure><a data-lb href="assets/img/docs/flyer2014-2.jpg" data-cap="{H.escape('<b>Erscheinung — WerkStadt Berlin 2014</b>')}"><img loading="lazy" src="assets/img/docs/flyer2014-2.jpg" alt="Flyer Erscheinung 2014"></a><figcaption>{T('Flyer «Erscheinung», WerkStadt Kulturverein, 2014','Flyer “Erscheinung”, WerkStadt Kulturverein, 2014','Flyer „Erscheinung“, WerkStadt Kulturverein, 2014')}</figcaption></figure>
</div>'''
    return head(T("Exposiciones","Exhibitions","Ausstellungen"),T("Historias de luz, de Lima a Berlín","Stories of light, from Lima to Berlin","Geschichten aus Licht, von Lima nach Berlin"),
      T("Exposiciones, performances y proyectos de Lima a Berlín, ordenados del más reciente al más antiguo. Cada línea indica su fuente y su grado de verificación.","Exhibitions, performances and projects from Lima to Berlin, newest first. Each line names its source and verification level.","Ausstellungen, Performances und Projekte von Lima bis Berlin, neueste zuerst. Jede Zeile nennt ihre Quelle und ihren Verifizierungsgrad."))+f'''
<section style="padding-top:30px"><div class="wrap">
 <p class="small mute" style="margin-bottom:40px;max-width:80ch">{conf('hi')} {T("confirmado por una fuente pública independiente o por un documento del propio artista.","confirmed by an independent public source or by a document from the artist himself.","bestätigt durch eine unabhängige öffentliche Quelle oder ein Dokument des Künstlers selbst.")}<br>{conf('mid')} {T("proviene únicamente de la biografía o el CV del artista (2018 / 2022), sin verificación externa.","comes only from the artist's biography or CV (2018 / 2022), without external verification.","stammt nur aus der Biografie oder dem Lebenslauf des Künstlers (2018 / 2022), ohne externe Verifizierung.")}<br>{conf('lo')} {T("indicio parcial; Fernando debe confirmarlo.","partial evidence; Fernando must confirm.","Teilindiz; Fernando muss bestätigen.")}</p>
 <div class="tl">{tl}</div>
</div></section>
<section id="docs" style="background:var(--bg2);border-top:1px solid var(--line)"><div class="wrap">
 <div class="eyebrow">{T("Documentos originales","Original documents","Originaldokumente")}</div>
 <p class="small mute">{T("Invitaciones y flyers enviados por el propio artista.","Invitations and flyers sent by the artist himself.","Einladungen und Flyer, die der Künstler selbst verschickt hat.")}</p>
 {docs}
 <div class="eyebrow" style="margin-top:56px">{T("Galerie Wedding, noviembre 2012","Galerie Wedding, November 2012","Galerie Wedding, November 2012")}</div>
 <p class="small mute">{T("Fotos de Bert Herden (BERTinBERLIN), vernissage del 16 de noviembre de 2012, en el archivo Promo. Se muestran vistas de la exposición; no se incluyen planos en los que el motivo principal sea un niño.","Photographs by Bert Herden (BERTinBERLIN), opening on 16 November 2012, in the Promo archive. Exhibition views are shown; close views whose main subject is a child are not included.","Fotos von Bert Herden (BERTinBERLIN), Vernissage am 16. November 2012, im Promo-Archiv. Gezeigt werden Ausstellungsansichten; Nahaufnahmen, deren Hauptmotiv ein Kind ist, sind nicht enthalten.")}</p>
 {pgal(('wedding-1','wedding-3','wedding-4','wedding-5','wedding-6'), 'NOCTILUCA – Geschichten aus Licht, Galerie Wedding, 2012', 'Foto: Bert Herden (BERTinBERLIN.de)', wide=True)}
 {src('promo','inv12','aib')}
 <div class="eyebrow" style="margin-top:56px">{T("«Objekte des Lichts», Galerie Schwarz und Weiss, 20.04.2012","“Objekte des Lichts”, Galerie Schwarz und Weiss, 20 April 2012","„Objekte des Lichts“, Galerie Schwarz und Weiss, 20.04.2012")}</div>
 <p class="small mute">{T("Selección de la Objektliste (objetos 01–47; títulos, medidas y técnica en blanco). rbb situó la muestra en Lawitz bei Eisenhüttenstadt hasta el 5.08.2012. No se incluyen capturas del documento.","A selection from the object list (objects 01–47; titles, sizes and technique blank). rbb placed the exhibition in Lawitz near Eisenhüttenstadt until 5 August 2012. Screenshots of the document are not included.","Auswahl aus der Objektliste (Objekte 01–47; Titel, Maße und Technik leer). rbb verortete die Ausstellung in Lawitz bei Eisenhüttenstadt bis zum 5.08.2012. Bildschirmfotos des Dokuments sind nicht enthalten.")}</p>
 {pgal(('sw-01','sw-02','sw-03','sw-04','sw-05','sw-06','sw-07','sw-08','sw-09','sw-10','sw-11','sw-12','sw-13','sw-14','sw-15','sw-16','sw-47','sw-50'), T("Objekte des Lichts, Galerie Schwarz und Weiss, 20.04.2012","Objekte des Lichts, Galerie Schwarz und Weiss, 20 April 2012","Objekte des Lichts, Galerie Schwarz und Weiss, 20.04.2012"), T("Archivo del artista (Objektliste) · crédito de foto por confirmar","Artist's archive (Objektliste) · photo credit to be confirmed","Archiv des Künstlers (Objektliste) · Foto-Credit zu bestätigen"))}
 {src('objl','promo')}
</div></section>
<section><div class="wrap"><div class="draftbox"><p>{DRAFT}</p>{P("rbb confirmó en 2012 la muestra de Lawitz (hasta el 5 de agosto). Es probable que coincida con «Objekte des Lichts» / «La Canción de la Noktiluca». Siguen pendientes: el título exacto en la puerta, confirmación independiente de «Beings» (Houston 2018; la galería Disegno existía entonces) y de su participación en festivales, y las medidas y precios. Nada se ha añadido sin fuente.","In 2012 rbb confirmed the Lawitz exhibition (until 5 August). It is probable that it is the same show as “Objekte des Lichts” / “La Canción de la Noktiluca”. Still pending: the exact door title, independent confirmation of “Beings” (Houston 2018; Disegno Studio did exist then) and of festival appearances, and sizes and prices. Nothing has been added without a source.","rbb bestätigte 2012 die Ausstellung in Lawitz (bis 5. August). Wahrscheinlich ist sie dieselbe Schau wie „Objekte des Lichts“ / „La Canción de la Noktiluca“. Offen bleiben: der genaue Titel an der Tür, die unabhängige Bestätigung von „Beings“ (Houston 2018; die Galerie Disegno existierte damals) und der Festivalteilnahmen sowie Maße und Preise. Nichts wurde ohne Quelle ergänzt.")}</div></div></section>'''
