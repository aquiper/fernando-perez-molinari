# Fernando Pérez Molinari — website (v0.6, preview)

Static trilingual site (ES · EN · DE) on GitHub Pages at **https://fernandoperezmolinari.de/** (custom domain, HTTPS on; `CNAME` is written by the build).
The site is still a **preview**: every page carries `noindex,nofollow`, `robots.txt` blocks crawlers and a preview banner is shown. The official launch waits for Fernando's written OK.
The **contact form is on** (`lib.FORM_ACTIVE` and `config.js` `ACTIVE: true`). Messages go by e-mail via FormSubmit to the address in the Impressum. Fernando must click the one-time activation link FormSubmit sends him. Optional generic alerts (ntfy, and CallMeBot WhatsApp once an API key is set) fire only after FormSubmit accepts the message and never include the sender's name, address or text.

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

## Contact form

The form is on. `FORM_ENDPOINT` points at FormSubmit's AJAX URL for the Impressum address.
The first accepted submission makes FormSubmit e-mail Fernando an activation link; until he clicks it, later messages are held.

Optional alerts, only after FormSubmit returns `success:"true"`, with generic text only (no sender data):

1. **ntfy** — `NTFY_URL` in `assets/js/config.js`. Fernando installs the ntfy app and subscribes to that topic.
2. **WhatsApp (CallMeBot)** — `CALLMEBOT_PHONE` and `CALLMEBOT_APIKEY`. Both empty means the alert is skipped.
   This file is public: putting a number or key here exposes them to anyone who reads the repo or `config.js`.
   Activation steps are in the private file `/workspace/fernando/contacto-activacion.md` (not in this repository).

Behaviour: validation, no double submit, 15 s timeout, success only on accepted delivery, the draft is kept after any failure.

## Launch checklist (only after Fernando's written OK)

1. `FPM_MODE=production python3 _src/build.py`, commit, push.
2. Check `robots.txt` (Allow + sitemap), no banner, canonicals on `https://fernandoperezmolinari.de/`.
3. Activate the form as above if wanted.

## Never publish

Phone number, birth date, the work certificate, the passwords photo, private CV contact data, unidentified photos/videos, photos of children.
The Impressum (Knobelsdorffstraße 48, 14059 Berlin) is the only place with legal contact details.
