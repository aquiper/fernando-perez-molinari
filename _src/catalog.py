# -*- coding: utf-8 -*-
"""Generate the draft catalogue in ES, EN and DE. Same facts, same design."""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from gallery import *
import pages2

OUT_DIR = '/workspace/fernando/catalogo'

def lang_span(s, lang):
    if not s:
        return ''
    m = re.search(r'<span data-l="%s">(.*?)</span>' % lang, s, re.S)
    return m.group(1) if m else s

def img(n):
    return f'../site/assets/img/{BYN[n]["code"]}.jpg'

def pimg(name):
    return f'../site/assets/img/p/{name}.jpg'


BIO_PHOTOS = [
  ('artista-taller-1', {
    'es': 'Pintando una escultura de luz de papel en el taller. Fecha en los metadatos del archivo (Adobe Photoshop): 26 de noviembre de 2011 (probable). Crédito fotográfico por confirmar. Archivo Promo.',
    'en': 'Painting a paper light sculpture in the workshop. Date in the file metadata (Adobe Photoshop): 26 November 2011 (probable). Photographer credit to be confirmed. Promo archive.',
    'de': 'Beim Bemalen einer Lichtskulptur aus Papier in der Werkstatt. Datum in den Dateimetadaten (Adobe Photoshop): 26. November 2011 (wahrscheinlich). Fotocredit zu bestätigen. Promo-Archiv.',
  }),
  ('artista-taller-3', {
    'es': 'Trabajando en una escultura de papel en el taller. Misma sesión probable (metadatos de Photoshop: 26 de noviembre de 2011). Crédito fotográfico por confirmar. Archivo Promo.',
    'en': 'Working on a paper sculpture in the workshop. Probable same session (Photoshop metadata: 26 November 2011). Photographer credit to be confirmed. Promo archive.',
    'de': 'Bei der Arbeit an einer Papierskulptur in der Werkstatt. Wahrscheinlich dieselbe Sitzung (Photoshop-Metadaten: 26. November 2011). Fotocredit zu bestätigen. Promo-Archiv.',
  }),
  ('artista-papel', {
    'es': 'Preparando papel en el taller. La fecha no consta en el archivo. Crédito fotográfico por confirmar. Archivo Promo.',
    'en': 'Preparing paper in the workshop. The file has no date. Photographer credit to be confirmed. Promo archive.',
    'de': 'Beim Vorbereiten von Papier in der Werkstatt. Die Datei enthält kein Datum. Fotocredit zu bestätigen. Promo-Archiv.',
  }),
  ('artista-taller-2', {
    'es': 'Trabajando el alambre. Fecha de la cámara (Panasonic DMC-TZ10): 24 de noviembre de 2011. La otra persona y el lugar no están identificados en el archivo. Crédito fotográfico por confirmar. Archivo Promo.',
    'en': 'Working with wire. Camera date (Panasonic DMC-TZ10): 24 November 2011. The other person and the place are not identified in the archive. Photographer credit to be confirmed. Promo archive.',
    'de': 'Bei der Arbeit mit Draht. Kameradatum (Panasonic DMC-TZ10): 24. November 2011. Die zweite Person und der Ort sind im Archiv nicht identifiziert. Fotocredit zu bestätigen. Promo-Archiv.',
  }),
  ('artista-estudio-2019a', {
    'es': 'En el taller, entre esculturas de papel. Selfie (cámara frontal de un iPhone SE). Fecha de la cámara: 24 de septiembre de 2019. Archivo Promo.',
    'en': 'In the workshop, among paper sculptures. Selfie (iPhone SE front camera). Camera date: 24 September 2019. Promo archive.',
    'de': 'In der Werkstatt, zwischen Papierskulpturen. Selfie (Frontkamera eines iPhone SE). Kameradatum: 24. September 2019. Promo-Archiv.',
  }),
  ('artista-estudio-2019b', {
    'es': 'Con una figura de papel en el taller. Selfie (iPhone SE). Fecha de la cámara: 1 de octubre de 2019. Archivo Promo.',
    'en': 'With a paper figure in the workshop. Selfie (iPhone SE). Camera date: 1 October 2019. Promo archive.',
    'de': 'Mit einer Papierfigur in der Werkstatt. Selfie (iPhone SE). Kameradatum: 1. Oktober 2019. Promo-Archiv.',
  }),
]
BIO_PHOTOS_INTRO = {
  'es': 'En el taller. Fotografías del archivo Promo en las que se le ve pintando y trabajando (solo adultos).',
  'en': 'In the workshop. Photographs from the Promo archive in which he is seen painting and at work (adults only).',
  'de': 'In der Werkstatt. Fotografien aus dem Promo-Archiv, die ihn beim Malen und bei der Arbeit zeigen (nur Erwachsene).',
}

def bio_photos_html(lang):
    figs = []
    for name, caps in BIO_PHOTOS:
        figs.append(f'<figure><img src="{pimg(name)}" alt="Fernando Pérez Molinari"><figcaption>{caps[lang]}</figcaption></figure>')
    return f'<p class="s">{BIO_PHOTOS_INTRO[lang]}</p><div class="bio-photos">{"".join(figs)}</div>'


# Exhibition titles / places: official names stay as documented.
# Only clearly descriptive wrappers are translated.
TITLE = {
    'Chuncheon (Corea del Sur)': {
        'es': 'Chuncheon (Corea del Sur)',
        'en': 'Chuncheon (South Korea)',
        'de': 'Chuncheon (Südkorea)',
    },
    'Exposición y talleres · Fondo Cultural del Distrito': {
        'es': 'Exposición y talleres · Fondo Cultural del Distrito',
        'en': 'Exhibition and workshops · District Cultural Fund',
        'de': 'Ausstellung und Workshops · Bezirkskulturfonds',
    },
    'Transiciones (pinturas)': {
        'es': 'Transiciones (pinturas)',
        'en': 'Transiciones (paintings)',
        'de': 'Transiciones (Gemälde)',
    },
    'Varias exposiciones colectivas': {
        'es': 'Varias exposiciones colectivas',
        'en': 'Various group exhibitions',
        'de': 'Verschiedene Gruppenausstellungen',
    },
}
PLACE = {
    'Festival de mimo': dict(es='Festival de mimo', en='Mime festival', de='Mime-Festival'),
    'Berlín': dict(es='Berlín', en='Berlin', de='Berlin'),
    'Bajo el patrocinio de la Embajada de la República del Perú': dict(
        es='Bajo el patrocinio de la Embajada de la República del Perú',
        en='Under the patronage of the Embassy of the Republic of Peru',
        de='Unter der Schirmherrschaft der Botschaft der Republik Peru'),
    'Spandau · Teufelsberg (Día del Monumento Abierto) · escuelas de Berlín': dict(
        es='Spandau · Teufelsberg (Día del Monumento Abierto) · escuelas de Berlín',
        en='Spandau · Teufelsberg (Open Monument Day) · Berlin schools',
        de='Spandau · Teufelsberg (Tag des offenen Denkmals) · Berliner Schulen'),
    'Theater Tableau, Basilea (Suiza)': dict(
        es='Theater Tableau, Basilea (Suiza)',
        en='Theater Tableau, Basel (Switzerland)',
        de='Theater Tableau, Basel (Schweiz)'),
    'Tokio, Japón': dict(es='Tokio, Japón', en='Tokyo, Japan', de='Tokio, Japan'),
    'Exposición colectiva, Berlín': dict(
        es='Exposición colectiva, Berlín',
        en='Group exhibition, Berlin',
        de='Gruppenausstellung, Berlin'),
    'Lima y América Latina': dict(
        es='Lima y América Latina',
        en='Lima and Latin America',
        de='Lima und Lateinamerika'),
}

