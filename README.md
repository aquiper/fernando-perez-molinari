# Fernando Pérez Molinari — website (v0.6, preview)

Static trilingual site (ES · EN · DE) on GitHub Pages at **https://fernandoperezmolinari.de/** (custom domain, HTTPS on; `CNAME` is written by the build).
The site is still a **preview**: every page carries `noindex,nofollow`, `robots.txt` blocks crawlers, a preview banner is shown and the contact form is off.
The official launch waits for Fernando's written OK.

## Build

```bash
python3 _src/build.py                      # PREVIEW (default)
FPM_MODE=production python3 _src/build.py  # PRODUCTION — only after Fernando's OK
```

Requirements: Python 3 + Pillow (responsive image variants in `assets/img/r/`).

| Setting | Where | Preview | Production |
|---|---|---|---|
| Robots meta, `robots.txt`, banner, footer status | `FPM_MODE` env (lib.MODE) | noindex, Disallow, banner | index, Allow + sitemap, no banner |
| Base URL for canonical / og / sitemap | `FPM_BASE` env (default `https://fernandoperezmolinari.de`) | | |
| Contact form markup | `lib.FORM_ACTIVE` | `False` (form hidden, Instagram first) | set `True` only when delivery is tested |
| Contact form sending | `assets/js/config.js` `ACTIVE` | `false` | `true` |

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

## Contact form (when Fernando approves)

1. FormSubmit: confirm Fernando's address, paste `https://formsubmit.co/ajax/<TOKEN>` into `FORM_ENDPOINT`.
2. Optional phone alert: `NTFY_URL` (ntfy.sh topic). The alert text is generic and is sent only after FormSubmit
   returns `success:"true"`; it never contains the sender's name, address or message.
3. `ACTIVE: true` in `config.js`, `FORM_ACTIVE=True` in `lib.py`, rebuild, run a real test in the launch workflow.

Behaviour (tested with a mocked endpoint): validation, no double submit, 15 s timeout, success only on accepted delivery, the draft is kept after any failure.

## Launch checklist (only after Fernando's written OK)

1. `FPM_MODE=production python3 _src/build.py`, commit, push.
2. Check `robots.txt` (Allow + sitemap), no banner, canonicals on `https://fernandoperezmolinari.de/`.
3. Activate the form as above if wanted.

## Never publish

Phone number, birth date, the work certificate, the passwords photo, private CV contact data, unidentified photos/videos, photos of children.
The Impressum (Knobelsdorffstraße 48, 14059 Berlin) is the only place with legal contact details.
