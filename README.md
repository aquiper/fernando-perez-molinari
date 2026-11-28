# Sitio web de Fernando Pérez Molinari — BORRADOR (no publicado)

Sitio estático trilingüe (ES · EN · DE) para GitHub Pages. Sin dependencias en el navegador:
HTML + CSS + JS propios, tipografías alojadas localmente (sin Google Fonts → sin problema de RGPD).

## Estructura
- `*.html` — páginas generadas (inicio, sobre, obras, exposiciones, escena, prensa, contacto, fuentes, impressum, gracias, 404)
- `assets/` — css, js, fuentes, imágenes (fotos de Instagram a baja resolución, invitaciones y flyers del propio artista)
- `_src/` — generador (`python3 _src/build.py`) y datos (`_src/data/ig_posts.json`, CV 2018 en texto). GitHub Pages ignora `_src` (hay `.nojekyll`).
- `catalogo-borrador.pdf` (en la carpeta superior) se genera con `python3 _src/catalog.py` + Chrome headless.

## Regla de contenido
Todo texto procede de fuentes citadas en cada bloque (CV 2018, Instagram, documentos del artista, páginas públicas).
Lo que no tiene fuente va marcado «borrador · por confirmar» (p. ej. texto de artista/Jung, datos de obras, Impressum).
Los `<meta name="robots" content="noindex">` están puestos a propósito: **quitarlos al publicar** (en `_src/lib.py`).

## Cambiar de idioma
Botones DE/EN/ES en cada página; la elección se guarda en `localStorage`; por defecto usa el idioma del navegador (ES/EN/DE; otro → EN).

## Formulario de contacto (APAGADO)
Dos canales, ambos gratis, configurados en `assets/js/config.js` (hoy `ACTIVE:false` → solo muestra aviso de demo):
1. **Correo** — FormSubmit: enviar una vez un mensaje de prueba, Fernando confirma el correo, y FormSubmit entrega un token aleatorio;
   pegar `https://formsubmit.co/ajax/<TOKEN>` en `FORM_ENDPOINT` (así su e-mail no aparece en el HTML).
2. **Aviso al teléfono** — ntfy.sh: Fernando instala la app **ntfy** (iOS/Android), se suscribe a un tema largo y aleatorio
   (p. ej. `fpm-` + 24 caracteres) y se pega `https://ntfy.sh/<TEMA>` en `NTFY_URL`.
   Es una notificación push (no SMS). Limitación: el tema es visible en el JS; si alguien abusa, se cambia el tema.
   Alternativa robusta (también gratis): un Cloudflare Worker que reciba el formulario y envíe el correo + push guardando las claves como secretos.
3. Poner `ACTIVE: true`. Probar con un mensaje. Completar `impressum.html`.

## Publicar (cuando Fernando lo apruebe)
Crear un repositorio (p. ej. `fernando-perez-molinari`), subir esta carpeta, Settings → Pages → rama `main` / raíz.
Dominio propio opcional (ideas: fernandoperezmolinari.art / noktiluca.art) con archivo `CNAME`.
