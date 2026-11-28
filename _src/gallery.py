# -*- coding: utf-8 -*-
import json,re,os
from lib import *
posts={p['shortCode']:p for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data/ig_posts.json')))}
ordered=sorted(posts.values(),key=lambda x:x['timestamp'])
CODES=[p['shortCode'] for p in ordered]
DARK={18,41,48,79,80,83,94,96}      # almost-black previews: kept out of the grid
EXCLUDE={98}                         # post not showing his work (re-shared video screenshot)
# titles exactly as they appear in captions / hashtags (language-neutral proper names)
TITLES={0:'Horse of light',8:'Lamp · #insomnia #sheep',9:'Angel dance',10:'Milagros paralelos',35:'Milagros paralelos',11:'Citizen with migrant past',12:'Citizen with migrant past',14:'The Rape of Europa · The Rapture of Europa',16:'El Uno',95:'El Uno · con «Luna» de Daniela Duarte',19:'Pez de luz',20:'Rana de luz',21:'Drinker',22:'Drinker',25:'Ser de mi bosque',31:'Paiche',33:'«No, mofo, I\'m not Mary Poppins»',34:'The Labyrinth Guardian',49:'Samurai crab costume',51:'Einschulung (school enrollment)',52:'Einschulung (school enrollment)',53:"When the sun doesn't shine",54:"When the sun doesn't shine · the Bismarck spider (small puppet)",86:'Mujeres azules · improvised surreal installation',97:'Diego · El viaje de regreso',93:'«Sí, lo sé, me amo.» · «Yes, I know, I love myself.»'}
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

def capsrc(i):
    ttl=f'<b>{i["title"]}</b>' if i['title'] else ''
    cr=(T('Foto: ','Photo: ','Foto: ')+i['credit']) if i['credit'] else T('Crédito de foto: por confirmar','Photo credit: to be confirmed','Foto-Credit: zu bestätigen')
    kind=T('Video — ver en Instagram','Video — watch on Instagram','Video — auf Instagram ansehen') if i['type']=='Video' else T('Ver publicación en Instagram','View post on Instagram','Beitrag auf Instagram ansehen')
    return f'{ttl}<span>{cr} · {T("publicado en IG el","posted on IG on","auf IG gepostet am")} {i["date"]}</span><br><a href="{i["url"]}" target="_blank" rel="noopener">{kind} ↗</a>'

def tile(i,rel=''):
    import html as H
    ttl=f'<span class="ttl">{i["title"]}</span>' if i['title'] else ''
    vid='<span class="vid">▶ VIDEO</span>' if i['type']=='Video' else ''
    alt=f'{NAME} · {i["title"] or "Instagram"} · {i["date"]}'.replace('"',"'")
    return f'<a class="g" data-lb href="{rel}assets/img/{i["code"]}.jpg" data-tags="{" ".join(i["tags"])}" data-cap="{H.escape(capsrc(i))}"><img loading="lazy" src="{rel}assets/img/t/{i["code"]}.jpg" alt="{alt}">{vid}{ttl}</a>'