def tr_place(place, lang):
    if place in PLACE:
        return PLACE[place][lang]
    # common fragments inside otherwise official place strings
    s = place
    if lang != 'es':
        s = s.replace('Berlín-Neukölln', 'Berlin-Neukölln' if lang == 'en' else 'Berlin-Neukölln')
        s = s.replace(', Berlín', ', Berlin')
        s = s.replace(' Berlín', ' Berlin')
        s = s.replace('Berlín —', 'Berlin —')
        if lang == 'en':
            s = s.replace(' — con ', ' — with ')
            s = s.replace(' y Javier', ' and Javier')
            s = s.replace('(con Tabea Langmann, Kultur Werkstadt)', '(with Tabea Langmann, Kultur Werkstadt)')
        else:
            s = s.replace(' — con ', ' — mit ')
            s = s.replace(' y Javier', ' und Javier')
            s = s.replace('(con Tabea Langmann, Kultur Werkstadt)', '(mit Tabea Langmann, Kultur Werkstadt)')
    return s

def tr_title(title, lang):
    if title in TITLE:
        return TITLE[title][lang]
    if lang != 'es' and 'con Tabea Langmann' in title:
        return title.replace('con Tabea Langmann', 'with Tabea Langmann' if lang == 'en' else 'mit Tabea Langmann')
    return title

