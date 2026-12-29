"""Draws the pictures of /7-small-steps: a portrait one to save and share (1080x1350) and the link preview (1200x630), 14 languages.
Run from the repository root, after build.py:  python3 _site_src/week_images.py   (needs playwright + chromium)"""
import os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
from week_texts import T
OUT = os.path.join(ROOT, "site", "img", "week"); os.makedirs(OUT, exist_ok=True)
BASEURL = sys.argv[1]
def doc(c, og):
    x = T[c]; f, _p, v = b.fonts_css(c, "/"); e = b.e
    if c in ("ja", "ko"): v += ";--fd:var(--fb);--fdw:700"
    pets = "".join(f'<img src="/site/img/pet-{p}.webp">' for p in ("germo", "ondi", "lumi"))
    css = (f"{f}:root{{{v}}}*{{box-sizing:border-box;margin:0}}body{{font-family:var(--fb);color:#2F2A26;background:linear-gradient(165deg,#F4EFE6,#E1EFD9)}}"
           "h1{font-family:var(--fd);font-weight:var(--fdw);line-height:1.06}h1 span{display:block}h1 .g{color:#2E6A32}.b{font-family:'Fredoka',var(--fd);font-weight:600;color:#2E6A32;display:flex;align-items:center;gap:14px}.b img{border-radius:12px}"
           ":lang(ja) *{word-break:auto-phrase}:lang(ko) *{word-break:keep-all}h1 span{white-space:nowrap;width:max-content}")
    if og:
        css += "body{width:1200px;height:630px;padding:64px;display:grid;grid-template-columns:minmax(0,1fr) 430px;align-items:center;gap:20px}h1{font-size:104px;margin:26px 0 0}.b{font-size:38px}.b img{width:56px}.p{position:relative;height:430px}.p img{position:absolute;width:250px}.p img:nth-child(1){left:90px;top:0;width:270px}.p img:nth-child(2){left:-10px;top:190px}.p img:nth-child(3){left:200px;top:190px}"
        body = f'<div><div class="b"><img src="/site/img/icon-80.webp">Tanetto</div><h1><span>{e(x["h1a"])}</span><span class="g">{e(x["h1b"])}</span></h1></div><div class="p">{pets}</div>'
    else:
        css += ("body{width:1080px;height:1350px;padding:48px 54px 38px;display:flex;flex-direction:column}.h{display:flex;justify-content:space-between;align-items:center;gap:10px}h1{font-size:88px}.h .p{display:flex;flex:none}.h .p img{width:138px}.h .p img+img{margin-left:-36px}"
                "ol{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:14px;flex:1}li{background:#FFFBF4;border-radius:28px;box-shadow:0 6px 0 #DCCDB6;display:flex;align-items:center;gap:24px;padding:0 26px}li i{flex:none;width:66px;height:66px;border-radius:50%;background:#3A7537;color:#fff;display:grid;place-items:center;font:normal 700 34px var(--fb)}"
                "li b{display:block;font-size:36px;line-height:1.18}li span{display:block;text-wrap:balance;font-size:28px;line-height:1.25;color:#5F564E;margin-top:3px}.f{display:flex;justify-content:space-between;align-items:center;margin-top:24px;font-size:30px;color:#5F564E}.b{font-size:34px}.b img{width:50px}")
        body = (f'<div class="h"><h1><span>{e(x["h1a"])}</span><span class="g">{e(x["h1b"])}</span></h1><div class="p">{pets}</div></div><ol>' +
                "".join(f'<li><i>{n + 1}</i><div><b>{e(s)}</b><span>{e(p)}</span></div></li>' for n, (s, p) in enumerate(x["steps"])) +
                '</ol><div class="f"><div class="b"><img src="/site/img/icon-80.webp">Tanetto</div><div>tanetto.app</div></div>')
    return f'<!doctype html><html lang="{b.LANGS[c][1]}"><meta charset="utf-8"><style>{css}</style><body>{body}</body></html>'
with sync_playwright() as p:
    br = p.chromium.launch(); bad = []
    for c in b.LANGS:
        for og in (False, True):
            pg = br.new_page(viewport={"width": 1200, "height": 630} if og else {"width": 1080, "height": 1350})
            body = doc(c, og); pg.route("**/__week", lambda r, _q, d=body: r.fulfill(body=d, content_type="text/html"))
            pg.goto(BASEURL + "/__week"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
            # the title always stays on two lines: shrink it until both lines fit
            pg.evaluate("(max)=>{const h=document.querySelector('h1');let f=parseFloat(getComputedStyle(h).fontSize);while(Math.max(...[...h.children].map(s=>s.offsetWidth))>max)h.style.fontSize=(f-=1)+'px'}", 620 if og else 640)
            if pg.evaluate("(()=>{const d=document.documentElement;if(d.scrollHeight>innerHeight||d.scrollWidth>innerWidth)return true;return [...document.querySelectorAll('li')].some(l=>l.firstChild.nextSibling.getBoundingClientRect().height>l.getBoundingClientRect().height-14)||[...document.querySelectorAll('h1 span')].some(s=>s.getClientRects().length&&s.scrollWidth>s.clientWidth+1)})()"): bad.append((c, og))
            pg.screenshot(path=os.path.join(OUT, c + ("-og" if og else "") + ".jpg"), type="jpeg", quality=86); pg.close()
    br.close(); print("overflow:", bad)
