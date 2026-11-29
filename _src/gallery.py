# -*- coding: utf-8 -*-
import json,re,os
from lib import *
posts={p['shortCode']:p for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data/ig_posts.json')))}
ordered=sorted(posts.values(),key=lambda x:x['timestamp'])
CODES=[p['shortCode'] for p in ordered]
DARK={18,41,48,79,80,83,94,96}      # almost-black previews: kept out of the grid
EXCLUDE={98}                         # post not showing his work (re-shared video screenshot)
# titles exactly as they appear in captions / hashtags (language-neutral proper names)
TITLES={0:'Horse of light',8:'Lamp · #insomnia #sheep',9:'Angel dance',10:'Milagros paralelos',35:'Milagros paralelos',11:'Citizen with migrant past',12:'Citizen with migrant past',14:'The Rape of Europa · The Rapture of Europa',16:'El Uno',95:('El Uno · con «Luna» de Daniela Duarte','El Uno · with “Luna” by Daniela Duarte','El Uno · mit „Luna“ von Daniela Duarte'),19:'Pez de luz',20:'Rana de luz',21:'El bebedor',22:'El bebedor',25:'Ser de mi bosque',31:'Paiche',33:'«No, mofo, I\'m not Mary Poppins»',34:'The Labyrinth Guardian',49:'Samurai crab costume',51:'Einschulung (school enrollment)',52:'Einschulung (school enrollment)',53:"When the sun doesn't shine",54:"When the sun doesn't shine · the Bismarck spider (small puppet)",86:'Mujeres azules · improvised surreal installation',97:'Diego · El viaje de regreso',93:('«Sí, lo sé, me amo.»',(None,'“Yes, I know, I love myself.”','„Ja, ich weiß, ich liebe mich.“'))}
for i in range(26,31): TITLES[i]='Cloud woman · at work'
for i in (32,44,45,46,47): TITLES[i]='The Labyrinth Guardian'
for i in (78,81,82): TITLES[i]=('Vienna · multidisciplinary pedagogical artistic meeting',('Viena · encuentro pedagógico artístico multidisciplinar',None,'Wien · multidisziplinäre pädagogisch-künstlerische Begegnung'))
# Archive clean-up (v0.6.2): items that could not be tied to a work, event or performance are
# not shown. Review sheet: /workspace/fernando/archivo-sin-identificar.pdf
REMOVED={2,3,4,5,17,37,38,55,56,57,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,77,84,85,87,90,91,92}
_HOR=('Horrornächte, Filmpark Babelsberg','Horrornächte, Filmpark Babelsberg','Horrornächte, Filmpark Babelsberg')
_PFA=('«Preparing for action» · Horrornächte, Filmpark Babelsberg · con Daniela Hurgin-Lungeanu, Amos Singarella y Melanie Tóth','“Preparing for action” · Horrornächte, Filmpark Babelsberg · with Daniela Hurgin-Lungeanu, Amos Singarella and Melanie Tóth','„Preparing for action“ · Horrornächte, Filmpark Babelsberg · mit Daniela Hurgin-Lungeanu, Amos Singarella und Melanie Tóth')
_PFA1=('«Preparing for action» · Horrornächte, Filmpark Babelsberg','“Preparing for action” · Horrornächte, Filmpark Babelsberg','„Preparing for action“ · Horrornächte, Filmpark Babelsberg')
_SUB=('Figuras de luz en el Subardo Festival, Luppa','Light figures at the Subardo Festival, Luppa','Lichtfiguren beim Subardo Festival, Luppa')
_WED=('Galerie Wedding, vista de sala','Galerie Wedding, exhibition view','Galerie Wedding, Ausstellungsansicht')
for _n in (6,7,75,76): TITLES[_n]=_SUB
for _n in (23,24,42,43): TITLES[_n]=_WED
for _n in (36,39,59): TITLES[_n]=_PFA
for _n in (40,58): TITLES[_n]=_PFA1
TITLES[15]=('Preparativos, 2019 · Horrornächte, Filmpark Babelsberg · con Daniela Hurgin-Lungeanu','Preparing for the performance, 2019 · Horrornächte, Filmpark Babelsberg · with Daniela Hurgin-Lungeanu','Vorbereitung, 2019 · Horrornächte, Filmpark Babelsberg · mit Daniela Hurgin-Lungeanu')
TITLES[89]=('Performance en el Theaterhaus Berlin Mitte, con Daniela Hurgin-Lungeanu','Performance at Theaterhaus Berlin Mitte, with Daniela Hurgin-Lungeanu','Performance im Theaterhaus Berlin Mitte, mit Daniela Hurgin-Lungeanu')
TITLES[13]=('En el atelier de Charlottenburg','At the studio in Charlottenburg','Im Atelier in Charlottenburg')
TITLES[99]=('Máscara para el Mime Festival de Chuncheon, Corea del Sur, 2026','Mask for the Chuncheon Mime Festival, South Korea, 2026','Maske für das Mime-Festival Chuncheon, Südkorea, 2026')
CRED_OVERRIDE={99:'Mime Festival Chuncheon (@mimefestival)'}
STAGE={6,7,75,76,15,36,39,40,58,59,89,99}   # filter «Escena»
CREDIT={}
def tags_of(p):
    return [t.lower() for t in re.findall(r'#([^\s#]+)',p['caption'] or '')]
def info(n):
    c=CODES[n];p=posts[c];tg=tags_of(p);cap=(p['caption'] or '')
    filt=[]
    if 'galerie_wedding' in tg or 'bertinberlin.de' in tg or 'fotograf_bert_herden' in cap.lower(): filt.append('wedding')
    if n in STAGE: filt.append('escena')
    if 'cloudwoman' in tg: filt.append('atwork')
    if p['type']=='Video': filt.append('video')
    cred=None
    if 'bertinberlin.de' in tg or 'fotograf_bert_herden' in cap.lower(): cred='Bert Herden (BERTinBERLIN.de)'
    elif 'foto_artur_gerke' in tg: cred='Artur Gerke'
    elif any('melanie_toth' in t for t in tg): cred='Melanie Tóth'
    cred=CRED_OVERRIDE.get(n,cred)
    return dict(n=n,code=c,date=p['timestamp'][:10],type=p['type'],tags=filt,credit=cred,title=TITLES.get(n),url=f'https://www.instagram.com/p/{c}/')
ALL=[info(n) for n in range(len(CODES)) if n not in DARK and n not in EXCLUDE and n not in REMOVED]
BYN={i['n']:i for i in ALL}

def ig_rel(n): return f'img/{BYN[n]["code"]}.jpg' if n in BYN else f'img/{CODES[n]}.jpg'

import content

def archive_title(i, title=None):
    """plain text and HTML (original + translation) for an archive item."""
    if title is not None and not isinstance(title, (tuple, list)):
        return title, esc(title)
    slug=content.IG_TO_SLUG.get(i['n'])
    if slug and slug in content.BYSLUG:
        w=content.BYSLUG[slug]
        return title_plain(w), title_html(w)
    ttl=i.get('title') if title is None else title
    if not ttl:
        return '', ''
    if isinstance(ttl, (tuple, list)) and len(ttl)==2 and isinstance(ttl[1], (tuple, list)):
        w=dict(title=ttl[0], title_tr=ttl[1])
        return title_plain(w), title_html(w)
    t=tt(ttl)
    return t, esc(t)

def capsrc(i, title=None):
    """lightbox caption: title, photo credit, link to the post"""
    plain, html=archive_title(i, title)
    t=f'<b>{html}</b>' if html else ''
    cr=photo_credit(i['credit'])
    return f'{t}<span>{cr}</span> <a href="{i["url"]}" target="_blank" rel="noopener">{T("Ver en Instagram","View on Instagram","Auf Instagram ansehen")} ↗</a>'

def tile(i):
    """archive tile. Instagram videos: we only hold a still, so the tile links
    straight to the post and says so before the click."""
    import html as H
    plain, html=archive_title(i)
    ttl=f'<span class="ttl">{html}</span>' if html else ''
    what=plain or T('Obra de luz','Light work','Lichtarbeit')
    if i['type']=='Video':
        alt=T(f'{what}: fotograma de un vídeo','{what}: video still'.format(what=what),f'{what}: Standbild eines Videos')
        lab=T('Ver vídeo en Instagram','Watch on Instagram','Video auf Instagram')
        sr=T('(se abre en Instagram)','(opens Instagram)','(öffnet Instagram)')
        return f'<a class="g ext" href="{i["url"]}" target="_blank" rel="noopener" data-tags="{" ".join(i["tags"])}">{img(ig_rel(i["n"]), alt+" "+strip_tags(sr), sizes="(max-width:600px) 46vw, (max-width:1100px) 30vw, 280px")}<span class="vid" aria-hidden="true">▶ {lab} ↗</span>{ttl}</a>'
    alt=f'{what} — {NAME}'
    return f'<a class="g" data-lb href="{big(ig_rel(i["n"]))}" data-tags="{" ".join(i["tags"])}" data-cap="{H.escape(capsrc(i))}" aria-label="{H.escape(T("Ampliar","Enlarge","Vergrößern")+": "+strip_tags(what))}">{img(ig_rel(i["n"]), alt, sizes="(max-width:600px) 46vw, (max-width:1100px) 30vw, 280px")}{ttl}</a>'
