# Tanetto

Site served by GitHub Pages at https://tanetto.app (CNAME).

- `/` home page (English, sends visitors to their language with `site/lang.js`), `/it`, `/de`, ... language pages,
  `press-kit`, `sitemap.xml`, `robots.txt`: built by `python3 _site_src/build.py`.
- `/terms` terms of use in English (the address for Google Play and the app; `?lang=<code>` and other browser languages
  go to their page through `site/terms.js`) and `/terms-it`, `/terms-de`, ...: built by the same script from
  `_site_src/terms_texts.py` (14 languages, keep them in step) with `_site_src/terms.py`.
- `/where`, `/where-it`, ...: Postwhere, the daily geography game (`_site_src/where.py`, its header explains the data; `site/where.js`, `where-sw.js`).
  84 places, one a day from 21/12/2026, 252 days of calendar already built, then it starts again. Never change `SEED`, `FIRST` or the order of
  `where_places.py` after the launch. After adding a place at the bottom, give it its texts in the 14 files of `where_t/`, its postcard, and extend
  the calendar only after the days already built. Previews: `python3 _site_src/where_images.py <local address>`.
- `/who` and `/who-cat`, `/who-fox`, ...: the quiz "Which Tanetto are you?", English only (`_site_src/who.py`, its header explains the links; texts and checks in
  `_site_src/who_texts.py`; `site/who.js`). Previews: `python3 _site_src/who_images.py <local address>`.
- `/app/` the web app: built in the app repository with `python3 tools/build.py --out <dir>` and copied here
  (without privacy.html, elimina-account.html, licenses.html, which stay at the root). Never edit `app/index.html`
  by hand: its inline script has a CSP hash.
- `privacy.html`, `elimina-account.html`, `licenses.html`, `fb.js`: from the same app build, at the root.
  The copies here were corrected by hand in 11/2026 (privacy facts of 1.0.11, link to `/terms`, CSP and referrer metas
  with the hash of the inline script): the app build must produce the same before it replaces them.
  Only the site has (never lose them in a sync from the app; the app's own copies should take them too): in `privacy.html` the paragraph on the website
  statistics (GoatCounter, Postwhere, the quiz `/who`; the quiz part comes back with `python3 _site_src/privacy_quiz.py`, which also renews the CSP hash);
  in `licenses.html` Bricolage Grotesque and DM Serif Display, used by `/who`.
- `sw.js` at the root only removes the old service worker of the app that used to live at `/`.
- `get/` sends Android to Google Play (utm/src passed to the referrer) and iPhone to `/app/`; `play/*`, `m/` short links.
- `app-ads.txt` must stay at the root, unchanged.
