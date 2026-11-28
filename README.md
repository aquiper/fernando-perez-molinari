# Sitio web de Fernando Pérez Molinari — BORRADOR (vista previa)

Sitio estático trilingüe (DE · EN · ES) en GitHub Pages, con el dominio propio `https://fernandoperezmolinari.de/`. El repositorio es público y Pages está activo, pero el sitio sigue en vista previa: lleva `noindex,nofollow`, `robots.txt` bloquea a los buscadores y el formulario de contacto está apagado (`ACTIVE: false`). La publicación oficial espera el OK de Fernando por texto.

Generador: `python3 _src/build.py` (Python 3, sin dependencias). El navegador solo carga HTML, CSS y JS propios, con tipografías locales (sin Google Fonts).

## Estado actual

- Páginas: inicio, biografía, obras, exposiciones, escena y pantalla, prensa y red, contacto, gracias, fuentes, Impressum/privacidad, 404.
- Idioma: botón DE/EN/ES en cada página; se guarda en `localStorage`; si el navegador no es ES/EN/DE, arranca en inglés.
- Contenido: fuentes públicas, biografías 2018 y 2022, archivo Promo e Instagram. Lo inferido (p. ej. años «como muy tarde» a partir de EXIF, o que Lawitz 2012 es probablemente la misma muestra que «Objekte des Lichts» / «La Canción de la Noktiluca») está escrito como probable, con la fuente. No hay precios ni un texto de Jung inventado.
- Fotos de taller con niños, el certificado de trabajo y la foto de contraseñas no están en el sitio. Fernando debe borrar esos dos archivos privados del enlace de WEB.DE.
- `robots.txt` bloquea a los buscadores. `sitemap.xml` apunta a `https://fernandoperezmolinari.de/` y solo debe anunciarse al publicar.

## Publicar (solo cuando Fernando dé su OK por texto)

Hacer estos pasos **en este orden**. No activar Pages ni quitar el `noindex` antes.

### 1. Datos que todavía faltan

- Datos del **Impressum** alemán (nombre, dirección de contacto legal, correo). Completar `_src/pages3.py` (función `impressum`) o el HTML generado.
- Opcional, si ya los tiene: medidas, precios o disponibilidad de cada obra; créditos de las fotos sin autor; fecha de emisión del reportaje de estudio de rbb; confirmación independiente de «Beings» (Houston 2018) y de festivales.
- Fernando debe quitar del enlace Promo de WEB.DE el certificado de trabajo (dirección y sueldo) y la foto de contraseñas.

### 2. Quitar el bloqueo de indexación y fijar la URL

En `_src/lib.py`:

```python
SITE_BASE='https://fernandoperezmolinari.de'
ROBOTS='index,follow'
```

(`SITE_BASE` y el archivo `CNAME` en la raíz ya apuntan al dominio propio. Solo hay que cambiar `ROBOTS` al publicar.)

Sustituir `robots.txt` (el generador lo reescribe al construir) por:

```
User-agent: *
Allow: /
Sitemap: https://fernandoperezmolinari.de/sitemap.xml
```

Eso ocurre solo: al poner `SITE_BASE` y `ROBOTS='index,follow'`, hay que ajustar también el bloque de `robots.txt` en `_src/build.py` (hoy escribe `Disallow: /` a propósito) y volver a generar.

### 3. Activar el formulario (FormSubmit + ntfy)

En `assets/js/config.js`, hoy está así:

```js
ACTIVE: false
```

Pasos:

1. **Correo (FormSubmit).** Enviar un mensaje de prueba a FormSubmit; Fernando confirma el correo y recibe un token aleatorio. Pegar `https://formsubmit.co/ajax/<TOKEN>` en `FORM_ENDPOINT`. Así su e-mail no aparece en el HTML.
2. **Aviso al teléfono (ntfy).** Fernando instala la app **ntfy** (iOS/Android), se suscribe a un tema largo y aleatorio (por ejemplo `fpm-` + 24 caracteres) y se pega `https://ntfy.sh/<TEMA>` en `NTFY_URL`. Es una notificación push, no un SMS. El tema es visible en el JavaScript; si alguien abusa, se cambia. Una alternativa más robusta (también gratis) es un Cloudflare Worker que envíe el correo y el aviso y guarde las claves como secretos.
3. Poner `ACTIVE: true`.
4. Probar un envío real y revisar correo y teléfono.

### 4. Regenerar y subir

```bash
cd site   # o la raíz de este repositorio
python3 _src/build.py
git add -A
git status
git commit -m "Go live: index, canonical URL, contact form on."
git push origin main
```

### 5. Comprobar la publicación

El repositorio ya es público y GitHub Pages ya sirve la vista previa. El dominio propio es `https://fernandoperezmolinari.de/` (la dirección `https://aquiper.github.io/fernando-perez-molinari/` redirige allí). Al publicar, comprobar que ya no hay `noindex`, que el Impressum está completo y que el formulario entrega correo y aviso al teléfono.

## Dominio propio (`fernandoperezmolinari.de`)

El dominio está registrado en Porkbun y apunta a este sitio. En la raíz hay un archivo `CNAME` con una sola línea, `fernandoperezmolinari.de` (el generador `_src/build.py` lo vuelve a escribir al construir). En `_src/lib.py`, `SITE_BASE = 'https://fernandoperezmolinari.de'`.

DNS en Porkbun:

- Dominio ápex `fernandoperezmolinari.de`: registros A hacia `185.199.108.153`, `185.199.109.153`, `185.199.110.153` y `185.199.111.153` (y, si se quiere IPv6, AAAA `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`).
- `www.fernandoperezmolinari.de`: CNAME hacia `aquiper.github.io`.

En GitHub → Settings → Pages, el dominio personalizado es `fernandoperezmolinari.de`. “Enforce HTTPS” se activa cuando el certificado está listo (puede tardar hasta una hora tras el DNS).

## Desarrollo local


```bash
python3 _src/build.py
python3 -m http.server 8765
# abrir http://localhost:8765/
```

El catálogo en PDF (alemán, inglés, español) se genera aparte, desde `python3 _src/catalog.py` (fuera o junto a este árbol, según el flujo de trabajo).

## Regla de contenido

Todo texto procede de una fuente citada. Nada se inventa («nothing created out of nothing»). Lo probable se marca y se indica la fuente (EXIF, Wayback, CV). Precios, disponibilidad y un texto de artista sobre Jung solo los puede dar Fernando.
