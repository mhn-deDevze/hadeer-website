# مؤسسه العنزي بيوت شعر خيام مظلات — customtentmakers.com

Multi-page Arabic (RTL) website for a tent, awning and bait al-sha'ar workshop in Riyadh.

## Pages
- `index.html` – home
- `about.html` – من نحن
- `services.html` – all services
- `bait-shaar.html`, `royal-tents.html`, `car-shades.html`, `screens.html`, `insulation.html`, `fireplaces.html` – one page per service
- `gallery.html` – filterable photo gallery with lightbox, plus videos
- `contact.html` – quote form (opens WhatsApp with a ready message), hours, contact details
- `404.html`

## Editing
All pages are generated from `tools/build.py` (shared header, footer, content and SEO data).
Edit the content there, then run:

```
python3 tools/build.py
```

Styles: `assets/css/style.css` · Scripts: `assets/js/main.js` · Fonts are self-hosted in `assets/fonts/` (Noto Kufi Arabic + IBM Plex Sans Arabic).

## Hosting
Static site, no build server needed. `CNAME` points GitHub Pages at customtentmakers.com.
