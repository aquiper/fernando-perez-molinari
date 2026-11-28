# Sitio web de Fernando Pérez Molinari — BORRADOR (no publicado)

Sitio estático trilingüe (DE · EN · ES) pensado para GitHub Pages. Este repositorio es **privado**. No tiene GitHub Pages activado, lleva `noindex,nofollow` y el formulario de contacto está apagado (`ACTIVE: false`). Nada es público todavía.

Generador: `python3 _src/build.py` (Python 3, sin dependencias). El navegador solo carga HTML, CSS y JS propios, con tipografías locales (sin Google Fonts).

## Estado actual

- Páginas: inicio, biografía, obras, exposiciones, escena y pantalla, prensa y red, contacto, gracias, fuentes, Impressum/privacidad, 404.
- Idioma: botón DE/EN/ES en cada página; se guarda en `localStorage`; si el navegador no es ES/EN/DE, arranca en inglés.
- Contenido: fuentes públicas, biografías 2018 y 2022, archivo Promo e Instagram. Lo inferido (p. ej. años «como muy tarde» a partir de EXIF, o que Lawitz 2012 es probablemente la misma muestra que «Objekte des Lichts» / «La Canción de la Noktiluca») está escrito como probable, con la fuente. No hay precios ni un texto de Jung inventado.
- Fotos de taller con niños, el certificado de trabajo y la foto de contraseñas no están en el sitio. Fernando debe borrar esos dos archivos privados del enlace de WEB.DE.
- `robots.txt` bloquea a los buscadores. `sitemap.xml` apunta a la URL prevista `https://aquiper.github.io/fernando-perez-molinari` y solo debe anunciarse al publicar.

## Publicar (solo cuando Fernando dé su OK por texto)

Hacer estos pasos **en este orden**. No activar Pages ni quitar el `noindex` antes.

### 1. Datos que todavía faltan

- Datos del **Impressum** alemán (nombre, dirección de contacto legal, correo). Completar `_src/pages3.py` (función `impressum`) o el HTML generado.
- Opcional, si ya los tiene: medidas, precios o disponibilidad de cada obra; créditos de las fotos sin autor; fecha de emisión del reportaje de estudio de rbb; confirmación independiente de «Beings» (Houston 2018) y de festivales.
- Fernando debe quitar del enlace Promo de WEB.DE el certificado de trabajo (dirección y sueldo) y la foto de contraseñas.

### 2. Quitar el bloqueo de indexación y fijar la URL

En `_src/lib.py`:

```python
SITE_BASE='https://aquiper.github.io/fernando-perez-molinari'
ROBOTS='index,follow'
```

Si se usa un dominio propio, poner esa URL en `SITE_BASE` y crear un archivo `CNAME` en la raíz con el dominio (una sola línea).

Sustituir `robots.txt` (el generador lo reescribe al construir) por:

```
User-agent: *
Allow: /
Sitemap: https://aquiper.github.io/fernando-perez-molinari/sitemap.xml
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

### 5. Hacer público el repositorio y activar GitHub Pages

El repo nace **privado** y **sin Pages**. Para publicarlo:

```bash
# 1) Hacerlo público
gh repo edit aquiper/fernando-perez-molinari --visibility public --accept-visibility-change-consequences

# 2) Activar GitHub Pages (rama main, carpeta raíz)
gh api -X POST repos/aquiper/fernando-perez-molinari/pages \
  -f "source[branch]=main" -f "source[path]=/"
```

O a mano: GitHub → Settings → Pages → Deploy from a branch → `main` / `/ (root)` → Save.

En unos minutos el sitio queda en:

`https://aquiper.github.io/fernando-perez-molinari/`

Comprobar que ya no hay `noindex`, que el Impressum está completo y que el formulario entrega correo y aviso al teléfono.

## Desarrollo local

```bash
python3 _src/build.py
python3 -m http.server 8765
# abrir http://localhost:8765/
```

El catálogo en PDF (alemán, inglés, español) se genera aparte, desde `python3 _src/catalog.py` (fuera o junto a este árbol, según el flujo de trabajo).

## Regla de contenido

Todo texto procede de una fuente citada. Nada se inventa («nothing created out of nothing»). Lo probable se marca y se indica la fuente (EXIF, Wayback, CV). Precios, disponibilidad y un texto de artista sobre Jung solo los puede dar Fernando.
