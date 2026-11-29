# -*- coding: utf-8 -*-
from lib import *
from gallery import *
from content import *
from pages1 import work_tile, wimg_rel, walt, wcap, enlarge_btn, video_block, wimg_credit
import html as H

def pgal(names, title, credit_name, sizes='(max-width:600px) 46vw, 220px', credit=None):
    """small gallery of archive files (assets/img/p) opening in the lightbox"""
    out=''
    cr=credit if credit is not None else photo_credit(credit_name)
    for n in names:
        rel=f'img/p/{n}.jpg'
        c=f'<b>{tt(title)}</b><span>{cr}</span>'
        out+=f'<a data-lb href="{big(rel)}" data-cap="{esc(c)}" aria-label="{esc(T("Ampliar","Enlarge","Vergrößern")+": "+strip_tags(tt(title)))}">{img(rel, strip_tags(tt(title)), sizes)}</a>'
    return f'<div class="pgal" data-lbgroup>{out}</div>'

def work_entry(w):
    lead=w['imgs'][0]
    n=len(w['imgs'])+(1 if w['video'] else 0)
    desc=P(*w['desc']) if w['desc'] else ''
    alias=f'<p class="small mute">{T("También titulada","Also titled","Auch betitelt")}: {H.escape(w["alias"])}</p>' if w['alias'] else ''
    count=''
    if n>1:
        count=T(f'{len(w["imgs"])} fotografías',f'{len(w["imgs"])} photographs',f'{len(w["imgs"])} Fotografien')
        if w['video']: count+=T(' y un vídeo',' and a video',' und ein Video')
        count=f'<span class="small mute">{count}</span>'
    return f'''<article class="work" id="{w['slug']}">
<div class="wi"><a href="{wu(w['slug'])}" tabindex="-1" aria-hidden="true">{img(wimg_rel(lead), walt(w), '(max-width:820px) 92vw, 45vw')}</a></div>
<div class="wtx"><h3 class="wt"><a href="{wu(w['slug'])}">{title_html(w)}</a></h3>{alias}{desc}
<p class="wlinks"><a href="{wu(w['slug'])}">{T("Ver la obra","View the work","Zum Werk")} →</a> {count}</p>
<p class="wlinks">{enlarge_btn(w,0)} <a class="ask" href="{ask('obra', w['title'])}">{T("Consultar por esta obra","Ask about this work","Zu diesem Werk anfragen")}</a></p></div>
</article>'''

def counts():
    nv=sum(1 for i in ALL if i['type']=='Video'); return len(ALL)-nv, nv
def count_txt():
    p,v=counts()
    return (f"{p} fotografías y {v} vídeos", f"{p} photographs and {v} videos", f"{p} Fotografien und {v} Videos")

