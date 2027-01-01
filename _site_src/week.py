"""Tanetto site: the free page "7 days, 7 small steps" (/7-small-steps in English, /7-small-steps-<slug> in the other 13 languages).

Built by build.py with the texts of week_texts.py. Pictures to save and share: site/img/week/<code>.jpg (portrait, tools in
_site_src/week_images.py) and site/img/week/<code>-og.jpg (link preview). The page works without the app and without scripts.
"""
import json

from week_texts import T

CSS = (".week h1{font-size:clamp(2.3rem,8vw,3.8rem)}"
       ".week:lang(ja),.week:lang(ko){--fd:var(--fb);--fdw:700}"
       ".wk-hero{display:grid;gap:10px;justify-items:start;padding-block:14px 8px}"
       ".wk-pets{display:flex;margin:4px 0 0 -8px}.wk-pets img{width:92px;height:92px}.wk-pets img+img{margin-left:-14px}"
       ".week main{overflow-wrap:anywhere}.wk{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin-top:18px}"
       ".wk label{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 16px;align-items:center;cursor:pointer;padding:18px 20px;border-radius:24px}"
       ".wk .d{grid-column:1;font-weight:700;font-size:.95rem;color:var(--gi)}.wk .s{grid-column:1;font-family:var(--fd);font-weight:var(--fdw);font-size:1.28rem;line-height:1.25}"
       ".wk .x{grid-column:1;text-wrap:pretty;color:var(--muted);line-height:1.5}"
       ".wk input{grid-column:2;grid-row:1/4;appearance:none;-webkit-appearance:none;width:48px;height:48px;margin:0;border:2px solid transparent;border-radius:16px;background:var(--paper2);box-shadow:inset 0 -3px 0 #0000000d,inset 0 0 0 2px var(--muted);cursor:pointer;display:grid;place-items:center}"
       ".wk input:checked{background:var(--btn);box-shadow:0 3px 0 color-mix(in srgb,var(--btn) 60%,#000)}"
       ".wk input::after{content:\"\";width:11px;height:20px;border:solid var(--paper);border-width:0 4px 4px 0;transform:translateY(-3px) rotate(45deg);opacity:0}.wk input:checked::after{opacity:1}"
       ".wk-end{min-height:64px;margin-top:18px;display:flex;flex-wrap:wrap;gap:10px 0;align-items:center}.wk-end p{margin:0;font-weight:700;font-size:1.1rem}.wk-end p:not(:empty){margin-right:18px}.btn2[hidden]{display:none}"
       ".btn2{display:inline-flex;align-items:center;min-height:48px;padding:10px 22px;border:2px solid transparent;border-radius:999px;background:var(--gs);color:var(--gi);font:inherit;font-weight:700;text-decoration:none;cursor:pointer;box-shadow:0 3px 0 var(--edge)}"
       ".week:lang(ko){word-break:keep-all;overflow-wrap:anywhere}.wk-two{display:grid;grid-template-columns:minmax(0,1fr);overflow-wrap:anywhere;gap:22px;margin-top:34px}.wk-two h2{font-size:1.5rem}.wk-share{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;align-items:center}.wk-share img{border-radius:18px;box-shadow:0 4px 0 var(--edge);width:180px}"
       "@media (min-width:700px){.wk-share{grid-template-columns:180px minmax(0,1fr)}}"
       "@media print{.top,.foot,.wk-two,.wk-end,.how,.skip{display:none}body{background:#fff;color:#000;font-size:13px}body::before{display:none}.week h1{font-size:30px;margin-bottom:6px}.week h1 span{display:inline}.wk-hero{padding:0;gap:4px}.wk-pets img{width:58px;height:58px}.wk{gap:6px;margin-top:8px}.wk label{padding:8px 14px;box-shadow:none;border:1px solid #999;border-radius:14px;break-inside:avoid}.wk .s{font-size:17px}.wk input{width:34px;height:34px;background:none!important;box-shadow:inset 0 0 0 2px #555!important}.wk input::after{width:8px;height:15px;border-color:#000!important}.week .center{margin-top:10px}.wk-url{display:block!important}}.wk-url{display:none;font-weight:700;text-align:center;margin:0}")


def slug(code, b):
    return "7-small-steps" if code == "en" else "7-small-steps-" + b.LANGS[code][0]


def alternates(b):
    out = [(b.LANGS[c][1], b.BASE + slug(c, b)) for c in b.LANGS]
    return out + [("x-default", b.BASE + "7-small-steps")]