COPY = {
    'es': {
        'html_lang': 'es',
        'doc_title': 'Catálogo (borrador)',
        'file_stem': 'catalogo-es',
        'cover_k': 'Catálogo · borrador 0.5 · noviembre 2026',
        'cover_sub': 'Esculturas de luz · Historias de luz · Teatro de figuras',
        'cover_place': 'Lima — Berlín',
        'footer': 'BORRADOR · por confirmar con Fernando',
        'h_shadow': 'Sombra y luz',
        'draft': 'borrador · por confirmar',
        'statement_note': 'Propuesta de Fernando Pérez Molinari: instalaciones escultóricas y propuesta escénica. Versión desarrollada a su petición (noviembre de 2026). Él pide presentarla a su propio nombre, no como Noktiluca. Su texto breve se conserva debajo, para comparar.',
        'statement_d1': 'Esta es una propuesta que presento como Fernando Pérez Molinari, tanto en forma de instalaciones escultóricas como de propuesta escénica. Explora la relación entre la luz, la sombra y el autoconocimiento, inspirada en la psicología analítica. Las figuras son esculturas de papel y alambre, ahuecadas desde dentro, para que la luz pueda habitarlas.',
        'statement_d2': 'En las instalaciones y en escena, estas figuras luminosas se encuentran con actores que interactúan con sus propias proyecciones. La obra cuestiona la identidad como superficie iluminada frente a la profundidad inconsciente. La dramaturgia visual plantea el paso del exterior al interior como un acto de despertar psíquico. Lo que se ve es la superficie iluminada; el camino de la obra es el paso hacia dentro, allí donde se encuentran la sombra y el autoconocimiento.',
        'statement_d3': 'Son Geschichten aus Licht, historias de luz, de Lima a Berlín. Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento. Las figuras no sustituyen la oscuridad: le piden que se haga consciente.',
        'statement_orig_note': 'Su texto breve, sin ampliar (inglés original, noviembre de 2026; español, traducción nuestra):',
        'statement_p1': 'El proyecto escénico explora la relación entre la luz, la sombra y el autoconocimiento, inspirado en la psicología analítica. A través de figuras luminosas que se ahuecan desde dentro y de actores que interactúan con sus propias proyecciones, cuestiona la identidad como superficie iluminada frente a la profundidad inconsciente.',
        'statement_p2': 'La dramaturgia visual plantea el paso del exterior al interior como un acto de despertar psíquico.',
        'statement_orig_jung': '«No se llega a la iluminación imaginando figuras de luz, sino haciendo consciente la oscuridad.»',
        'jung': '«No se llega a la iluminación imaginando figuras de luz, sino haciendo consciente la oscuridad.»',
        'jung_attr': '— Carl Gustav Jung',
        'eclipse_intro': 'Lo documentado, en palabras suyas — monólogo del personaje <i>Eclipse</i>, creado para «Elena y la luz secreta» (Instagram, 9-mar-2020; traducción nuestra del inglés):',
        'eclipse': '«Sé exactamente quién soy. Porque tú me creaste, soy parte de ti… Soy yo, mi querida Elena, lo que creció en la sombra del olvido y la indiferencia… ¡el eclipse solar de tus sueños!»',
        'dw': '«Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento.»',
        'dw_attr': '— Fernando Pérez Molinari, Deutsche Welle, «Alemania con acento», 2012.',
        'nokti': '«Elaborar esculturas de luz significa crear un mundo. Un mundo en el que sus habitantes sintetizan el juego de la luz y de la claridad, la forma y el color, el ritmo, la armonía y el movimiento.»',
        'nokti_attr': '— Fernando Pérez Molinari, programa «Geschichten aus Licht» (archivo del artista). Traducción nuestra del alemán.',
        'colorq': '«El color es nuestra huella personal, nuestra firma.»',
        'color_attr': '— El mismo programa. Traducción nuestra.',
        'h_sculptures': 'Las esculturas de luz',
        'sculptures': 'Figuras huecas de papel y alambre, parte de ellas iluminadas desde dentro, algunas casi a tamaño natural. Frágiles, dan «la sensación de vida y movimiento». Nacen de proyectos con niños y adultos que unen artes plásticas, danza y teatro; <i>noctiluca</i> es el organismo marino que brilla. En sus talleres se trabaja con malla de alambre, papel de arquitecto y engrudo de papel pintado; la luz es una vela de té o un LED.',
        'sculptures_src': 'Fuentes: art-in-berlin.de (Galerie Wedding 2012); Diplomacia Pública Perú (2012); Blog Klausenerplatz-Kiez (2015); Oranienburger Generalanzeiger, 13-09-2021; Deutsche Welle (2012).',
        'h_bio': 'Biografía',
        'bio1': 'Fernando Pérez Molinari nació en Lima, Perú, en 1972. Es bachiller en Artes Plásticas (pintura) por la Pontificia Universidad Católica del Perú. Entre 1996 y 2002 fue docente de arte en colegios y universidades de Perú, ilustrador en el ámbito periodístico y diseñador de escenografía y vestuario con grupos de teatro; organizó la Bienal de Lima (1996–98).',
        'bio2': 'En 2002, bajo el nombre «Noktiluca», empieza a producir esculturas de luz. Desde 2003 trabaja en Berlín como artista independiente: exposiciones y proyectos de arte y teatro, y desde 2005 dirige proyectos en escuelas primarias y de educación especial. Su primera exposición en Berlín fue «Heiliges Spiel» (Galerie Noir, 2006, con Daniela Duarte). Entre 2012 y 2013 presentó «NOCTILUCA – Geschichten aus Licht» en la Galerie Wedding, con el patrocinio de la Embajada del Perú.',
        'bio3': 'Desde 2015 trabaja como titiritero y, con su programa de animación, visita a niños y pacientes en la Charité (Campus Virchow), en el hospicio infantil de Cáritas y en residencias como Life Cure y Haus 1, en Berlín. En 2019 presentó «Papo und das Licht» en el Filmpark Babelsberg; en 2021, FOKO con Luise Grell y TEMPO con Stephanie Day. En 2023 aparece en la película «» (Ion de Sosa) como «Segundo testigo».',
        'bio_src': 'Fuentes: biografía del artista (2022) y CV (2018); archivo Promo; charlottenburger-kiez.de (2011); art-in-berlin.de; Caritas Berlin; IMDb. Faltan: premios, colecciones, medidas y precios.',
        'h_works': 'Obras',
        'meta': 'Año · medidas · técnica · disponibilidad · precio:',
        'to_confirm': 'por confirmar',
        'title_src': 'Fuente del título: Instagram @fernando_perez_molinari',
        'title_src_promo': 'Fuente: archivo Promo / programa «Geschichten aus Licht»',
        'flag_cv': 'solo CV / Bio 2022',
        'h_ex': 'Exposiciones y proyectos',
        'h_stage': 'Escena, pantalla y prensa',
        'mam_p': 'Mediometraje de ficción (Alemania–España), estreno mundial en el 71.º Festival de San Sebastián (Zabaltegi-Tabakalera) y presentado en Sitges 2023. Fernando Pérez Molinari figura en el reparto como «Segundo testigo».',
        'h_theatre': 'Teatro de figuras de luz',
        'theatre': '«Papo und das Licht» (2019, Filmpark Babelsberg; idea, creación y dirección suyas); FOKO con Luise Grell y TEMPO con Stephanie Day (2021); «Elenas Heimliches Licht» (2013); «Call of the Light» (Teufelsberg, 2013); «Der magische Garten» (2012, según la biografía 2022); «An/Aus. Geschichten aus Licht» (Theaterhaus Mitte / ACUD, 2018); Horrornächte del Filmpark Babelsberg; FoKo Walking-Act con Luise Grell (2023, 2025).',
        'h_press': 'Prensa',
        'press': 'Deutsche Welle «Alemania con acento» (15-02-2012) · Diplomacia Pública Perú, nota 482-12 (20-11-2012) · art-in-berlin.de / Galerie Wedding (2012) · Blog Klausenerplatz-Kiez (2015) · Oranienburger Generalanzeiger (13-09-2021) · Caritas Berlin. En el archivo Promo hay un clip de televisión con logo de rbb (nombre de archivo fechado el 7-02-2020; fecha de emisión por confirmar; no se identifica aquí con «Theodor-Tipps» de 2012). Sin verificar (enlaces del CV): Tagesspiegel 18-11-2011, RBB 24-06-2012, Weddingweiser 15-12-2012, Berliner Woche 03-09-2013.',
        'h_contact': 'Contacto',
        'contact': 'Instagram <a href="https://www.instagram.com/fernando_perez_molinari/">@fernando_perez_molinari</a> · Berlín, Alemania',
        'web_label': 'Sitio web',
        'complete': 'por completar',
        'prices': 'Contacto/precios:',
        'works': [
            ('Horse of light', [0],
             'Caballo de luz en papel. Foto: Bert Herden. Un caballo de luz ilustra la invitación a «Lichtskulpturen» (Galerie Café Tirree, 2014).'),
            ('The Labyrinth Guardian', [32, 47, 44],
             'Fotos de Bert Herden en la Galerie Wedding. Su CV registra una obra de título afín: «El guardián del laberinto invisible, sus demonios y sus dioses» (Spiegel Salon, 2011).'),
            ('Cloud woman', [26, 28, 30],
             'Fotos «at work». Su CV registra «Wolken … Woman» (2011, «Artist at Work», JungArt Berlin); la correspondencia está por confirmar.'),
            ('El Uno', [16, 95],
             'Personaje recurrente de las historias de luz: «mensajero y depositario de la esperanza universal» (Instagram, 10-mar-2020). Junto a «Luna» de Daniela Duarte.'),
            ('The Rape of Europa · The Rapture of Europa', [14], ''),
            ('Angel dance', [9], ''),
            ('Pez de luz · Rana de luz', [19, 20], ''),
            ('Milagros paralelos', [10, 35], ''),
            ('Citizen with migrant past', [11, 12], ''),
            ('«No, mofo, I\'m not Mary Poppins»', [33], ''),
            ('Drinker', [21], ''),
            ('When the sun doesn\'t shine · Bismarck spider (small puppet)', [53, 54], ''),
            ('Picaflor de los Andes · Andenkolibri', [], 'Según el programa «Geschichten aus Licht»: «Picaflor de los andes oder Andenkolibri, Noktiluca 2005 (Auftrag für den Karneval der Kulturen, Berlin)».', ('picaflor',)),
            ('Fliegende Kuh', [], '«Fliegende Kuh Lichtskulptur Noktiluca 2007», según la leyenda del mismo programa.', ('fliegende-kuh',)),
            ('Melken', [], '«Melken Lichtskulptur Noktiluca. Ausstellung Heiliges Spiel 2006 Galerie Noir, Berlin», según la leyenda del programa.', ('melken',)),
            ('Otorongo', [], 'Documento ilustrado del archivo Promo titulado «otorongo». Año, medidas y técnica por confirmar.', ('otorongo',)),
            ('Últimas noticias', [], 'Fotografías del archivo Promo tituladas «últimas noticias» (una de ellas «ohne Licht»).', ('ultimas-2', 'ultimas-ohne')),
            ('Angel guardián', [], 'Fotografía del archivo Promo. Puede relacionarse con «Angeles de la Guardia» (2012); queda por confirmar.', ('angel-guardian',)),
            ('Paiche', [31], 'También documentado en el archivo Promo (el paiche es un pez amazónico).', ('paiche',)),
        ],
    },
    'en': {
        'html_lang': 'en',
        'doc_title': 'Catalogue (draft)',
        'file_stem': 'catalogue-en',
        'cover_k': 'Catalogue · draft 0.5 · November 2026',
        'cover_sub': 'Sculptures of light · Stories of light · Figure theatre',
        'cover_place': 'Lima — Berlin',
        'footer': 'DRAFT · to be confirmed with Fernando',
        'h_shadow': 'Shadow and light',
        'draft': 'draft · to be confirmed',
        'statement_note': 'A proposal by Fernando Pérez Molinari: sculptural installations and a stage proposal. Developed at his request (November 2026). He asks that it be presented under his own name, not as Noktiluca. His short text is kept below, for comparison.',
        'statement_d1': 'This proposal I put forward as Fernando Pérez Molinari, both as sculptural installations and as a stage proposal. It explores the relationship between light, shadow, and self-knowledge, inspired by analytical psychology. The figures are sculptures of paper and wire, hollowed from within, so that light can inhabit them.',
        'statement_d2': 'In the installations and on stage, these luminous figures meet actors who interact with their own projections. The work questions identity as an illuminated surface versus unconscious depth. The visual dramaturgy frames the movement from exterior to interior as an act of psychic awakening. What can be seen is the lit surface; the path of the work is the passage inward, where shadow and self-knowledge meet.',
        'statement_d3': 'These are Geschichten aus Licht, stories of light, from Lima to Berlin. I try to play with the light that ordinary people carry inside, because light is movement. The figures do not replace the darkness; they ask it to become conscious.',
        'statement_orig_note': 'His short text, unexpanded (English original, November 2026):',
        'statement_p1': 'The stage project explores the relationship between light, shadow, and self-knowledge, inspired by analytical psychology. Through luminous figures that hollow out from within and actors interacting with their own projections, it questions identity as an illuminated surface versus unconscious depth.',
        'statement_p2': 'The visual dramaturgy frames the movement from exterior to interior as an act of psychic awakening.',
        'statement_orig_jung': '“One does not become enlightened by imagining figures of light, but by making the darkness conscious.”',
        'jung': '“One does not become enlightened by imagining figures of light, but by making the darkness conscious.”',
        'jung_attr': '— Carl Gustav Jung',
        'eclipse_intro': 'What is documented, in his own words — the monologue of the character <i>Eclipse</i>, created for “Elena and the Secret Light” (Instagram, 9 March 2020; original English):',
        'eclipse': '“You know exactly who I am. Because you created me, I am part of you… It’s me, my dear Elena, that which grew in the shadow of forgetfulness and indifference… the solar eclipse of your dreams!”',
        'dw': '“I try to play with the light that ordinary people carry inside them, because light is movement.”',
        'dw_attr': '— Fernando Pérez Molinari, Deutsche Welle, “Alemania con acento”, 2012 (translated from the Spanish interview).',
        'nokti': '“To work out sculptures of light is to make a world. A world in which its inhabitants synthesise the play of light and brightness, form and colour, rhythm, harmony and movement.”',
        'nokti_attr': '— Fernando Pérez Molinari, programme “Geschichten aus Licht” (artist’s archive). Translated by us from the German.',
        'colorq': '“Colour is our personal fingerprint, our signature.”',
        'color_attr': '— The same programme. Translated by us.',
        'h_sculptures': 'The sculptures of light',
        'sculptures': 'Hollow figures of paper and wire, some nearly life-size and partly lit from within. Fragile, they give, as the sources put it, “the sense of life and movement”. They grew out of projects with children and adults that combine the visual arts, dance and theatre; <i>noctiluca</i> is the luminous marine organism. In the workshops he leads, participants work with wire mesh, architect’s paper and wallpaper paste; the light is a tealight or an LED.',
        'sculptures_src': 'Sources: art-in-berlin.de (Galerie Wedding 2012); Diplomacia Pública Perú (2012); Blog Klausenerplatz-Kiez (2015); Oranienburger Generalanzeiger, 13 September 2021; Deutsche Welle (2012).',
        'h_bio': 'Biography',
        'bio1': 'Fernando Pérez Molinari was born in Lima, Peru, in 1972. He holds a Bachelor’s degree in Fine Arts (painting) from the Pontificia Universidad Católica del Perú. From 1996 to 2002 he taught art at schools and universities in Peru, worked as an illustrator in journalism, and designed sets and costumes for theatre groups; he also organised the Bienal de Lima (1996–98).',
        'bio2': 'In 2002, under the name “Noktiluca”, he began to produce sculptures of light. Since 2003 he has worked in Berlin as a freelance artist: exhibitions and art and theatre projects, and from 2005 he has led projects in primary and special-needs schools. His first exhibition in Berlin was “Heiliges Spiel” (Galerie Noir, 2006, with Daniela Duarte). In 2012–13 he presented “NOCTILUCA – Geschichten aus Licht” at Galerie Wedding, under the patronage of the Embassy of Peru.',
        'bio3': 'Since 2015 he has worked as a puppeteer and, with his animation programme, visits children and patients at the Charité (Campus Virchow), in the Caritas children’s hospice and in care homes such as Life Cure and Haus 1, in Berlin. In 2019 he presented “Papo und das Licht” at Filmpark Babelsberg; in 2021, FOKO with Luise Grell and TEMPO with Stephanie Day. In 2023 he appears in the film “” (Ion de Sosa) as “Segundo testigo” (Second witness).',
        'bio_src': 'Sources: artist’s biography (2022) and CV (2018); Promo archive; charlottenburger-kiez.de (2011); art-in-berlin.de; Caritas Berlin; IMDb. Still to be completed: awards, collections, sizes and prices.',
        'h_works': 'Works',
        'meta': 'Year · dimensions · technique · availability · price:',
        'to_confirm': 'to be confirmed',
        'title_src': 'Source of the title: Instagram @fernando_perez_molinari',
        'title_src_promo': 'Source: Promo archive / programme “Geschichten aus Licht”',
        'flag_cv': 'CV / Bio 2022 only',
        'h_ex': 'Exhibitions and projects',
        'h_stage': 'Stage, screen and press',
        'mam_p': 'A fiction medium-length film (Germany–Spain), world premiere at the 71st San Sebastián Film Festival (Zabaltegi-Tabakalera) and shown at Sitges 2023. Fernando Pérez Molinari is credited in the cast as “Segundo testigo” (Second witness).',
        'h_theatre': 'Light-figure theatre',
        'theatre': '“Papo und das Licht” (2019, Filmpark Babelsberg; his idea, creation and direction); FOKO with Luise Grell and TEMPO with Stephanie Day (2021); “Elenas Heimliches Licht” (2013); “Call of the Light” (Teufelsberg, 2013); “Der magische Garten” (2012, according to the 2022 biography); “An/Aus. Geschichten aus Licht” (Theaterhaus Mitte / ACUD, 2018); the Horrornächte at Filmpark Babelsberg; FoKo Walking-Act with Luise Grell (2023, 2025).',
        'h_press': 'Press',
        'press': 'Deutsche Welle “Alemania con acento” (15 February 2012) · Diplomacia Pública Perú, briefing 482-12 (20 November 2012) · art-in-berlin.de / Galerie Wedding (2012) · Blog Klausenerplatz-Kiez (2015) · Oranienburger Generalanzeiger (13 September 2021) · Caritas Berlin. The Promo archive holds a television clip with the rbb logo (filename dated 7 February 2020; broadcast date to be confirmed; not identified here with the 2012 “Theodor-Tipps” listing). Unverified (links from the CV): Tagesspiegel 18 November 2011, RBB 24 June 2012, Weddingweiser 15 December 2012, Berliner Woche 3 September 2013.',
        'h_contact': 'Contact',
        'contact': 'Instagram <a href="https://www.instagram.com/fernando_perez_molinari/">@fernando_perez_molinari</a> · Berlin, Germany',
        'web_label': 'Website',
        'complete': 'to be completed',
        'prices': 'Contact / prices:',
        'works': [
            ('Horse of light', [0],
             'A paper horse of light. Photo: Bert Herden. A horse of light also illustrates the invitation to “Lichtskulpturen” (Galerie Café Tirree, 2014).'),
            ('The Labyrinth Guardian', [32, 47, 44],
             'Photographs by Bert Herden at Galerie Wedding. His CV lists a work with a related title: “The Guardian of the Invisible Labyrinth, his demons and his gods” (Spiegel Salon, 2011).'),
            ('Cloud woman', [26, 28, 30],
             'Photographs tagged “at work”. His CV lists “Wolken … Woman” (2011, “Artist at Work”, JungArt Berlin); whether the photographs belong to that event is to be confirmed.'),
            ('El Uno', [16, 95],
             'A recurring character in the stories of light: “messenger and depositary of universal hope” (his own words on Instagram, 10 March 2020). Shown with “Luna”, a work by Daniela Duarte.'),
            ('The Rape of Europa · The Rapture of Europa', [14], ''),
            ('Angel dance', [9], ''),
            ('Pez de luz · Rana de luz', [19, 20], ''),
            ('Milagros paralelos', [10, 35], ''),
            ('Citizen with migrant past', [11, 12], ''),
            ('«No, mofo, I\'m not Mary Poppins»', [33], ''),
            ('Drinker', [21], ''),
            ('When the sun doesn\'t shine · Bismarck spider (small puppet)', [53, 54], ''),
            ('Picaflor de los Andes · Andenkolibri', [], 'According to the programme “Geschichten aus Licht”: “Picaflor de los andes oder Andenkolibri, Noktiluca 2005 (commission for the Carnival of Cultures, Berlin).”', ('picaflor',)),
            ('Fliegende Kuh', [], '“Fliegende Kuh Lichtskulptur Noktiluca 2007”, according to the caption in the same programme.', ('fliegende-kuh',)),
            ('Melken', [], '“Melken Lichtskulptur Noktiluca. Ausstellung Heiliges Spiel 2006 Galerie Noir, Berlin”, according to the programme caption.', ('melken',)),
            ('Otorongo', [], 'Illustrated document from the Promo archive titled “otorongo”. Year, size and technique to be confirmed.', ('otorongo',)),
            ('Últimas noticias', [], 'Photographs from the Promo archive titled “últimas noticias” (one of them “ohne Licht”).', ('ultimas-2', 'ultimas-ohne')),
            ('Angel guardián', [], 'Photograph from the Promo archive. It may relate to “Angeles de la Guardia” (2012); that remains to be confirmed.', ('angel-guardian',)),
            ('Paiche', [31], 'Also documented in the Promo archive (the paiche is an Amazonian fish).', ('paiche',)),
        ],
    },
    'de': {
        'html_lang': 'de',
        'doc_title': 'Katalog (Entwurf)',
        'file_stem': 'katalog-de',
        'cover_k': 'Katalog · Entwurf 0.5 · November 2026',
        'cover_sub': 'Lichtskulpturen · Geschichten aus Licht · Figurentheater',
        'cover_place': 'Lima — Berlin',
        'footer': 'ENTWURF · mit Fernando zu bestätigen',
        'h_shadow': 'Schatten und Licht',
        'draft': 'Entwurf · zu bestätigen',
        'statement_note': 'Ein Vorschlag von Fernando Pérez Molinari: skulpturale Installationen und ein Bühnenvorschlag. Auf seine Bitte hin vertieft (November 2026). Er bittet, die Idee unter seinem eigenen Namen vorzustellen, nicht als Noktiluca. Sein kurzer Wortlaut steht darunter, zum Vergleich.',
        'statement_d1': 'Diesen Vorschlag unterbreite ich als Fernando Pérez Molinari, sowohl als skulpturale Installationen als auch als Bühnenvorschlag. Er erkundet die Beziehung zwischen Licht, Schatten und Selbsterkenntnis, inspiriert von der analytischen Psychologie. Die Figuren sind Skulpturen aus Papier und Draht, von innen ausgehöhlt, damit Licht in ihnen wohnen kann.',
        'statement_d2': 'In den Installationen und auf der Bühne begegnen diese leuchtenden Figuren Schauspielern, die mit ihren eigenen Projektionen interagieren. Die Arbeit stellt die Identität als erleuchtete Oberfläche der unbewussten Tiefe gegenüber. Die visuelle Dramaturgie fasst den Weg vom Äußeren zum Inneren als einen Akt psychischen Erwachens. Sichtbar ist die erleuchtete Oberfläche; der Weg der Arbeit ist der Gang nach innen, dort wo Schatten und Selbsterkenntnis einander begegnen.',
        'statement_d3': 'Es sind Geschichten aus Licht, getragen von Lima nach Berlin. Ich versuche, mit dem Licht zu spielen, das ganz normale Menschen in sich tragen, denn Licht ist Bewegung. Die Figuren ersetzen die Dunkelheit nicht; sie bitten sie, bewusst zu werden.',
        'statement_orig_note': 'Sein kurzer Text, ohne Erweiterung (englisches Original, November 2026; Deutsch von uns übersetzt):',
        'statement_p1': 'Das Bühnenprojekt erkundet die Beziehung zwischen Licht, Schatten und Selbsterkenntnis, inspiriert von der analytischen Psychologie. Durch leuchtende Figuren, die sich von innen aushöhlen, und durch Schauspieler, die mit ihren eigenen Projektionen interagieren, stellt es die Identität als erleuchtete Oberfläche der unbewussten Tiefe gegenüber.',
        'statement_p2': 'Die visuelle Dramaturgie fasst den Weg vom Äußeren zum Inneren als einen Akt psychischen Erwachens.',
        'statement_orig_jung': '„Man wird nicht erleuchtet, indem man Lichtgestalten imaginiert, sondern indem man die Dunkelheit bewusst macht.“',
        'jung': '„Man wird nicht erleuchtet, indem man Lichtgestalten imaginiert, sondern indem man die Dunkelheit bewusst macht.“',
        'jung_attr': '— Carl Gustav Jung',
        'eclipse_intro': 'Was dokumentiert ist, in seinen eigenen Worten — der Monolog der Figur <i>Eclipse</i>, entstanden für „Elenas geheimes Licht“ (Instagram, 9. März 2020; Übersetzung aus dem Englischen von uns):',
        'eclipse': '„Du weißt genau, wer ich bin. Weil du mich erschaffen hast, bin ich ein Teil von dir … Ich bin es, meine liebe Elena, was im Schatten des Vergessens und der Gleichgültigkeit gewachsen ist … die Sonnenfinsternis deiner Träume!“',
        'dw': '„Ich versuche, mit dem Licht zu spielen, das ganz normale Menschen in sich tragen, denn Licht ist Bewegung.“',
        'dw_attr': '— Fernando Pérez Molinari, Deutsche Welle, „Alemania con acento“, 2012 (übersetzt aus dem spanischen Interview).',
        'nokti': '„Die Ausarbeitung von Lichtskulpturen bedeutet die Herstellung einer Welt. Eine Welt, in der ihre Bewohner das Spiel des Lichts und der Helligkeit, die Form und die Farbe, den Rhythmus, die Harmonie und die Bewegung synthetisieren.“',
        'nokti_attr': '— Fernando Pérez Molinari, Programm „Geschichten aus Licht“ (Archiv des Künstlers).',
        'colorq': '„Die Farbe ist unser persönlicher Fingerabdruck, unsere Unterschrift.“',
        'color_attr': '— Dasselbe Programm.',
        'h_sculptures': 'Die Lichtskulpturen',
        'sculptures': 'Hohle Figuren aus Papier und Draht, zum Teil von innen beleuchtet, einige nahezu lebensgroß. Zerbrechlich, vermitteln sie laut den Quellen „das Gefühl von Leben und Bewegung“. Sie entstanden aus Projekten mit Kindern und Erwachsenen, in denen sich Bildende Kunst, Tanz und Theater verbinden; <i>Noctiluca</i> ist das Meeresleuchttierchen. In seinen Workshops wird mit Kaninchendraht, Architektenpapier und Tapetenkleister gearbeitet; das Licht ist ein Teelicht oder eine LED.',
        'sculptures_src': 'Quellen: art-in-berlin.de (Galerie Wedding 2012); Diplomacia Pública Perú (2012); Blog Klausenerplatz-Kiez (2015); Oranienburger Generalanzeiger, 13.9.2021; Deutsche Welle (2012).',
        'h_bio': 'Biografie',
        'bio1': 'Fernando Pérez Molinari wurde 1972 in Lima, Peru, geboren. Er schloss sein Studium der Bildenden Kunst (Schwerpunkt Malerei) an der Pontificia Universidad Católica del Perú mit dem Bachelor ab. Von 1996 bis 2002 unterrichtete er Kunst an Schulen und Universitäten in Peru, arbeitete als Illustrator im publizistischen Bereich und als Bühnen- und Kostümbildner für Theatergruppen; außerdem organisierte er die Bienal de Lima (1996–98).',
        'bio2': '2002 begann er unter dem Namen „Noktiluca“, Lichtskulpturen zu schaffen. Seit 2003 arbeitet er in Berlin als freischaffender Künstler: Ausstellungen sowie Kunst- und Theaterprojekte; seit 2005 leitet er Projekte an Grund- und Sonderschulen. Seine erste Ausstellung in Berlin war „Heiliges Spiel“ (Galerie Noir, 2006, mit Daniela Duarte). 2012–13 zeigte er „NOCTILUCA – Geschichten aus Licht“ in der Galerie Wedding, unter der Schirmherrschaft der Botschaft von Peru.',
        'bio3': 'Seit 2015 arbeitet er als Puppenspieler und besucht mit seinem Animationsprogramm Kinder und Patienten an der Charité (Campus Virchow), im Caritas-Kinderhospiz und in Pflegeheimen wie Life Cure und Haus 1 in Berlin. 2019 zeigte er „Papo und das Licht“ im Filmpark Babelsberg; 2021 FOKO mit Luise Grell und TEMPO mit Stephanie Day. 2023 ist er im Film „“ (Ion de Sosa) als „Segundo testigo“ (Zweiter Zeuge) zu sehen.',
        'bio_src': 'Quellen: Biografie des Künstlers (2022) und Lebenslauf (2018); Promo-Archiv; charlottenburger-kiez.de (2011); art-in-berlin.de; Caritas Berlin; IMDb. Noch zu ergänzen: Preise, Sammlungen, Maße und Preise der Werke.',
        'h_works': 'Werke',
        'meta': 'Jahr · Maße · Technik · Verfügbarkeit · Preis:',
        'to_confirm': 'zu bestätigen',
        'title_src': 'Quelle des Titels: Instagram @fernando_perez_molinari',
        'title_src_promo': 'Quelle: Promo-Archiv / Programm „Geschichten aus Licht“',
        'flag_cv': 'nur Lebenslauf / Bio 2022',
        'h_ex': 'Ausstellungen und Projekte',
        'h_stage': 'Bühne, Film und Presse',
        'mam_p': 'Fiktionaler Mittellanger Film (Deutschland–Spanien), Weltpremiere auf dem 71. Festival de San Sebastián (Zabaltegi-Tabakalera) und gezeigt in Sitges 2023. Fernando Pérez Molinari steht in der Besetzung als „Segundo testigo“ (Zweiter Zeuge).',
        'h_theatre': 'Lichtfiguren-Theater',
        'theatre': '„Papo und das Licht“ (2019, Filmpark Babelsberg; Idee, Kreation und Regie von ihm); FOKO mit Luise Grell und TEMPO mit Stephanie Day (2021); „Elenas Heimliches Licht“ (2013); „Call of the Light“ (Teufelsberg, 2013); „Der magische Garten“ (2012, laut Biografie 2022); „An/Aus. Geschichten aus Licht“ (Theaterhaus Mitte / ACUD, 2018); die Horrornächte im Filmpark Babelsberg; FoKo Walking-Act mit Luise Grell (2023, 2025).',
        'h_press': 'Presse',
        'press': 'Deutsche Welle „Alemania con acento“ (15.2.2012) · Diplomacia Pública Perú, Mitteilung 482-12 (20.11.2012) · art-in-berlin.de / Galerie Wedding (2012) · Blog Klausenerplatz-Kiez (2015) · Oranienburger Generalanzeiger (13.9.2021) · Caritas Berlin. Im Promo-Archiv liegt ein Fernsehclip mit rbb-Logo (Dateiname vom 7.2.2020; Sendedatum zu bestätigen; hier nicht mit den „Theodor-Tipps“ von 2012 gleichgesetzt). Ungeprüft (Links aus dem Lebenslauf): Tagesspiegel 18.11.2011, RBB 24.6.2012, Weddingweiser 15.12.2012, Berliner Woche 3.9.2013.',
        'h_contact': 'Kontakt',
        'contact': 'Instagram <a href="https://www.instagram.com/fernando_perez_molinari/">@fernando_perez_molinari</a> · Berlin, Deutschland',
        'web_label': 'Website',
        'complete': 'zu ergänzen',
        'prices': 'Kontakt / Preise:',
        'works': [
            ('Horse of light', [0],
             'Ein Lichtpferd aus Papier. Foto: Bert Herden. Ein Lichtpferd illustriert auch die Einladung zu „Lichtskulpturen“ (Galerie Café Tirree, 2014).'),
            ('The Labyrinth Guardian', [32, 47, 44],
             'Fotos von Bert Herden in der Galerie Wedding. Sein Lebenslauf nennt ein Werk mit verwandtem Titel: „The Guardian of the Invisible Labyrinth, his demons and his gods“ (Spiegel Salon, 2011).'),
            ('Cloud woman', [26, 28, 30],
             'Fotos mit dem Vermerk „at work“. Sein Lebenslauf nennt „Wolken … Woman“ (2011, „Artist at Work“, JungArt Berlin); ob die Fotos zu diesem Ereignis gehören, ist zu bestätigen.'),
            ('El Uno', [16, 95],
             'Wiederkehrende Figur der Geschichten aus Licht: „Bote und Verwahrer der universellen Hoffnung“ (seine eigenen Worte auf Instagram, 10. März 2020). Gezeigt neben „Luna“, einem Werk von Daniela Duarte.'),
            ('The Rape of Europa · The Rapture of Europa', [14], ''),
            ('Angel dance', [9], ''),
            ('Pez de luz · Rana de luz', [19, 20], ''),
            ('Milagros paralelos', [10, 35], ''),
            ('Citizen with migrant past', [11, 12], ''),
            ('«No, mofo, I\'m not Mary Poppins»', [33], ''),
            ('Drinker', [21], ''),
            ('When the sun doesn\'t shine · Bismarck spider (small puppet)', [53, 54], ''),
            ('Picaflor de los Andes · Andenkolibri', [], 'Laut dem Programm „Geschichten aus Licht“: „Picaflor de los andes oder Andenkolibri, Noktiluca 2005 (Auftrag für den Karneval der Kulturen, Berlin)“.', ('picaflor',)),
            ('Fliegende Kuh', [], '„Fliegende Kuh Lichtskulptur Noktiluca 2007“, laut Bildunterschrift desselben Programms.', ('fliegende-kuh',)),
            ('Melken', [], '„Melken Lichtskulptur Noktiluca. Ausstellung Heiliges Spiel 2006 Galerie Noir, Berlin“, laut Bildunterschrift im Programm.', ('melken',)),
            ('Otorongo', [], 'Bebildertes Dokument aus dem Promo-Archiv mit dem Titel „otorongo“. Jahr, Maße und Technik zu bestätigen.', ('otorongo',)),
            ('Últimas noticias', [], 'Fotografien aus dem Promo-Archiv mit dem Titel „últimas noticias“ (eine davon „ohne Licht“).', ('ultimas-2', 'ultimas-ohne')),
            ('Angel guardián', [], 'Fotografie aus dem Promo-Archiv. Sie könnte mit „Angeles de la Guardia“ (2012) zusammenhängen; das bleibt zu bestätigen.', ('angel-guardian',)),
            ('Paiche', [31], 'Ebenfalls im Promo-Archiv dokumentiert (der Paiche ist ein amazonischer Fisch).', ('paiche',)),
        ],
    },
}

