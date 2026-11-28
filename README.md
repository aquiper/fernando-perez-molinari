# Fernando Pérez Molinari — website (v1.0)

Static trilingual site (ES · EN · DE) on GitHub Pages at **https://fernandoperezmolinari.de/** (custom domain, HTTPS on; `CNAME` is written by the build).
This is the **public** production build: pages are indexable (`index,follow`), `robots.txt` allows crawlers and points to `sitemap.xml`, and there is no preview banner.
The **contact form is on** (`lib.FORM_ACTIVE` and `config.js` `ACTIVE: true`). Messages go by e-mail via FormSubmit to the address in the Impressum. Fernando must click the one-time activation link FormSubmit sends him. Optional generic alerts (ntfy, and a server-side WhatsApp relay once configured) fire only after FormSubmit accepts the message and never include the sender's name, address or text.

## Build

```bash
python3 _src/build.py                      # PREVIEW (default): noindex, robots Disallow, banner
FPM_MODE=production python3 _src/build.py  # PRODUCTION: indexable, no banner, sitemap in robots.txt
```

The published site is built with `FPM_MODE=production`.

Requirements: Python 3 + Pillow (responsive image variants in `assets/img/r/`).

| Setting | Where | Preview | Production |
|---|---|---|---|
| Robots meta, `robots.txt`, banner, footer status | `FPM_MODE` env (lib.MODE) | noindex, Disallow, banner | index, Allow + sitemap, no banner |
| Base URL for canonical / og / sitemap | `FPM_BASE` env (default `https://fernandoperezmolinari.de`) | | |
| Contact form markup | `lib.FORM_ACTIVE` | form hidden | form visible |
| Contact form sending | `assets/js/config.js` `ACTIVE` | `false` | `true` (now on; first delivery needs Fernando's FormSubmit click) |

The form settings are independent of the build mode on purpose.

## Structure

- `/es/`, `/en/`, `/de/` — one static page per language (`<html lang>`, title, description, og tags, hreflang alternates, self-canonical).
  Work pages: `/<lang>/obras/<slug>.html` (25 works). Works list anchors: `/<lang>/obras.html#<slug>`.
- Root `*.html` (old URLs) redirect to the saved/browser language, keeping `?query` and `#anchor`; no-JS fallback is Spanish.
- `404.html` uses absolute links (works at any depth). `gracias.html` is noindex and not in the sitemap.
- Sources: `_src/content.py` (works, exhibitions — single source of facts), `lib.py` (layout, statement, references),
  `pages1.py` (home, work pages, statement, biography), `pages2.py` (works, archive, exhibitions),
  `pages3.py` (stage & workshops, press/downloads, contact, references, Impressum), `gallery.py` (Instagram archive), `imgs.py` (srcset variants).
- Catalogue: `python3 _src/catalog.py && python3 _src/render_catalog.py` → `/workspace/fernando/catalogo/*.pdf`, copied to `assets/pdf/`.
- `_src/` stays in the repository so the site can be rebuilt locally, but it is **not published**. There is no `.nojekyll` file, so GitHub Pages (Jekyll) does not serve underscore-prefixed folders. Do not add `.nojekyll`, or those files would become public again.

## Contact form

The form is on. `FORM_ENDPOINT` points at FormSubmit's AJAX URL for the Impressum address.
The first accepted submission makes FormSubmit e-mail Fernando an activation link; until he clicks it, later messages are held.

Optional alerts, only after FormSubmit returns `success:"true"`, with generic text only (no sender data):

1. **ntfy** — `NTFY_URL` in `assets/js/config.js`. Fernando installs the ntfy app and subscribes to that topic.
2. **WhatsApp** — not in this repository. The browser never holds the number or the key: `ALERT_RELAY_URL` in `config.js` (empty = off) can point at a small server-side relay that keeps them as secrets. The not-yet-deployed Cloudflare Worker and its README are in the private folder `/workspace/fernando/whatsapp-relay/`.

Behaviour: validation, no double submit, 15 s timeout, success only on accepted delivery, the draft is kept after any failure.

## Published build

1. `FPM_MODE=production python3 _src/build.py`, commit, push.
2. Check `robots.txt` (Allow + sitemap), no banner, canonicals on `https://fernandoperezmolinari.de/`, and that `sitemap.xml` is reachable.

## Never publish

Phone number, birth date, the work certificate, the passwords photo, private CV contact data, unidentified photos/videos, photos of children.
The Impressum (Knobelsdorffstraße 48, 14059 Berlin) is the only place with legal contact details.
