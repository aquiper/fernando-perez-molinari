# -*- coding: utf-8 -*-
import re,os,sys,html as H
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from gallery import *
import pages2
def ES(s):
    m=re.search(r'<span data-l="es">(.*?)</span><span data-l="en">',s,re.S)
    return m.group(1) if m else s
def img(n,big=True):
    i=BYN[n]; return f'../site/assets/img/{i["code"]}.jpg'
works=[
 ('Horse of light',[0],'Caballo de luz en papel. Foto: Bert Herden. Un caballo de luz ilustra la invitación a «Lichtskulpturen» (Galerie Café Tirree, 2014).'),
 ('The Labyrinth Guardian',[32,47,44],'Fotos de Bert Herden en la Galerie Wedding. Su CV registra una obra de título afín: «El guardián del laberinto invisible, sus demonios y sus dioses» (Spiegel Salon, 2011).'),
 ('Cloud woman',[26,28,30],'Fotos «at work». Su CV registra «Wolken … Woman» (2011, «Artist at Work», JungArt Berlin); la correspondencia está por confirmar.'),
 ('El Uno',[16,95],'Personaje recurrente de las historias de luz: «mensajero y depositario de la esperanza universal» (Instagram, 10-mar-2020). Junto a «Luna» de Daniela Duarte.'),
 ('The Rape of Europa · The Rapture of Europa',[14],''),
 ('Angel dance',[9],''),
 ('Pez de luz · Rana de luz',[19,20],''),
 ('Milagros paralelos',[10,35],''),
 ('Citizen with migrant past',[11,12],''),
 ('«No, mofo, I\'m not Mary Poppins»',[33],''),
 ('Drinker',[21],''),
 ('When the sun doesn\'t shine · Bismarck spider (small puppet)',[53,54],''),
]
wp=''
for k in range(0,len(works),2):
    wp+='<section class="pg"><h2>Obras</h2>'
    for t,ns,d in works[k:k+2]:
        ims=''.join(f'<img src="{img(n)}">' for n in ns[:3])
        wp+=f'<div class="w"><div class="ims n{len(ns[:3])}">{ims}</div><h3>{t}</h3><p>{d}</p><p class="meta">Año · medidas · técnica · disponibilidad · precio: <span class="dr">por confirmar</span> · Fuente del título: Instagram @fernando_perez_molinari</p></div>'
    wp+='</section>'
ex=''
cur=None
for (y,k,t,place,extra,srcs,cf) in pages2.EX:
    if y!=cur: ex+=f'<div class="y">{y}</div>'; cur=y
    e=f'<div class="x">{ES(T(*extra))}</div>' if extra else ''
    flag='' if cf=='hi' else ('<span class="dr">solo CV</span>' if cf=='mid' else '<span class="dr">por confirmar</span>')
    ex+=f'<div class="e"><b>{t}</b> — {place[0]} {flag}{e}</div>'
