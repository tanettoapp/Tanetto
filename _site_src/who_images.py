"""Draws the link previews of /who and of the 7 pages /who-<type> (1200x630). Run after build.py: python3 _site_src/who_images.py <local address>"""
import os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import who
w = who.w
CSS = who.CSS.replace("url(site/", "url(/site/") + ("html,body{width:1200px;height:630px;min-height:0;overflow:hidden;display:block}body::before{content:'';position:absolute;z-index:-2;width:760px;height:760px;border-radius:50%;background:var(--ci);left:var(--l);top:var(--t)}"
      "svg.g{position:absolute;left:0;bottom:0;z-index:-1}.c{position:absolute;background:#FFFEFA;border-radius:38px;box-shadow:0 30px 60px -16px rgba(34,19,79,.42),0 6px 14px rgba(34,19,79,.14);rotate:-1.2deg}.b{font-weight:800;letter-spacing:-.045em;line-height:.98;white-space:nowrap}.s{font:italic 400 1em/1.06 Ds;letter-spacing:-.015em;color:var(--ac);white-space:nowrap}"
      ".p{display:inline-block;background:var(--ink);color:#FFF7E3;border-radius:99px;padding:8px 26px 11px;font-weight:700;font-size:34px;line-height:1.2;margin-bottom:22px}.f{font-weight:700;font-size:31px;color:#5A4E79;margin-top:26px;white-space:nowrap}")
HILL = '<svg class="g" width="1200" height="130" viewBox="0 0 1200 130" aria-hidden="true"><path d="M0 60C340 0 800 110 1200 30V130H0z" fill="var(--hi)"/></svg>'


def doc(f):
    if not f:
        body = ('<body style="--l:220px;--t:-70px">' + HILL + '<img src="/site/img/who/crowd.webp" style="position:absolute;left:230px;top:22px;width:740px"><div class="c" style="left:130px;top:360px;width:940px;padding:34px 20px 40px;text-align:center">'
                '<div class="b" style="font-size:92px">Which Tanetto <span class="s" style="font-size:96px">are you?</span></div><div class="f" style="margin-top:16px">7 questions, 45 seconds, mildly insulting</div></div>')
    else:
        r, (c, b) = w.R[f], who.BODY[f + "-a"]
        from PIL import Image
        im = Image.open(os.path.join(ROOT, "site", "img", "who", f + "-a.webp"))
        W = min(440 / b, 560 * im.width / im.height)
        body = (f'<body style="--l:560px;--t:-60px">{HILL}<img src="/site/img/who/{f}-a.webp" style="position:absolute;max-width:none;width:{W:.0f}px;left:{940 - c * W:.0f}px;bottom:30px"><div class="c" style="left:52px;top:118px;width:654px;padding:44px 46px 40px">'
                f'<span class="p">I\'m the {f.capitalize()}</span><div id="z" style="font-size:88px"><div class="b"><span>{r["said"]}</span></div><div class="s"><span>{r["truth"]}</span></div></div><div class="f">And you? What does that make us?</div></div>')
    return f'<!doctype html><html lang="en" data-c="{f or ""}"><meta charset="utf-8"><style>{CSS}</style>{body}</body></html>'


with sync_playwright() as p:
    br = p.chromium.launch()
    for f in [None] + w.T:
        pg = br.new_page(viewport={"width": 1200, "height": 630}); body = doc(f)
        pg.route("**/__h", lambda r, _q, d=body: r.fulfill(body=d, content_type="text/html")); pg.goto(sys.argv[1] + "/__h"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        pg.evaluate("()=>{const z=document.getElementById('z');if(!z)return;let f=88;while(Math.max(...[...z.querySelectorAll('span')].map(s=>s.offsetWidth))>562)z.style.fontSize=(f-=1)+'px'}")
        pg.screenshot(path=os.path.join(ROOT, "site", "img", "who", "og" + ("-" + f if f else "") + ".jpg"), type="jpeg", quality=86); pg.close()
    br.close()
