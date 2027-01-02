"""Tanetto site: "Which Tanetto are you?" (/who, English only) and the 7 light pages /who-sprout ... /who-dragon.

Built by build.py. Texts: who_texts.py (run it to check them and the spread of the results). Look: who.css. Quiz: site/who.js.
Links: /who-cat = "my friend is the Cat" (own link preview; the friend takes the quiz and sees the two of them together);
/who-penguin#cat = the two together, sent back by the Penguin. /who#cat and /who#cat+penguin work too. Only the type travels: no names, no data.
The last result stays in this browser (localStorage "tanetto_who"). The 7 pages are not in the sitemap and ask not to be indexed.
Pictures: site/img/who (<type>-q/r 400 px for the questions, <type>-a/b 760 px for the cards). Link previews: who_images.py.
"""
import json
import os

import who_texts as w

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSS = open(os.path.join(HERE, "who.css"), encoding="utf-8").read().replace("\n", "")
TITLE = "Which Tanetto are you?"
DESC = "7 questions, one minute, mildly insulting. Then send it to your person and see what you two are together."
SKY = '<path d="M21 4L10.500 14.500M21 4l-6.500 17-4-7.500L3 9.500z"/>'


# where the body is in each picture (tails, wings and speed lines left out): centre and width, as parts of the picture's width
BODY = {"sprout-a": (.53, .82), "sprout-b": (.533, .87), "otter-a": (.55, .82), "otter-b": (.47, .58), "firefly-a": (.449, .73), "firefly-b": (.484, .72), "cat-a": (.5, .9), "cat-b": (.465, .93),
        "fox-a": (.44, .74), "fox-b": (.5, .8), "penguin-a": (.628, .61), "penguin-b": (.538, .81), "dragon-a": (.497, .65), "dragon-b": (.484, .49)}


def shape(k):
    from PIL import Image
    with Image.open(os.path.join(ROOT, "site", "img", "who", k + ".webp")) as im:
        return [round(im.width / im.height, 3), *BODY[k]]


def data():
    return {"t": w.T, "n": w.NAME, "two": w.TWO, "q": [[q, h, [[a, w.T.index(x), w.T.index(y), r] for a, x, y, r in an]] for q, h, an in w.Q],
            "r": {k: [v["said"], v["truth"], v["roast"], v["red"], v["green"], v["habit"]] for k, v in w.R.items()},
            "p": {a + "+" + b: v for (a, b), v in w.P.items()}, "x": w.PLUS, "m": {k: shape(k) for k in BODY}}


def write():
    w.check()
    with open(os.path.join(ROOT, "site", "who-data.js"), "w", encoding="utf-8") as f:
        f.write("/* built from _site_src/who_texts.py */\nwindow.TANETTO_WHO=" + json.dumps(data(), ensure_ascii=False, separators=(",", ":")) + ";\n")


def size(name):
    from PIL import Image
    with Image.open(os.path.join(ROOT, "site", "img", "who", name)) as im:
        return f'width="{im.width}" height="{im.height}"'