doc=f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Catálogo (borrador) — {NAME}</title>
<style>
@font-face{{font-family:CG;font-weight:300;src:url(../site/assets/fonts/cormorant-garamond-latin-300-normal.woff2)}}
@font-face{{font-family:CG;font-weight:400;src:url(../site/assets/fonts/cormorant-garamond-latin-400-normal.woff2)}}
@font-face{{font-family:CG;font-style:italic;src:url(../site/assets/fonts/cormorant-garamond-latin-400-italic.woff2)}}
@font-face{{font-family:IN;src:url(../site/assets/fonts/inter-latin-400-normal.woff2)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}body{{margin:0;background:#07060a;color:#ece4d4;font:10pt/1.55 IN,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;padding:18mm 17mm;page-break-after:always;overflow:hidden;position:relative;background:#07060a}}
.pg:after{{content:"BORRADOR · por confirmar con Fernando";position:absolute;bottom:8mm;left:17mm;font-size:7pt;letter-spacing:.2em;color:#b78f45;text-transform:uppercase}}
h1{{font:300 46pt/1 CG;margin:0}}h1 i{{color:#f2b45a}}h2{{font:300 24pt CG;color:#f2b45a;margin:0 0 6mm}}h3{{font:400 18pt CG;margin:3mm 0 1mm}}
.cover{{padding:0}}.cover img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.8}}.cover:before{{content:"";position:absolute;inset:0;background:linear-gradient(0deg,#07060a 12%,transparent 60%),linear-gradient(180deg,#07060a 0,transparent 25%);z-index:1}}
.cover .t{{position:absolute;left:17mm;bottom:40mm;z-index:2}}.cover .t p{{font:300 15pt CG;margin:5mm 0 0}}
.k{{font-size:7.5pt;letter-spacing:.25em;text-transform:uppercase;color:#f2b45a}}
.dr{{background:#e9c27a;color:#1a1206;font-size:6.5pt;letter-spacing:.1em;text-transform:uppercase;padding:1px 5px;border-radius:2px}}
.box{{border:1px dashed #b78f45;padding:6mm;margin:5mm 0;background:#e9c27a10}}
blockquote{{font:300 16pt/1.3 CG;margin:6mm 0;padding-left:5mm;border-left:2px solid #f2b45a}}
.w{{margin-bottom:9mm}}.ims{{display:flex;gap:2mm;height:84mm}}.ims img{{flex:1;min-width:0;object-fit:cover;height:100%}}.ims.n1 img{{max-width:100%}}.meta{{font-size:7.5pt;color:#9a927f}}
.y{{font:300 17pt CG;color:#f2b45a;margin:4mm 0 1mm}}.e{{font-size:8.6pt;margin:0 0 1.2mm}}.x{{color:#b9b09b;font-size:8pt}}
.auto{{height:auto;min-height:297mm;overflow:visible}}.cols{{columns:2;column-gap:9mm}}.cols .y,.cols .e{{break-inside:avoid}}
p{{margin:0 0 3mm}}.s{{font-size:7.5pt;color:#9a927f}}
a{{color:#f2b45a}}
</style>
<section class="pg cover"><img src="{img(0)}"><div class="t"><div class="k">Catálogo · borrador 0.1 · noviembre 2026</div><h1>Fernando<br><i>Pérez</i> Molinari</h1><p>Esculturas de luz · Historias de luz · Teatro de figuras<br>Lima — Berlín</p></div></section>

<section class="pg"><h2>Sombra y luz</h2>
<div class="box"><span class="dr">borrador · por confirmar</span><p style="margin-top:3mm"><b>Espacio reservado para el texto del artista.</b> Fernando ha contado que la base conceptual de su obra es la idea de <i>la sombra</i> de Carl Gustav Jung y las <i>figuras de luz</i>. Ninguna fuente pública lo documenta todavía; aquí no se redacta nada en su nombre. Este bloque espera sus propias palabras.</p></div>
<p>Lo documentado, en palabras suyas — monólogo del personaje <i>Eclipse</i>, creado para «Elena y la luz secreta» (Instagram, 9-mar-2020; traducción nuestra del inglés):</p>
<blockquote>«Sé exactamente quién soy. Porque tú me creaste, soy parte de ti… Soy yo, mi querida Elena, lo que creció en la sombra del olvido y la indiferencia… ¡el eclipse solar de tus sueños!»</blockquote>
<p>«Procuro jugar con la luz que las personas normales llevan dentro, porque la luz es movimiento.» <span class="s">— Fernando Pérez Molinari, Deutsche Welle, 2012.</span></p>
<h3 style="margin-top:12mm">Las esculturas de luz</h3>
<p>Figuras huecas de papel y alambre, parte de ellas iluminadas desde dentro, algunas casi a tamaño natural. Frágiles, dan «la sensación de vida y movimiento». Nacen de proyectos con niños y adultos que unen artes plásticas, danza y teatro; <i>noctiluca</i> es el organismo marino que brilla. En sus talleres se trabaja con malla de alambre, papel de arquitecto y engrudo de papel pintado; la luz es una vela de té o un LED.</p>
<p class="s">Fuentes: art-in-berlin.de (Galerie Wedding 2012); Diplomacia Pública Perú (2012); Blog Klausenerplatz-Kiez (2015); Oranienburger Generalanzeiger, 13-09-2021; Deutsche Welle (2012).</p></section>

<section class="pg"><h2>Biografía</h2>
<p>Fernando Pérez Molinari nació en Lima, Perú, en 1972. Es bachiller en Artes Plásticas (pintura) por la Pontificia Universidad Católica del Perú. Entre 1996 y 2002 fue docente de arte en colegios y universidades de Perú, ilustrador en el ámbito periodístico y diseñador de escenografía y vestuario con grupos de teatro; organizó la Bienal de Lima (1996–98).</p>
<p>En 2002, bajo el nombre «Noktiluca», empieza a producir esculturas de luz. Desde 2003 trabaja en Berlín como artista independiente: exposiciones y proyectos de arte y teatro, y desde 2005 dirige proyectos en escuelas primarias y de educación especial. Su primera exposición en Berlín fue «Heiliges Spiel» (Galerie Noir, 2006, con Daniela Duarte). Entre 2012 y 2013 presentó «NOCTILUCA – Geschichten aus Licht» en la Galerie Wedding, con el patrocinio de la Embajada del Perú.</p>
<p>Desde 2015 trabaja como titiritero con niños en la Charité (Campus Virchow), para el servicio de hospicio infantil de Cáritas. En 2023 aparece en la película «» (Ion de Sosa) como «Segundo testigo».</p>
<p class="s">Fuentes: CV del artista (2018); charlottenburger-kiez.de (2011); art-in-berlin.de; Caritas Berlin; IMDb. Faltan por completar con Fernando: premios, colecciones, proyectos 2019–hoy. <span class="dr">por confirmar</span></p></section>
{wp}
<section class="pg auto"><h2>Exposiciones y proyectos</h2><div class="cols">{ex}</div></section>

<section class="pg"><h2>Escena, pantalla y prensa</h2>
<h3>«» (Ion de Sosa, 2023)</h3><p>Mediometraje de ficción (Alemania–España), estreno mundial en el 71.º Festival de San Sebastián (Zabaltegi-Tabakalera) y presentado en Sitges 2023. Fernando Pérez Molinari figura en el reparto como «Segundo testigo». <span class="dr">por confirmar</span></p>
<h3>Teatro de figuras de luz</h3><p>«Elena y la luz secreta» (2013), «Call of the Light» (Teufelsberg, 2013), «The magical garden» (2013), «An/Aus. Geschichten aus Licht» (2018); Horrornächte del Filmpark Babelsberg; FoKo Walking-Act con Luise Grell (2023, 2025).</p>
<h3>Prensa</h3><p class="s">Deutsche Welle «Alemania con acento» (15-02-2012) · Diplomacia Pública Perú, nota 482-12 (20-11-2012) · art-in-berlin.de / Galerie Wedding (2012) · Blog Klausenerplatz-Kiez (2015) · Oranienburger Generalanzeiger (13-09-2021) · Caritas Berlin. Sin verificar (enlaces del CV): Tagesspiegel 18-11-2011, RBB 24-06-2012, Weddingweiser 15-12-2012, Berliner Woche 03-09-2013.</p>
<h3 style="margin-top:12mm">Contacto</h3><p>Instagram <a href="https://www.instagram.com/fernando_perez_molinari/">@fernando_perez_molinari</a> · Berlín, Alemania · Sitio web: <span class="dr">por confirmar</span> · Contacto/precios: <span class="dr">por completar</span></p>
<img src="../site/assets/img/docs/instagram-qr.png" style="width:30mm;background:#fff;padding:2mm"></section>
</html>'''
open('/workspace/fernando/catalogo/catalogo-borrador.html','w',encoding='utf-8').write(doc)
print('ok')