CSS = '''
@font-face{font-family:CG;font-weight:300;font-style:normal;src:url(../site/assets/fonts/cormorant-garamond-latin-300-normal.woff2) format("woff2")}
@font-face{font-family:CG;font-weight:400;font-style:normal;src:url(../site/assets/fonts/cormorant-garamond-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:CG;font-weight:400;font-style:italic;src:url(../site/assets/fonts/cormorant-garamond-latin-400-italic.woff2) format("woff2")}
@font-face{font-family:IN;font-weight:400;font-style:normal;src:url(../site/assets/fonts/inter-latin-400-normal.woff2) format("woff2")}
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;background:#07060a;color:#ece4d4;font:10pt/1.55 IN,Helvetica,Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;min-height:297mm;height:297mm;padding:18mm 17mm 16mm;page-break-after:always;break-after:page;overflow:hidden;position:relative;background:#07060a}
.pg.auto{height:auto;min-height:297mm;overflow:visible}
.pg .foot{position:absolute;bottom:8mm;left:17mm;right:17mm;font-size:7pt;letter-spacing:.18em;color:#b78f45;text-transform:uppercase}
.pg.auto .foot{position:static;margin-top:14mm}
h1{font:300 46pt/1 CG,Georgia,"Times New Roman",serif;margin:0}
h1 i{color:#f2b45a;font-style:italic}
h2{font:300 24pt CG,Georgia,serif;color:#f2b45a;margin:0 0 6mm}
h3{font:400 18pt CG,Georgia,serif;margin:3mm 0 1mm}
.cover{padding:0}
.cover img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.8}
.cover:before{content:"";position:absolute;inset:0;background:linear-gradient(0deg,#07060a 12%,transparent 60%),linear-gradient(180deg,#07060a 0,transparent 25%);z-index:1}
.cover .t{position:absolute;left:17mm;bottom:40mm;z-index:2}
.cover .t p{font:300 15pt/1.35 CG,Georgia,serif;margin:5mm 0 0}
.cover .foot{z-index:2;color:#e9c27a}
.k{font-size:7.5pt;letter-spacing:.25em;text-transform:uppercase;color:#f2b45a;font-family:IN,sans-serif}
.dr{background:#e9c27a;color:#1a1206;font-size:6.5pt;letter-spacing:.1em;text-transform:uppercase;padding:1px 5px;border-radius:2px;font-family:IN,sans-serif;white-space:nowrap;display:inline-block;vertical-align:middle}
.box{border:1px dashed #b78f45;padding:6mm;margin:5mm 0;background:#e9c27a10}
blockquote{font:300 16pt/1.3 CG,Georgia,serif;margin:6mm 0;padding-left:5mm;border-left:2px solid #f2b45a}
.w{margin-bottom:8mm}
.ims{display:flex;gap:2mm;height:80mm}
.ims img{flex:1;min-width:0;object-fit:cover;height:100%}
.bio-photos{display:flex;flex-wrap:wrap;gap:3mm;margin:5mm 0 2mm}
.bio-photos figure{flex:1 1 55mm;margin:0;min-width:55mm;max-width:48%}
.bio-photos img{width:100%;height:52mm;object-fit:cover;display:block;background:#111}
.bio-photos figcaption{font-size:7.2pt;line-height:1.35;margin-top:1.5mm;color:#c9c0ae}

.meta{font-size:7.5pt;color:#9a927f}
.y{font:300 17pt CG,Georgia,serif;color:#f2b45a;margin:4mm 0 1mm;break-inside:avoid;break-after:avoid;page-break-after:avoid}
.e{font-size:8.4pt;margin:0 0 2.2mm;break-inside:avoid;page-break-inside:avoid}
.x{color:#b9b09b;font-size:8pt}
.yg{break-inside:auto}
.cols{columns:2;column-gap:8mm}
p{margin:0 0 3mm}
.s{font-size:7.5pt;color:#9a927f}
a{color:#f2b45a}
'''

