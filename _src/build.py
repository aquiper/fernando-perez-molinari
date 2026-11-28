# -*- coding: utf-8 -*-
import os,sys,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import pages1,pages2,pages3
OUT=ROOT
TODAY=datetime.date.today().isoformat()
# Planned public URL used in sitemap only; robots.txt still disallows crawlers
# until go-live (change ROBOTS and SITE_BASE in lib.py, then rebuild).
SITEMAP_BASE=(SITE_BASE or 'https://fernandoperezmolinari.de').rstrip('/')

DESC={
 'index':(
  'Fernando Pérez Molinari — artista visual de Lima en Berlín: esculturas de luz, teatro de figuras y performance. Geschichten aus Licht.',
  'Fernando Pérez Molinari — visual artist from Lima in Berlin: sculptures of light, figure theatre and performance. Geschichten aus Licht.',
  'Fernando Pérez Molinari — bildender Künstler aus Lima in Berlin: Skulpturen aus Licht, Figurentheater und Performance. Geschichten aus Licht.',
 ),
 'sobre':(
  'Biografía de Fernando Pérez Molinari (Noktiluca): de Lima a Berlín, esculturas de papel y luz, teatro de figuras. Texto a partir de su biografía de 2022.',
  'Biography of Fernando Pérez Molinari (Noktiluca): from Lima to Berlin, paper and light sculptures, figure theatre. Text based on his 2022 biography.',
  'Biografie von Fernando Pérez Molinari (Noktiluca): von Lima nach Berlin, Papier- und Lichtskulpturen, Figurentheater. Text nach seiner Biografie 2022.',
 ),
 'obras':(
  'Obras de Fernando Pérez Molinari: Picaflor de los Andes, Fliegende Kuh, Otorongo, Paiche, Mujeres azules, El Uno y otras esculturas de luz.',
  'Works by Fernando Pérez Molinari: Picaflor de los Andes, Fliegende Kuh, Otorongo, Paiche, Mujeres azules, El Uno and other sculptures of light.',
  'Werke von Fernando Pérez Molinari: Picaflor de los Andes, Fliegende Kuh, Otorongo, Paiche, Mujeres azules, El Uno und andere Lichtskulpturen.',
 ),
 'exposiciones':(
  'Exposiciones de Fernando Pérez Molinari: Galerie Wedding 2012, Schwarz und Weiss / Lawitz 2012, WerkStadt, An/Aus y más.',
  'Exhibitions by Fernando Pérez Molinari: Galerie Wedding 2012, Schwarz und Weiss / Lawitz 2012, WerkStadt, An/Aus and more.',
  'Ausstellungen von Fernando Pérez Molinari: Galerie Wedding 2012, Schwarz und Weiss / Lawitz 2012, WerkStadt, An/Aus und mehr.',
 ),
 'escena':(
  'Escena y pantalla: Papo und das Licht, El Eclipse, Theaterhaus Mitte, FoKo, TUKI y la película .',
  'Stage and screen: Papo und das Licht, El Eclipse, Theaterhaus Mitte, FoKo, TUKI and the film .',
  'Bühne und Film: Papo und das Licht, El Eclipse, Theaterhaus Mitte, FoKo, TUKI und der Film .',
 ),
 'prensa':(
  'Prensa y red: Deutsche Welle, art-in-berlin, Theodor-Tipps de rbb (24.06.2012) e Instagram de Fernando Pérez Molinari.',
  'Press and web: Deutsche Welle, art-in-berlin, rbb Theodor-Tipps (24 June 2012) and Fernando Pérez Molinari’s Instagram.',
  'Presse und Web: Deutsche Welle, art-in-berlin, rbb Theodor-Tipps (24.06.2012) und das Instagram von Fernando Pérez Molinari.',
 ),
 'contacto':(
  'Contactar a Fernando Pérez Molinari. El formulario sigue desactivado hasta su autorización.',
  'Contact Fernando Pérez Molinari. The form remains off until he authorises it.',
  'Fernando Pérez Molinari kontaktieren. Das Formular bleibt aus, bis er es freigibt.',
 ),
 'gracias':(
  'Gracias por el mensaje a Fernando Pérez Molinari.',
  'Thank you for your message to Fernando Pérez Molinari.',
  'Danke für die Nachricht an Fernando Pérez Molinari.',
 ),
 'fuentes':(
  'Fuentes y verificación del sitio de Fernando Pérez Molinari: cada dato cita su origen; lo probable está marcado.',
  'Sources and verification for Fernando Pérez Molinari’s site: every fact cites its origin; probable items are labelled.',
  'Quellen und Verifizierung der Website von Fernando Pérez Molinari: jede Angabe nennt ihre Herkunft; Wahrscheinliches ist gekennzeichnet.',
 ),
 'impressum':(
  'Impressum y privacidad (borrador). Los datos legales se completan antes de publicar.',
  'Legal notice and privacy (draft). Legal details will be completed before the site goes live.',
  'Impressum und Datenschutz (Entwurf). Die rechtlichen Angaben werden vor der Veröffentlichung ergänzt.',
 ),
 '404':(
  'Página no encontrada — Fernando Pérez Molinari.',
  'Page not found — Fernando Pérez Molinari.',
  'Seite nicht gefunden — Fernando Pérez Molinari.',
 ),
}
spec=[
 ('index',('Inicio','Home','Start'),pages1.home),
 ('sobre',('Biografía','Biography','Biografie'),pages1.sobre),
 ('obras',('Obras','Works','Werke'),pages2.obras),
 ('exposiciones',('Exposiciones','Exhibitions','Ausstellungen'),pages2.exposiciones),
 ('escena',('Escena y pantalla','Stage and screen','Bühne und Film'),pages3.escena),
 ('prensa',('Prensa y red','Press and web','Presse und Web'),pages3.prensa),
 ('contacto',('Contacto','Contact','Kontakt'),pages3.contacto),
 ('gracias',('Gracias','Thank you','Danke'),pages3.gracias),
 ('fuentes',('Fuentes','Sources','Quellen'),pages3.fuentes),
 ('impressum',('Impressum','Impressum','Impressum'),pages3.impressum),
 ('404',('404','404','404'),pages3.p404),
]
for slug,t,fn in spec:
    html_=layout(slug,t,fn(),DESC[slug])
    open(os.path.join(OUT,slug+'.html'),'w',encoding='utf-8').write(html_)
    print(slug,len(html_))

# robots: keep the draft closed to crawlers until go-live
robots='''# Draft site — do not index. At go-live, replace with:
# User-agent: *
# Allow: /
# Sitemap: %s/sitemap.xml

User-agent: *
Disallow: /
'''%SITEMAP_BASE
open(os.path.join(OUT,'robots.txt'),'w',encoding='utf-8').write(robots)

# sitemap (listed for the planned public URL; robots.txt still disallows)
urls=['index.html']+[s+'.html' for s,_,_ in spec if s not in ('index','404')]
parts=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    loc=SITEMAP_BASE+'/'+ ('' if u=='index.html' else u)
    pri='1.0' if u=='index.html' else '0.8'
    parts.append(f'  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{pri}</priority></url>')
parts.append('</urlset>\n')
open(os.path.join(OUT,'sitemap.xml'),'w',encoding='utf-8').write('\n'.join(parts))
print('robots.txt sitemap.xml written')

# Keep the custom-domain CNAME at the repo root (GitHub Pages reads this file).
# The generator must not leave the root without it.
cname_path = os.path.join(OUT, 'CNAME')
open(cname_path, 'w', encoding='utf-8').write('fernandoperezmolinari.de\n')
print('CNAME written')