def page(b, f=None):
    """f = the type of the friend who sent the link (None: the main page)."""
    e, BASE, t = b.e, b.BASE, b.load("en")
    me = "who-" + f if f else "who"
    canon, og = BASE + me, f"{BASE}site/img/who/og{'-' + f if f else ''}.jpg"
    F = f.capitalize() if f else ""
    title = f"I'm the {F}. Which Tanetto are you?" if f else TITLE + " 7 questions, one minute"
    desc = f"{w.R[f]['said']} {w.R[f]['truth']} Take the quiz and see what that makes the two of us." if f else DESC
    alt = f"{w.NAME[f]} behind a card: {w.R[f]['said']} {w.R[f]['truth']}" if f else "Seven little 3D creatures behind a card: Which Tanetto are you?"
    csp = b.head_common(t, "en", "", "", "", "", "")
    csp = next(x for x in csp if "Content-Security-Policy" in x)
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "@id": canon + "#quiz", "url": canon, "name": TITLE, "description": DESC, "inLanguage": "en", "isAccessibleForFree": True,
          "applicationCategory": "EntertainmentApplication", "operatingSystem": "Any", "isPartOf": {"@id": BASE + "#site"}, "datePublished": "2027-01-02", "image": og,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE}}
    o = ['<!doctype html>', f'<html lang="en"{f" data-c={chr(34)}{f}{chr(34)}" if f else ""}>', "<head>", '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width,initial-scale=1">', csp,
         f"<title>{e(title)}</title>", f'<meta name="description" content="{e(desc)}">', f'<link rel="canonical" href="{canon}">']
    if f:
        o.append('<meta name="robots" content="noindex,follow">')
    o += ['<meta name="theme-color" content="#68BFF5">', '<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">', '<link rel="apple-touch-icon" href="apple-touch-icon.png">',
          '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Tanetto">', '<meta property="og:locale" content="en_US">',
          f'<meta property="og:title" content="{e(title)}">', f'<meta property="og:description" content="{e(desc)}">', f'<meta property="og:url" content="{canon}">',
          f'<meta property="og:image" content="{og}">', '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">', f'<meta property="og:image:alt" content="{e(alt)}">',
          '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{e(title)}">', f'<meta name="twitter:description" content="{e(desc)}">',
          f'<meta name="twitter:image" content="{og}">', f'<meta name="twitter:image:alt" content="{e(alt)}">',
          '<link rel="preload" href="site/fonts/who-bricolage.woff2" as="font" type="font/woff2" crossorigin>', '<link rel="preload" href="site/fonts/who-serif.woff2" as="font" type="font/woff2" crossorigin>',
          f"<style>{CSS}</style>"]
    if not f:
        o.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    o += [f'<script src="site/t.js" defer data-p="{me}"></script><script src="site/who-data.js" defer></script><script src="site/who.js" defer></script>', "</head>"]
    flag = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V4M5 4.500c5-3 8 3 14 0v9.500c-6 3-9-3-14 0z"/></svg>'

    def send(k, label):
        return (f'<div class="act" data-k="{k}"><button class="bt" type="button" data-do="send"><svg viewBox="0 0 24 24" aria-hidden="true">{SKY}</svg><span>{label}</span></button></div><p class="ok" role="status"></p>')

    def more(k):
        return (f'<div class="act" data-k="{k}"><button class="bt two" type="button" data-do="pic">Get the picture</button>'
                '<button class="bt two" type="button" data-do="copy">Copy link</button></div><p class="ok" role="status"></p>')
    if f:
        intro = (f'<img class="peek up" src="site/img/who/{f}-a.webp" {size(f + "-a.webp")} style="translate:{-100 * BODY[f + "-a"][0]:.1f}% 0" alt="{w.NAME[f]}" fetchpriority="high"><div class="tk drop"><h1 class="big" id="h1" tabindex="-1">Your friend is <i>the {F}.</i></h1>'
                 f'<p class="lead">{e(w.R[f]["said"])} {e(w.R[f]["truth"])} Now find out what you are, and what that makes the two of you.</p>')
        start = "Your turn"
    else:
        intro = (f'<img class="crowd" src="site/img/who/crowd.webp" {size("crowd.webp")} alt="Germo the sprout, Ondi the otter, Lumi the firefly, Miko the cat, Rufi the fox, Pingo the penguin and Dori the dragon" fetchpriority="high">'
                 '<div class="tk"><h1 class="big" id="h1" tabindex="-1">Which Tanetto <i>are you?</i></h1><p class="lead">Seven little creatures. One of them is you, sorry.</p>')
        start = "Find out"
    o += [f'<body{" data-f=" + chr(34) + f + chr(34) if f else ""} data-b="{BASE}"><a class="skip" href="#main">{e(t["skip"])}</a>', '<header class="top"><a href="./">Tanetto</a></header>', '<main id="main">',
          f'<section id="intro">{intro}<button class="bt" type="button" id="start">{start}</button><button class="lk" type="button" id="known" hidden></button><p class="sm">7 questions, one&nbsp;minute, mildly insulting.</p>'
          "<noscript><p class=\"lead\">The quiz needs JavaScript. Without it, you're a mystery.</p></noscript></div></section>",
          '<section id="quiz" hidden aria-label="Quiz"><div class="bar"><button type="button" id="back" aria-label="Back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><p id="num" aria-hidden="true"></p></div><ol class="dots" id="dots" aria-hidden="true">' + "<li></li>" * 7 + "</ol>"
          '<div class="host"><img id="host" alt="" width="400" height="400"></div><div class="tk" id="card"><h2 id="qt" tabindex="-1"></h2><p class="it" id="say" role="status" hidden></p></div><div id="ans" role="group" aria-labelledby="qt"></div></section>',
          # the two together
          f'<section id="pair" hidden><div class="hero pair" id="ph"></div><div class="tk tilt drop"><p class="who" id="pn"></p><h1 class="big" id="pj" tabindex="-1"></h1>{send("pair", "Send it back")}<button class="bt" type="button" id="mine" hidden>Which one am I?</button><p class="rule"><b>House rule</b><span id="pr"></span></p></div>'
          f'<div class="tk sec"><p id="pw" class="t" style="margin:0"></p>{more("pair")}</div></section>',
          # your own
          f'<section id="own" hidden><div class="hero" id="oh"></div><div class="tk tilt drop"><p class="who" id="on"></p><h1 class="big" id="oj" tabindex="-1"></h1><div id="os">{send("own", "Send it to a friend")}</div></div>'
          f'<div class="tk sec"><div class="roast" id="ro"></div><dl class="fl"><div class="r"><dt><i>{flag}</i>Red flag</dt><dd id="fr"></dd></div><div class="g"><dt><i>{flag}</i>Green flag</dt><dd id="fg"></dd></div></dl></div>'
          f'<div class="tk sec"><h2 class="h" id="sh"></h2><p class="t" id="sp"></p>{send("own", "Send it to them")}{more("own")}</div>'
          '<div class="tk sec hab"><h2 class="h" id="hh"></h2><p id="ha"></p></div>'
          f'<div class="tk sec app"><h2 class="h" id="ah"></h2><p class="t" id="ap"></p>{b.badge("en", t, "who").replace("utm_medium%3Dweb", "utm_medium%3Dwho")}<p class="sm">{e(t["cta_note"])} {e(t["age_note"])}</p>'
          f'<p class="web"><a href="app/?src=who" data-ev="web-who">{e(t["web_link"])}</a></p></div><button class="lk" type="button" id="again">Take it again and lie less</button></section>',
          "</main>",
          '<dialog id="dlg" aria-label="Your picture"><div class="seg"><button type="button" data-s="0" aria-pressed="true">Story</button><button type="button" data-s="1" aria-pressed="false">Square</button></div><img id="pic" alt=""><p class="sm" id="hold">Press and hold the picture to save it. Or just take a screenshot.</p>'
          '<div class="act"><button class="bt" type="button" id="psh">Share the picture</button><a class="bt two" id="psv" download="tanetto.jpg" style="grid-column:1/-1">Save the picture</a></div><button class="lk" type="button" id="pcl">Close</button></dialog>'
          '<dialog id="lnk" aria-labelledby="lt"><h2 class="h" id="lt">Copy it <i>by hand.</i></h2><p class="t">This browser won\'t let us do it for you. Press and hold the text.</p><textarea id="lx" readonly rows="6" aria-labelledby="lt"></textarea><button class="lk" type="button" id="lcl">Close</button></dialog>',
          f'<footer><nav aria-label="{e(t["footer_label"])}"><ul><li><a href="./">What is Tanetto?</a></li><li><a href="where">{e(b.where_link("en")[1])}</a></li><li><a href="privacy.html?lang=en#privacy">{e(t["privacy"])}</a></li><li><a href="terms">{e(t["terms"])}</a></li></ul></nav>'
          f'<p>{e(t["made_by"])} {e(t["play_tm"])}</p></footer></body></html>']
    return "\n".join(o) + "\n"


def build(b):
    write()
    for f in [None] + w.T:
        with open(os.path.join(ROOT, ("who-" + f if f else "who") + ".html"), "w", encoding="utf-8") as h:
            h.write(page(b, f))
