# -*- coding: utf-8 -*-
"""Draft catalogue (ES / EN / DE), generated from the same facts as the website
(content.WORKS, content.EX, lib.STMT, pages1 biography). Output: /workspace/fernando/catalogo/*.html;
render to PDF with _src/render_catalog.js (Playwright)."""
import os, sys, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import *
import content, pages1
from content import WORKS, EX, KIND, years
from imgs import variants

OUT_DIR = '/workspace/fernando/catalogo'
FILES = {'es': 'catalogo-es', 'en': 'catalogue-en', 'de': 'katalog-de'}

def src(rel, size='mid'):
    return '../site' + variants(rel)[size]

def wrel(spec):
    return pages1.wimg_rel(spec)

CSS = '''
@font-face{font-family:CG;font-weight:300;src:url(../site/assets/fonts/cormorant-garamond-latin-300-normal.woff2) format("woff2")}
@font-face{font-family:CG;font-weight:400;src:url(../site/assets/fonts/cormorant-garamond-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:CG;font-weight:400;font-style:italic;src:url(../site/assets/fonts/cormorant-garamond-latin-400-italic.woff2) format("woff2")}
@font-face{font-family:IN;font-weight:400;src:url(../site/assets/fonts/inter-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:IN;font-weight:600;src:url(../site/assets/fonts/inter-latin-600-normal.woff2) format("woff2")}
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;background:#07060a;color:#ece4d4;font:10pt/1.55 IN,Helvetica,Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;padding:18mm 17mm 18mm;break-after:page;overflow:hidden;position:relative;background:#07060a}
.pg.auto{height:auto;min-height:297mm;overflow:visible;padding-bottom:22mm}
.foot{position:absolute;bottom:8mm;left:17mm;right:17mm;font-size:7pt;letter-spacing:.18em;color:#b78f45;text-transform:uppercase;display:flex;justify-content:space-between}
h1{font:300 46pt/1 CG,Georgia,serif;margin:0}
h1 i{color:#f2b45a}
h2{font:300 24pt CG,Georgia,serif;color:#f2b45a;margin:0 0 6mm}
h3{font:400 18pt CG,Georgia,serif;margin:3mm 0 1mm}
h3.wt{font:400 18pt CG,Georgia,serif;margin:3mm 0 1mm}
h3.wt .tl{display:block}
h3.wt .to{display:block;font:italic 400 10.5pt/1.3 CG,Georgia,serif;color:#c9c0ae;margin-top:.5mm}
h3.wt .olab{font:600 6pt IN,sans-serif;font-style:normal;letter-spacing:.14em;text-transform:uppercase;margin-right:1.2mm;opacity:.85}
.cover .s .tl{display:inline}
.cover .s .to{display:inline;font-style:italic;margin-left:2mm}
.cover .s .olab{font:600 6pt IN,sans-serif;font-style:normal;letter-spacing:.12em;text-transform:uppercase}
.ims figure{margin:0;display:flex;flex-direction:column;min-width:0;flex:0 1 auto}
.ims figcaption{font-size:7.5pt;color:#c9c0ae;margin-top:1mm}
.cover{padding:0}
.cover img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#07060a}
.cover:before{content:"";position:absolute;inset:0;background:linear-gradient(0deg,#07060a 14%,transparent 55%);z-index:1}
.cover .t{position:absolute;left:17mm;bottom:34mm;z-index:2}
.cover .t p{font:300 15pt/1.35 CG,Georgia,serif;margin:5mm 0 0;max-width:150mm}
.cover .foot{z-index:2}
.k{font:600 7.5pt IN,sans-serif;letter-spacing:.25em;text-transform:uppercase;color:#f2b45a}
blockquote{font:300 16pt/1.3 CG,Georgia,serif;margin:6mm 0 2mm;padding-left:5mm;border-left:2px solid #f2b45a}
.cite{font-size:7.5pt;letter-spacing:.18em;text-transform:uppercase;color:#9a927f;margin-left:5mm}
.w{margin-bottom:7mm;break-inside:avoid}
.ims{display:flex;gap:2mm;align-items:flex-end;justify-content:flex-start}
.ims img{min-width:0;max-height:100mm;max-width:100%;width:auto;height:auto;object-fit:contain;flex:0 1 auto}
.ims.n2 figure{max-width:49%}.ims.n3 figure{max-width:32.5%}
.ims.n2 img,.ims.n3 img{max-height:80mm;max-width:100%}
.w .al{color:#9a927f;font-size:8pt;margin:0 0 1mm}
.w .cr{color:#9a927f;font-size:7.5pt}
.ph{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:5mm 0}
.ph figure{margin:0}
.ph img{width:100%;height:50mm;object-fit:contain;background:#0e0c12}
.ph figcaption{font-size:7pt;color:#c9c0ae;margin-top:1mm}
.lead{font:300 13pt/1.45 CG,Georgia,serif;color:#f1e8d7}
.y{font:300 15pt CG,Georgia,serif;color:#f2b45a;margin:3mm 0 1mm;break-after:avoid}
.e{font-size:8.2pt;margin:0 0 2mm;break-inside:avoid}
.e .kd{font:600 6pt IN,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#f2b45a;margin-right:2mm}
.x{color:#b9b09b;font-size:7.8pt}
.cols{columns:2;column-gap:8mm}
p{margin:0 0 3mm}
.s{font-size:7.5pt;color:#9a927f}
ul.pr{list-style:none;padding:0;margin:0}ul.pr li{padding:2mm 0;border-bottom:1px solid #2a2530;font-size:8.8pt}
a{color:#f2b45a;text-decoration:none}
'''

