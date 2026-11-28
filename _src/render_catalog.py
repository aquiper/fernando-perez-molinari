"""Render catalogue HTML to PDF with Playwright (Chromium) and copy the PDFs where they are used."""
import os, shutil, asyncio
from playwright.async_api import async_playwright
CAT='/workspace/fernando/catalogo'
FILES=['catalogo-es','catalogue-en','katalog-de']
DEST=['/workspace/fernando','/workspace/fernando/presentacion/07_Catalogo','/workspace/fernando/site/assets/pdf']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page()
        for f in FILES:
            await pg.goto('file://'+os.path.join(CAT,f+'.html'),wait_until='networkidle')
            await pg.evaluate('document.fonts.ready')
            out=os.path.join(CAT,f+'.pdf')
            await pg.pdf(path=out,format='A4',print_background=True,prefer_css_page_size=True)
            for d in DEST:
                os.makedirs(d,exist_ok=True); shutil.copy(out,os.path.join(d,f+'.pdf'))
            print(f, os.path.getsize(out)//1024,'KB')
        await b.close()
asyncio.run(main())
