# -*- coding: utf-8 -*-
import json,re,os
from lib import *
posts={p['shortCode']:p for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data/ig_posts.json')))}
ordered=sorted(posts.values(),key=lambda x:x['timestamp'])
CODES=[p['shortCode'] for p in ordered]
DARK={18,41,48,79,80,83,94,96}      # almost-black previews: kept out of the grid
EXCLUDE={98}                         # post not showing his work (re-shared video screenshot)
# titles exactly as they appear in captions / hashtags (language-neutral proper names)
TITLES={0:'Horse of light',8:'Lamp · #insomnia #sheep',9:'Angel dance',10:'Milagros paralelos',35:'Milagros paralelos',11:'Citizen with migrant past',12:'Citizen with migrant past',14:'The Rape of Europa · The Rapture of Europa',16:'El Uno',95:('El Uno · con «Luna» de Daniela Duarte','El Uno · with “Luna” by Daniela Duarte','El Uno · mit „Luna“ von Daniela Duarte'),19:'Pez de luz',20:'Rana de luz',21:'El Vividor',22:'El Vividor',25:'Ser de mi bosque',31:'Paiche',33:'«No, mofo, I\'m not Mary Poppins»',34:'The Labyrinth Guardian',49:'Samurai crab costume',51:'Einschulung (school enrollment)',52:'Einschulung (school enrollment)',53:"When the sun doesn't shine",54:"When the sun doesn't shine · the Bismarck spider (small puppet)",86:'Mujeres azules · improvised surreal installation',97:'Diego · El viaje de regreso',93:'«Sí, lo sé, me amo.» · «Yes, I know, I love myself.»'}
for i in range(26,31): TITLES[i]='Cloud woman · at work'
for i in (32,44,45,46,47): TITLES[i]='The Labyrinth Guardian'
for i in (78,81,82): TITLES[i]='Vienna · multidisciplinary pedagogical artistic meeting'
CREDIT={}
def tags_of(p):
    return [t.lower() for t in re.findall(r'#([^\s#]+)',p['caption'] or '')]
def info(n):
    c=CODES[n];p=posts[c];tg=tags_of(p);cap=(p['caption'] or '')
    filt=[]
    if 'galerie_wedding' in tg or 'bertinberlin.de' in tg or 'fotograf_bert_herden' in cap.lower(): filt.append('wedding')
    if any('babelsberg' in t for t in tg): filt.append('babelsberg')
    if 'teatrodefiguras' in tg or 'figuren_theater' in tg or 'puppet_theater' in tg: filt.append('figuren')
    if 'cloudwoman' in tg: filt.append('atwork')
    if p['type']=='Video': filt.append('video')
    cred=None
    if 'bertinberlin.de' in tg or 'fotograf_bert_herden' in cap.lower(): cred='Bert Herden (BERTinBERLIN.de)'
    elif 'foto_artur_gerke' in tg: cred='Artur Gerke'
    elif any('melanie_toth' in t for t in tg): cred='Melanie Tóth'
    return dict(n=n,code=c,date=p['timestamp'][:10],type=p['type'],tags=filt,credit=cred,title=TITLES.get(n),url=f'https://www.instagram.com/p/{c}/')
ALL=[info(n) for n in range(len(CODES)) if n not in DARK and n not in EXCLUDE]
BYN={i['n']:i for i in ALL}

def ig_rel(n): return f'img/{BYN[n]["code"]}.jpg' if n in BYN else f'img/{CODES[n]}.jpg'

def capsrc(i, title=None):
    """lightbox caption: title, photo credit, link to the post"""
    import html as H
    ttl=title if title is not None else i['title']
    t=f'<b>{H.escape(tt(ttl))}</b>' if ttl else ''
    cr=photo_credit(i['credit'])
    return f'{t}<span>{cr}</span> <a href="{i["url"]}" target="_blank" rel="noopener">{T("Ver en Instagram","View on Instagram","Auf Instagram ansehen")} ↗</a>'

def tile(i):
    """archive tile. Instagram videos: we only hold a still, so the tile links
    straight to the post and says so before the click."""
    import html as H
    ttl=f'<span class="ttl">{H.escape(tt(i["title"]))}</span>' if i['title'] else ''
    what=H.escape(tt(i['title'])) if i['title'] else T('Obra de luz','Light work','Lichtarbeit')
    if i['type']=='Video':
        alt=T(f'{what}: fotograma de un vídeo','{what}: video still'.format(what=what),f'{what}: Standbild eines Videos')
        lab=T('Ver vídeo en Instagram','Watch on Instagram','Video auf Instagram')
        sr=T('(se abre en Instagram)','(opens Instagram)','(öffnet Instagram)')
        return f'<a class="g ext" href="{i["url"]}" target="_blank" rel="noopener" data-tags="{" ".join(i["tags"])}">{img(ig_rel(i["n"]), alt+" "+strip_tags(sr), sizes="(max-width:600px) 46vw, (max-width:1100px) 30vw, 280px")}<span class="vid" aria-hidden="true">▶ {lab} ↗</span>{ttl}</a>'
    alt=f'{what} — {NAME}'
    return f'<a class="g" data-lb href="{big(ig_rel(i["n"]))}" data-tags="{" ".join(i["tags"])}" data-cap="{H.escape(capsrc(i))}" aria-label="{H.escape(T("Ampliar","Enlarge","Vergrößern")+": "+strip_tags(what))}">{img(ig_rel(i["n"]), alt, sizes="(max-width:600px) 46vw, (max-width:1100px) 30vw, 280px")}{ttl}</a>'