def obras():
    feat=''.join(work_tile(w) for w in FEATURED)
    index=''.join(f'<li><a href="#{w["slug"]}">{title_html(w)}</a></li>' for w in sorted(WORKS,key=lambda w:w['title'].lstrip('«').lower()))
    entries=''.join(work_entry(w) for w in WORKS)
    sk=dict(src='/assets/video/promo-skulpturen.mp4',poster='img/p/promo-skulpturen-poster.jpg',
            label=('Esculturas de luz','Sculptures of light','Skulpturen aus Licht'),
            desc=('Varias de sus esculturas de luz en movimiento. Vídeo, 2 min, con sonido.','Several of his sculptures of light in motion. Video, 2 min, with sound.','Mehrere seiner Lichtskulpturen in Bewegung. Video, 2 Min., mit Ton.'))
    return head(T("Obras","Works","Werke"),T("Figuras de papel, alambre y luz","Figures of paper, wire and light","Figuren aus Papier, Draht und Licht"),
      T("Una selección de esculturas de luz, instalaciones y obras escénicas.","A selection of light sculptures, installations and stage works.","Eine Auswahl von Lichtskulpturen, Installationen und Bühnenarbeiten."))+f'''
<section class="tight" aria-labelledby="h-sel"><div class="wrap">
 <h2 class="eyebrow" id="h-sel">{T("Obras seleccionadas","Selected works","Ausgewählte Werke")}</h2>
 <div class="wgrid">{feat}</div>
</div></section>
<section class="band tight" aria-labelledby="h-idx"><div class="wrap">
 <h2 class="eyebrow" id="h-idx">{T("Índice de títulos","Index of titles","Titelverzeichnis")} · {len(WORKS)}</h2>
 <ul class="tindex">{index}</ul>
 <p class="small" style="margin-top:22px"><a href="#movimiento">{T("En movimiento (vídeos)","In motion (videos)","In Bewegung (Videos)")}</a> · <a href="{u('archivo')}">{T("Archivo de imágenes","Image archive","Bildarchiv")} ({T(*count_txt())}) →</a></p>
</div></section>
<section><div class="wrap">
 <div class="card tech"><h4>{T("Técnica","Technique","Technik")}</h4>
   {P("Figuras huecas de papel y alambre, parte de ellas iluminadas desde dentro. En sus talleres se trabaja con malla de alambre, papel de arquitecto y engrudo de papel pintado; la luz es una vela de té o un LED. Algunas piezas son «más altas que un hombre», otras pequeñas y frágiles: máscaras, esculturas y títeres que se mueven y actúan en escena.","Hollow figures of paper and wire, partly lit from inside. In his workshops participants work with wire mesh, architect's paper and wallpaper paste; the light is a tealight or an LED. Some pieces are “taller than a man”, others small and fragile: masks, sculptures and puppets that move and perform on stage.","Hohle Figuren aus Papier und Draht, zum Teil von innen beleuchtet. In seinen Workshops wird mit Kaninchendraht, Architektenpapier und Tapetenkleister gearbeitet; das Licht ist ein Teelicht oder eine LED. Manche Stücke sind „übermannshoch“, andere klein und zerbrechlich: Masken, Skulpturen und bewegliche Puppen, die auf der Bühne spielen.")}</div>
 <h2 class="eyebrow" style="margin-top:60px">{T("Todas las obras","All works","Alle Werke")}</h2>
 {entries}
</div></section>
<section id="movimiento" class="band"><div class="wrap">
 <h2 class="eyebrow">{T("En movimiento","In motion","In Bewegung")}</h2>
 <div class="grid g2">
  <div><h3>{T("Esculturas de luz","Sculptures of light","Skulpturen aus Licht")}</h3>{video_block(sk)}</div>
  <div><h3><a href="{wu('el-uno')}">El Uno</a></h3>{video_block(BYSLUG['el-uno']['video'])}</div>
 </div>
</div></section>
<section id="archivo"><div class="wrap archive-cta">
 <h2 class="eyebrow">{T("Archivo de imágenes","Image archive","Bildarchiv")}</h2>
 <p>{T(f"{count_txt()[0]} de su trabajo, con filtros por lugar y tema.",f"{count_txt()[1]} of his work, filterable by place and theme.",f"{count_txt()[2]} seiner Arbeit, filterbar nach Ort und Thema.")}</p>
 <p><a class="btn" href="{u('archivo')}">{T("Abrir el archivo","Open the archive","Archiv öffnen")} →</a></p>
</div></section>'''