def foot():
    return (f'<div class="foot"><span>{NAME}</span>'
            f'<span>{T("Borrador","Draft","Entwurf")} {VERSION} · {T("noviembre de 2026","November 2026","November 2026")}</span></div>')

def work_block(w):
    specs = w['imgs'][:3] if len(w['imgs']) > 1 else w['imgs'][:1]
    if len(specs) == 3:
        # keep pages calm: two images unless all three are portrait
        specs = specs[:2]
    def fig(k, s):
        cap = tt(s[2]) if len(s) > 2 and s[2] else ''
        fc = f'<figcaption>{cap}</figcaption>' if cap and len(specs) > 1 else ''
        return f'<figure><img src="{src(wrel(s))}" alt="{esc(pages1.walt(w,k))}">{fc}</figure>'
    ims = ''.join(fig(k, s) for k, s in enumerate(specs))
    alias = f'<p class="al">{T("También titulada","Also titled","Auch betitelt")}: {tt(w["alias"])}</p>' if w.get('alias') else ''
    desc = f'<p>{tt(w["desc"])}</p>' if w.get('desc') else ''
    creds = []
    for s in specs:
        c = pages1.wimg_credit(s) or T(*COURTESY)
        if c not in creds: creds.append(c)
    cr = f'<p class="cr">{T("Fotografía","Photograph","Fotografie")}: {" · ".join(creds)}</p>' if creds != [T(*COURTESY)] else f'<p class="cr">{T(*COURTESY)}</p>'
    return f'<div class="w"><div class="ims n{len(specs)}">{ims}</div><h3 class="wt">{title_html(w)}</h3>{alias}{desc}{cr}</div>'