def page(code, b):
    e, LANGS, BASE = b.e, b.LANGS, b.BASE
    t, x = b.load(code), T[code]
    home, hl, _, pcode = LANGS[code]
    me = slug(code, b)
    canon = BASE + me
    out = b.head_common(t, code, x["title"], x["desc"], canon, "", x["h1a"] + " " + x["h1b"], CSS, alternates=False)
    i = out.index(f'<link rel="canonical" href="{canon}">') + 1
    out[i:i] = [f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alternates(b)]
    out = [s.replace(f'content="{BASE}og.png"', f'content="{BASE}site/img/week/{code}-og.jpg"') for s in out]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": canon + "#page", "url": canon, "name": x["title"],
          "description": x["desc"], "inLanguage": hl, "isAccessibleForFree": True, "isPartOf": {"@id": BASE + "#site"},
          "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE},
          "primaryImageOfPage": f"{BASE}site/img/week/{code}.jpg",
          "mainEntity": {"@type": "ItemList", "numberOfItems": 7, "itemListElement": [
              {"@type": "ListItem", "position": n + 1, "name": s, "description": p} for n, (s, p) in enumerate(x["steps"])]}}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    out.append(f'<script src="site/t.js" defer data-p="{me}"></script><script src="site/week.js" defer></script>')
    out.append("</head>")
    items = "".join(f'<li><a href="{slug(c, b)}" hreflang="{h}" lang="{h}"' + (' aria-current="page"' if c == code else "") +
                    f'>{e(b.load(c)["lang_name"])}</a></li>' for c, (_s, h, _p, _q) in LANGS.items())
    menu = (f'<details class="langs"><summary><span class="sr">{e(t["lang_label"])}: </span>{b.icon("globe")}'
            f'<span>{e(t["lang_name"])}</span>{b.icon("chev", "ic chev")}</summary><ul>{items}</ul></details>')
    o = [f'<body class="week"><a class="skip" href="#main">{e(t["skip"])}</a>',
         f'<header class="top wrap"><a class="brand" href="{home}" aria-label="Tanetto"><img src="site/img/icon-80.webp" width="40" height="40" alt=""><span>Tanetto</span></a>',
         menu, "</header>", '<main id="main" class="wrap narrow">',
         '<div class="wk-hero"><div class="wk-pets" aria-hidden="true">' + "".join(
             f'<img src="site/img/pet-{p}.webp" width="92" height="92" alt="">' for p in ("germo", "ondi", "lumi")) + "</div>",
         f'<h1><span>{e(x["h1a"])}</span> <span class="g">{e(x["h1b"])}</span></h1><p class="lead">{e(x["lead"])}</p><p class="small how">{e(x["how"])}</p></div>',
         '<ol class="wk">']
    for n, (s, p) in enumerate(x["steps"]):
        o.append(f'<li><label class="clay" for="w{n + 1}"><span class="d">{e(x["day"].format(n + 1))}</span><span class="s">{e(s)}</span><span class="x">{e(p)}</span>'
                 f'<input type="checkbox" id="w{n + 1}" autocomplete="off"></label></li>')
    o.append(f'</ol><div class="wk-end"><p id="wk-done" role="status" data-t="{e(x["done"])}"></p><button class="btn2" id="wk-again" type="button" hidden>{e(x["again"])}</button></div>')
    o.append(f'<div class="wk-two"><section class="clay wk-share" aria-labelledby="sh"><img src="site/img/week/{code}.jpg" width="1080" height="1350" loading="lazy" decoding="async" alt="">'
             f'<div><h2 id="sh">{e(x["free_t"])}</h2><p>{e(x["free_p"])}</p><a class="btn2" href="site/img/week/{code}.jpg" download="{me}.jpg" data-ev="week-img">{e(x["img"])}</a></div></section>')
    o.append(f'<section class="clay" aria-labelledby="ap"><h2 id="ap">{e(x["app_t"])}</h2><p>{e(x["app_p"])}</p><div class="cta">{b.badge(code, t, "week")}<p class="note">{e(t["cta_note"])} {e(t["age_note"])}</p></div></section></div>')
    o.append(f'<p class="small center">{e(x["note"])}</p><p class="wk-url" aria-hidden="true">tanetto.app/{me}</p></main>')
    o.append(f'<footer class="foot"><div class="wrap"><nav aria-label="{e(t["footer_label"])}"><ul class="links"><li><a href="{home}">Tanetto</a></li><li><a href="{b.habits_link(code)[0]}">{e(b.habits_link(code)[1])}</a></li>'
             f'<li><a href="{b.newyear_link(code)[0]}">{e(b.newyear_link(code)[1])}</a></li>'
             f'<li><a href="{b.where_link(code)[0]}">{e(b.where_link(code)[1])}</a></li>'
             f'<li><a href="privacy.html?lang={pcode}#privacy">{e(t["privacy"])}</a></li><li><a href="{b.terms_slug(code)}">{e(t["terms"])}</a></li>'
             f'<li><a href="press-kit">{e(t["press"])}</a></li><li><a href="mailto:tanettoapp@gmail.com">{e(t["contact"])}</a></li></ul></nav>'
             f'<p>{e(t["made_by"])}</p><p class="tm">{e(t["play_tm"])}</p></div></footer></body></html>')
    return "\n".join(out + o) + "\n"
