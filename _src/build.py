# -*- coding: utf-8 -*-
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import pages1,pages2,pages3
OUT=ROOT
DESC={'es':'Fernando Pérez Molinari — artista visual de Lima en Berlín: esculturas de luz, teatro de figuras y performance.'}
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
    html_=layout(slug,t,fn(),DESC['es'])
    open(os.path.join(OUT,slug+'.html'),'w',encoding='utf-8').write(html_)
    print(slug,len(html_))