def build(lang):
    set_lang(lang)
    S = lib.STMT
    # works, featured first, two per page
    order = [w for w in WORKS if w['featured']] + [w for w in WORKS if not w['featured']]
    wp = ''
    for k in range(0, len(order), 2):
        wp += f'<section class="pg"><h2>{T("Obras","Works","Werke")}</h2>'
        wp += ''.join(work_block(w) for w in order[k:k+2])
        wp += foot() + '</section>'
    # chronology
    ex = ''; cur = None
    for e in EX:
        y = years(e)
        if y != cur:
            ex += f'<div class="y">{y}</div>'; cur = y
        start, end, kind, title, place, note = e
        nt = f'<div class="x">{tt(note)}</div>' if note else ''
        pl = f' — {tt(place)}' if place else ''
        ex += f'<div class="e"><span class="kd">{T(*KIND[kind])}</span><b>{tt(title)}</b>{pl}{nt}</div>'
    # biography photos
    ph = ''.join(f'<figure><img src="{src("img/p/"+n+".jpg")}" alt=""><figcaption>{tt(c)}</figcaption></figure>' for n, c in pages1.ATWORK)
    press_keys = ['aib', 'dpp', 'dw', 'bk15', 'bad', 'caritas', 'wgf']
    press = ''.join(f'<li>{tt(SRC[k][0])}<br><span class="s">{SRC[k][1]}</span></li>' for k in press_keys if k in SRC and str(SRC[k][1]).startswith('http'))
    press += '<li>Tagesspiegel (18.11.2011) · Weddingweiser (15.12.2012) · Berliner Woche · BVG Plus</li>'
    hero = 'img/' + content.BYSLUG['horse-of-light']['imgs'][0][0] if False else pages1.wimg_rel(content.BYSLUG['horse-of-light']['imgs'][0])
    return f'''<!doctype html>
<html lang="{lang}">
<meta charset="utf-8">
<title>{T("Catálogo","Catalogue","Katalog")} — {NAME}</title>
<style>{CSS}</style>
<section class="pg cover">
  <img src="{src(hero,'big')}" alt="Horse of light">
  <div class="t">
    <div class="k">{T("Catálogo","Catalogue","Katalog")} · {T("borrador","draft","Entwurf")} {VERSION}</div>
    <h1>Fernando<br><i>Pérez</i> Molinari</h1>
    <p>{tt(pages1.HERO_LEAD)}</p>
    <p class="s">{title_html(content.BYSLUG['horse-of-light'])} · {T("Foto","Photo","Foto")}: Bert Herden (BERTinBERLIN.de)</p>
  </div>
  {foot()}
</section>

<section class="pg">
  <h2>{T("Propuesta artística","Artist statement","Künstlerisches Statement")}</h2>
  <p class="lead">{tt(S["d1"])}</p>
  <p>{tt(S["d2"])}</p>
  <p>{tt(S["d3"])}</p>
  <blockquote>{tt(S["jung"])}</blockquote>
  <div class="cite">{S["jung_attr"]}</div>
  {foot()}
</section>

<section class="pg">
  <h2>{T("Biografía","Biography","Biografie")}</h2>
  <p class="lead">{tt(pages1.BIO_SHORT)}</p>
  <p>{tt(pages1.BIO_2022)}</p>
  <div class="ph">{ph}</div>
  <p class="s">{T("Fotografías: cortesía del artista.","Photographs: courtesy of the artist.","Fotos: mit freundlicher Genehmigung des Künstlers.")}</p>
  {foot()}
</section>

{wp}

<section class="pg auto">
  <h2>{T("Exposiciones, escena y talleres","Exhibitions, stage and workshops","Ausstellungen, Bühne und Workshops")}</h2>
  <div class="cols">{ex}</div>
  {foot()}
</section>

<section class="pg">
  <h2>{T("Prensa","Press","Presse")}</h2>
  <ul class="pr">{press}</ul>
  <h2 style="margin-top:12mm">{T("Contacto","Contact","Kontakt")}</h2>
  <p>Instagram <a href="{INSTAGRAM}">@fernando_perez_molinari</a><br>
  <a href="{SITE_BASE}/{lang}/">fernandoperezmolinari.de</a> · {T("Berlín, Alemania","Berlin, Germany","Berlin, Deutschland")}</p>
  <img src="../site/assets/img/docs/instagram-qr.png" alt="Instagram QR" style="width:30mm;background:#fff;padding:2mm;margin-top:4mm">
  {foot()}
</section>
</html>
'''

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    out = {}
    for l in ('es', 'en', 'de'):
        p = os.path.join(OUT_DIR, FILES[l] + '.html')
        open(p, 'w', encoding='utf-8').write(build(l))
        out[l] = p; print('wrote', p)
    stale = os.path.join(OUT_DIR, 'catalogo-borrador.html')
    if os.path.exists(stale): os.remove(stale)
    return out

if __name__ == '__main__':
    main()
