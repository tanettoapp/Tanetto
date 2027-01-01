"""Draws the link previews of /where (1200x630), 14 languages. Run after build.py: python3 _site_src/where_images.py <local address>"""
import os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
import where
OUT = os.path.join(ROOT, "site", "img", "where")
def doc(c):
    x = where.texts(c)[0]; f, _p, v = b.fonts_css(c, "/"); e = b.e
    if c in ("ja", "ko"): v += ";--fd:var(--fb);--fdw:700"
    hand = "'Caveat',var(--fb)" if c not in ("ja", "ko", "zh", "zht", "ru") else "var(--fb)"
    css = (f"{f}:root{{{v}}}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;padding:46px 54px;font-family:var(--fb);color:#2F2A26;background:linear-gradient(165deg,#F4EFE6,#E1EFD9);position:relative;overflow:hidden}}"
           ".n{font-family:'Fredoka',var(--fd);font-weight:600;color:#2E6A32;display:flex;align-items:center;gap:16px;font-size:46px}.n img{width:60px;border-radius:14px}"
           "h1{font-family:var(--fd);font-weight:var(--fdw);line-height:1.06;font-size:80px;margin-top:56px;width:470px}h1 span{display:block;width:max-content;white-space:nowrap}h1 .g{color:#2E6A32}"
           ".k{margin-top:30px;font-size:29px;font-weight:700;width:400px;line-height:1.3;text-wrap:balance}"
           ".s{position:absolute;right:44px;top:92px;width:640px;height:427px;border:16px solid transparent;border-radius:16px;transform:rotate(2deg);background:linear-gradient(#F6E8CF,#EFDCBB) padding-box,repeating-linear-gradient(-45deg,#C9573F 0 16px,#FBF1DF 16px 32px,#3A7537 32px 48px,#FBF1DF 48px 64px) border-box;box-shadow:0 9px 0 #C4A878,0 34px 44px -20px rgba(80,60,30,.6);color:#4A3B2B}"
           ".s::before{content:'';position:absolute;inset:0;background:linear-gradient(33.69deg,transparent calc(50% - 1px),#CDB48A88 50%,transparent calc(50% + 1px)),linear-gradient(-33.69deg,transparent calc(50% - 1px),#CDB48A88 50%,transparent calc(50% + 1px))}"
           ".h{position:absolute;left:135px;top:88px;width:340px;height:227px;border-radius:120px;overflow:hidden;background:url(/site/img/where/" + where.pic("kapadokya") + ".webp) 4% 14%/850px}.h::after{content:'';position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 8px 14px rgba(50,35,15,.5)}"
           f".f{{position:absolute;left:24px;top:14px;font:700 38px {hand}}}.t{{position:absolute;left:24px;bottom:14px;font:700 38px {hand}}}"
           ".p{position:absolute;right:16px;top:16px;width:108px;height:130px;padding:9px;background:#FFFDF6;transform:rotate(4deg);mask:radial-gradient(circle 4px,#0000 98%,#000) -6px -6px/12px 12px,linear-gradient(#000 0 0) 50%/calc(100% - 13px) calc(100% - 13px) no-repeat}.p i{display:grid;place-items:end center;height:100%;background:linear-gradient(#BFE0EE,#F7DFC9)}.p img{width:86px}"
           ".m{position:absolute;right:100px;top:6px;width:180px;color:#5B4A7A;opacity:.75;transform:rotate(-9deg)}.m text{font:700 44px var(--fb);fill:currentColor;text-anchor:middle}.y{position:absolute;right:36px;bottom:6px;width:236px}")
    wave = "".join(f'<path d="M96 {y}q8 -7 16 0t16 0 16 0 16 0" fill="none" stroke="currentColor" stroke-width="3"/>' for y in (36, 48, 60))
    return (f'<!doctype html><html lang="{b.LANGS[c][1]}"><meta charset="utf-8"><style>{css}</style><body><div class="n"><img src="/site/img/icon-80.webp">{where.NAME}</div><h1><span>{e(x["h1a"])}</span><span class="g">{e(x["h1b"])}</span></h1><p class="k">{e(x["kind"])}</p>'
            f'<div class="s"><div class="f">{e(x["from"])}</div><div class="t">{e(x["to"])}</div><div class="h"></div><div class="p"><i><img src="/site/img/where/stamp.webp"></i></div>'
            f'<svg class="m" viewBox="0 0 164 96"><circle cx="48" cy="48" r="40" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="48" cy="48" r="28" fill="none" stroke="currentColor" stroke-width="2"/><text x="48" y="63">?</text>{wave}</svg></div><img class="y" src="/site/img/where/g-depart.webp"></body></html>')
with sync_playwright() as p:
    br = p.chromium.launch(); bad = []
    for c in b.LANGS:
        pg = br.new_page(viewport={"width": 1200, "height": 630}); body = doc(c)
        pg.route("**/__h", lambda r, _q, d=body: r.fulfill(body=d, content_type="text/html")); pg.goto(sys.argv[1] + "/__h"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        if pg.evaluate("()=>{const h=document.querySelector('h1');let f=80;while(Math.max(...[...h.children].map(s=>s.offsetWidth))>455&&f>30)h.style.fontSize=(f-=1)+'px';return f}") < 48: bad.append(c)
        pg.screenshot(path=os.path.join(OUT, c + "-og.jpg"), type="jpeg", quality=86); pg.close()
    br.close(); print("small title:", bad)