def archivo():
    tiles=''.join(tile(i) for i in ALL)
    filt=[('all',T('Todas','All','Alle')),('wedding','Galerie Wedding'),('escena',T('Escena y festivales','Stage and festivals','Bühne und Festivals')),('atwork',T('En el taller','At work','Bei der Arbeit')),('video',T('Vídeos (Instagram)','Videos (Instagram)','Videos (Instagram)'))]
    fb=''.join(f'<button type="button" data-f="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in filt)
    nvid=sum(1 for i in ALL if i['type']=='Video')
    return head(T("Archivo","Archive","Archiv"),T("Archivo de imágenes","Image archive","Bildarchiv"),
      T(f"{count_txt()[0]} de su trabajo. Los vídeos se abren en Instagram.",f"{count_txt()[1]} of his work. The videos open on Instagram.",f"{count_txt()[2]} seiner Arbeit. Die Videos öffnen sich auf Instagram."))+f'''
<section class="tight"><div class="wrap">
 <p class="small"><a href="{u('obras')}">← {T("Obras","Works","Werke")}</a></p>
 <div class="filters" role="group" aria-label="{T('Filtrar','Filter','Filtern')}">{fb}</div>
 <p class="small mute" id="fcount" aria-live="polite"></p>
 <div class="mason" data-lbgroup>{tiles}</div>
</div></section>'''

# ---------------------------------------------------------------- EXHIBITIONS
def exposiciones():
    groups=[]
    for e in EX:
        y=years(e)
        if not groups or groups[-1][0]!=y: groups.append((y,[]))
        groups[-1][1].append(e)
    tl=''
    for y,evs in groups:
        tl+=f'<div class="yr"><h3>{y}</h3>'
        for e in evs:
            s,en,k,title,place,note=e
            ex=f'<div class="m">{tt(note)}</div>' if note else ''
            tl+=f'<div class="ev"><div class="t">{tt(title)}</div><div class="m"><span class="kind">{T(*KIND[k])}</span>{tt(place)}</div>{ex}</div>'
        tl+='</div>'
    def doc(rel, title, cap):
        c=f'<b>{tt(title)}</b>'
        return f'<figure><a data-lb href="{big(rel)}" data-cap="{esc(c)}" aria-label="{esc(T("Ampliar","Enlarge","Vergrößern")+": "+strip_tags(tt(cap)))}">{img(rel, strip_tags(tt(cap)), "(max-width:700px) 92vw, 30vw")}</a><figcaption>{tt(cap)}</figcaption></figure>'
    docs='<div class="docs" data-lbgroup>'+doc('img/docs/inv2012.jpg',('Invitación «Noctiluca — Geschichten aus Licht»','Invitation “Noctiluca — Geschichten aus Licht”','Einladung „Noctiluca — Geschichten aus Licht“'),('Invitación, Galerie Wedding, 2012','Invitation, Galerie Wedding, 2012','Einladung, Galerie Wedding, 2012'))+doc('img/docs/inv2014.jpg',('Lichtskulpturen — Galerie Café Tirree, 2014','Lichtskulpturen — Galerie Café Tirree, 2014','Lichtskulpturen — Galerie Café Tirree, 2014'),('Invitación «Lichtskulpturen», Galerie Café Tirree, 2014','Invitation “Lichtskulpturen”, Galerie Café Tirree, 2014','Einladung „Lichtskulpturen“, Galerie Café Tirree, 2014'))+doc('img/docs/flyer2014-2.jpg',('Erscheinung — WerkStadt, 2014','Erscheinung — WerkStadt, 2014','Erscheinung — WerkStadt, 2014'),('Flyer «Erscheinung», WerkStadt Kulturverein, 2014','Flyer “Erscheinung”, WerkStadt Kulturverein, 2014','Flyer „Erscheinung“, WerkStadt Kulturverein, 2014'))+'</div>'
    sw=('sw-01','sw-02','sw-03','sw-04','sw-05','sw-06','sw-07','sw-08','sw-09','sw-10','sw-11','sw-12','sw-13','sw-14','sw-15','sw-16','sw-47','sw-50')
    return head(T("Exposiciones","Exhibitions","Ausstellungen"),T("Historias de luz, de Lima a Berlín","Stories of light, from Lima to Berlin","Geschichten aus Licht, von Lima nach Berlin"),
      T("Exposiciones, escena y talleres, del más reciente al más antiguo.","Exhibitions, stage work and workshops, newest first.","Ausstellungen, Bühne und Workshops, die neuesten zuerst."))+f'''
<section class="tight"><div class="wrap">
 <div class="tl">{tl}</div>
</div></section>
<section id="docs" class="band"><div class="wrap">
 <h2 class="eyebrow">{T("Invitaciones y flyers","Invitations and flyers","Einladungen und Flyer")}</h2>
 {docs}
 <h2 class="eyebrow" style="margin-top:56px">{T("Galerie Wedding, noviembre de 2012","Galerie Wedding, November 2012","Galerie Wedding, November 2012")}</h2>
 <p class="small mute">{T("«NOCTILUCA – Geschichten aus Licht», vistas de la exposición en la inauguración del 16 de noviembre de 2012. Fotos: Bert Herden.","“NOCTILUCA – Geschichten aus Licht”, exhibition views at the opening on 16 November 2012. Photos: Bert Herden.","„NOCTILUCA – Geschichten aus Licht“, Ausstellungsansichten bei der Vernissage am 16. November 2012. Fotos: Bert Herden.")}</p>
 {pgal(('wedding-1','wedding-3','wedding-4','wedding-5','wedding-6'), 'NOCTILUCA – Geschichten aus Licht, Galerie Wedding, 2012', BH, '(max-width:600px) 46vw, 300px')}
 <h2 class="eyebrow" style="margin-top:56px">{T("«Objekte des Lichts», Galerie Schwarz und Weiss, 2012","“Objekte des Lichts”, Galerie Schwarz und Weiss, 2012","„Objekte des Lichts“, Galerie Schwarz und Weiss, 2012")}</h2>
 <p class="small mute">{T("Selección de objetos de la lista de obras de la exposición.","A selection from the exhibition's list of objects.","Eine Auswahl aus der Objektliste der Ausstellung.")}</p>
 {pgal(sw, ('Objekte des Lichts, Galerie Schwarz und Weiss, 2012','Objekte des Lichts, Galerie Schwarz und Weiss, 2012','Objekte des Lichts, Galerie Schwarz und Weiss, 2012'), None)}
</div></section>'''
