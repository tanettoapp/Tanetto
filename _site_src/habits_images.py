"""Draws the link previews of /tiny-habits (1200x630), 14 languages. Run after build.py: python3 _site_src/habits_images.py <local address>"""
import os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
from habits_texts import T
OUT = os.path.join(ROOT, "site", "img", "habits"); os.makedirs(OUT, exist_ok=True)
PICK = ((1, 0), (2, 3), (3, 0))
def doc(c):
    x = T[c]; f, _p, v = b.fonts_css(c, "/"); e = b.e
    if c in ("ja", "ko"): v += ";--fd:var(--fb);--fdw:700"
    rows = "".join(f'<li><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span>{e(x["ideas"][g][n])}</span></li>' for g, n in PICK)
    css = (f"{f}:root{{{v}}}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;padding:52px 60px;font-family:var(--fb);color:#2F2A26;background:linear-gradient(165deg,#F4EFE6,#E1EFD9);position:relative;overflow:hidden}}"
           "h1{font-family:var(--fd);font-weight:var(--fdw);line-height:1.08;font-size:88px;margin-top:18px}h1 span{display:block;white-space:nowrap;width:max-content}h1 .g{color:#2E6A32}"
           ".b{font-family:'Fredoka',var(--fd);font-weight:600;color:#2E6A32;display:flex;align-items:center;gap:14px;font-size:36px}.b img{width:52px;border-radius:12px}"
           "ul{list-style:none;padding:0;margin-top:28px;display:grid;gap:12px;width:max-content;max-width:760px}li{display:flex;gap:16px;align-items:center;background:#FFFBF4;border-radius:22px;box-shadow:0 5px 0 #DCCDB6;padding:11px 28px 11px 14px;font-size:30px;font-weight:700}"
           "svg{width:42px;height:42px;flex:none;padding:8px;border-radius:50%;background:#3A7537;fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}.p{position:absolute;right:20px;bottom:24px;width:400px}")
    return f'<!doctype html><html lang="{b.LANGS[c][1]}"><meta charset="utf-8"><style>{css}</style><body><div class="b"><img src="/site/img/icon-80.webp">Tanetto</div><h1><span>{e(x["h1a"])}</span><span class="g">{e(x["h1b"])}</span></h1><ul>{rows}</ul><img class="p" src="/site/img/germo-love.webp"></body></html>'
with sync_playwright() as p:
    br = p.chromium.launch(); bad = []
    for c in b.LANGS:
        pg = br.new_page(viewport={"width": 1200, "height": 630}); body = doc(c)
        pg.route("**/__h", lambda r, _q, d=body: r.fulfill(body=d, content_type="text/html")); pg.goto(sys.argv[1] + "/__h"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        pg.evaluate("()=>{const h=document.querySelector('h1');let f=88;while(Math.max(...[...h.children].map(s=>s.offsetWidth))>1060)h.style.fontSize=(f-=1)+'px'}")
        if pg.evaluate("document.querySelector('ul').getBoundingClientRect().bottom>600||document.querySelector('ul').getBoundingClientRect().right>800"): bad.append(c)
        pg.screenshot(path=os.path.join(OUT, c + "-og.jpg"), type="jpeg", quality=86); pg.close()
    br.close(); print("overflow:", bad)