def build(lang):
    C = COPY[lang]
    works_html = ''
    works = C['works']
    for k in range(0, len(works), 2):
        works_html += f'<section class="pg"><h2>{C["h_works"]}</h2>'
        for item in works[k:k+2]:
            title, ns, d, *rest = item
            promo = rest[0] if rest else ()
            paths = [img(n) for n in (ns or [])[:3]]
            if len(paths) < 3:
                for name in promo or ():
                    if len(paths) >= 3:
                        break
                    paths.append(pimg(name))
            ims = ''.join(f'<img src="{src}" alt="">' for src in paths)
            desc = f'<p>{d}</p>' if d else ''
            tsrc = C["title_src"] if ns else C["title_src_promo"]
            works_html += (
                f'<div class="w"><div class="ims n{len(paths)}">{ims}</div>'
                f'<h3>{title}</h3>{desc}'
                f'<p class="meta">{C["meta"]} <span class="dr">{C["to_confirm"]}</span>'
                f' · {tsrc}</p></div>'
            )
        works_html += f'<div class="foot">{C["footer"]}</div></section>'

    ex = ''
    cur = None
    for (y, knd, title, place, extra, srcs, cf) in pages2.EX:
        if y != cur:
            if cur is not None:
                ex += '</div>'
            ex += f'<div class="yg"><div class="y">{y}</div>'
            cur = y
        extra_html = ''
        if extra:
            extra_html = f'<div class="x">{lang_span(T(*extra), lang)}</div>'
        flag = ''
        if cf == 'mid':
            flag = f' <span class="dr">{C["flag_cv"]}</span>'
        elif cf == 'lo':
            flag = f' <span class="dr">{C["to_confirm"]}</span>'
        ex += (
            f'<div class="e"><b>{tr_title(title, lang)}</b> — {tr_place(place[0], lang)}'
            f'{flag}{extra_html}</div>'
        )
    if cur is not None:
        ex += '</div>'

    return f'''<!doctype html>
<html lang="{C["html_lang"]}">
<meta charset="utf-8">
<title>{C["doc_title"]} — {NAME}</title>
<style>{CSS}</style>
<section class="pg cover">
  <img src="{img(0)}" alt="">
  <div class="t">
    <div class="k">{C["cover_k"]}</div>
    <h1>Fernando<br><i>Pérez</i> Molinari</h1>
    <p>{C["cover_sub"]}<br>{C["cover_place"]}</p>
  </div>
  <div class="foot">{C["footer"]}</div>
</section>

<section class="pg auto">
  <h2>{C["h_shadow"]}</h2>
  <p class="s">{C["statement_note"]}</p>
  <p>{C["statement_d1"]}</p>
  <p>{C["statement_d2"]}</p>
  <p>{C["statement_d3"]}</p>
  <blockquote>{C["jung"]}</blockquote>
  <p class="s">{C["jung_attr"]}</p>
  <p class="s" style="margin-top:6mm">{C["statement_orig_note"]}</p>
  <p>{C["statement_p1"]}</p>
  <p>{C["statement_p2"]}</p>
  <blockquote>{C["statement_orig_jung"]}</blockquote>
  <p class="s">{C["jung_attr"]}</p>
  <p>{C["eclipse_intro"]}</p>
  <blockquote>{C["eclipse"]}</blockquote>
  <p>{C["dw"]} <span class="s">{C["dw_attr"]}</span></p>
  <blockquote>{C["nokti"]}</blockquote>
  <p class="s">{C["nokti_attr"]}</p>
  <p>{C["colorq"]} <span class="s">{C["color_attr"]}</span></p>
  <h3 style="margin-top:8mm">{C["h_sculptures"]}</h3>
  <p>{C["sculptures"]}</p>
  <p class="s">{C["sculptures_src"]}</p>
  <div class="foot">{C["footer"]}</div>
</section>

<section class="pg auto">
  <h2>{C["h_bio"]}</h2>
  <p>{C["bio1"]}</p>
  <p>{C["bio2"]}</p>
  <p>{C["bio3"]}</p>
  {bio_photos_html(lang)}
  <p class="s">{C["bio_src"]} <span class="dr">{C["to_confirm"]}</span></p>
  <div class="foot">{C["footer"]}</div>
</section>

{works_html}

<section class="pg auto">
  <h2>{C["h_ex"]}</h2>
  <div class="cols">{ex}</div>
  <div class="foot">{C["footer"]}</div>
</section>

<section class="pg">
  <h2>{C["h_stage"]}</h2>
  <h3>«» (Ion de Sosa, 2023)</h3>
  <p>{C["mam_p"]} <span class="dr">{C["to_confirm"]}</span></p>
  <h3>{C["h_theatre"]}</h3>
  <p>{C["theatre"]}</p>
  <h3>{C["h_press"]}</h3>
  <p class="s">{C["press"]}</p>
  <h3 style="margin-top:12mm">{C["h_contact"]}</h3>
  <p>{C["contact"]}</p>
  <p>{C["web_label"]}: <span class="dr">{C["to_confirm"]}</span> &nbsp;·&nbsp; {C["prices"]} <span class="dr">{C["complete"]}</span></p>
  <img src="../site/assets/img/docs/instagram-qr.png" alt="Instagram QR" style="width:30mm;background:#fff;padding:2mm;margin-top:4mm">
  <div class="foot">{C["footer"]}</div>
</section>
</html>
'''

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    paths = {}
    for lang in ('es', 'en', 'de'):
        html = build(lang)
        dest = os.path.join(OUT_DIR, COPY[lang]['file_stem'] + '.html')
        with open(dest, 'w', encoding='utf-8') as f:
            f.write(html)
        paths[lang] = dest
        print('wrote', dest, len(html))
    # keep the earlier Spanish filename as a copy of the ES file
    import shutil
    shutil.copy(paths['es'], os.path.join(OUT_DIR, 'catalogo-borrador.html'))
    return paths

if __name__ == '__main__':
    main()
