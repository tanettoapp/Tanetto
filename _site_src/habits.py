"""Tanetto site: the free page "tiny habit ideas" (/tiny-habits in English, /tiny-habits-<slug> in the other 13 languages).

Built by build.py with the texts of habits_texts.py. site/habits.js picks three ideas from the list that is already in the page
(so the page is complete without scripts). Link previews: site/img/habits/<code>-og.jpg (habits_images.py).
"""
import json

from habits_texts import T

CSS = (".hab main{overflow-wrap:anywhere}.hab:lang(ja),.hab:lang(ko){--fd:var(--fb);--fdw:700}.hab:lang(ko){word-break:keep-all}"
       ".hab h1{font-size:clamp(2.2rem,8vw,3.8rem)}.hab h2{font-size:clamp(1.5rem,4vw,2rem)}.hb-hero{padding-block:14px 4px}"
       ".hb-hero img{width:104px;height:104px;margin:0 0 4px -8px}"
       ".hb-pick{margin-top:14px}.hb-pick[hidden],.btn2[hidden]{display:none}.hb-pick ul{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;margin:14px 0}"
       ".hb-pick li button{width:100%;min-height:76px;display:grid;grid-template-columns:minmax(0,1fr) 40px;gap:14px;align-items:center;text-align:start;padding:14px 18px;border:2px solid transparent;border-radius:22px;background:var(--paper2);color:var(--ink);font:inherit;font-weight:700;font-size:1.12rem;line-height:1.35;cursor:pointer}"
       ".hb-pick li button[aria-pressed=true]{background:var(--gs);border-color:var(--g)}"
       ".hb-pick svg{width:40px;height:40px;padding:9px;border-radius:50%;background:var(--paper);color:var(--muted);fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}"
       ".hb-pick [aria-pressed=true] svg{background:var(--btn);color:var(--paper)}"
       ".hb-act{display:flex;flex-wrap:wrap;gap:12px;align-items:center}.hb-act [role=status]{margin:0;font-weight:700;color:var(--gi)}"
       ".btn2{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:10px 22px;border:2px solid transparent;border-radius:999px;background:var(--gs);color:var(--gi);font:inherit;font-weight:700;text-decoration:none;cursor:pointer;box-shadow:0 3px 0 var(--edge)}.btn2.main{background:var(--btn);color:var(--paper)}"
       ".hb-all{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;margin-top:16px}.hb-all h3{color:var(--gi);margin-bottom:10px}.hb-all li{padding:7px 0;border-top:1px solid var(--line)}.hb-all li:first-child{border-top:0}"
       ".hb-how{counter-reset:h;display:grid;gap:12px;margin-top:12px}.hb-how li{counter-increment:h;display:grid;grid-template-columns:36px minmax(0,1fr);gap:12px;align-items:start}.hb-how li::before{content:counter(h);width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--gs);color:var(--gi);font-weight:700}.hb-how li span{padding-top:5px}"
       ".hab .sec{padding-top:44px}.btn2:disabled{opacity:.55;cursor:default}"
       "@media (min-width:700px){.hb-all{grid-template-columns:repeat(2,minmax(0,1fr))}}"
       "@media print{.top,.foot,.hb-pick,.hb-app{display:none}body{background:#fff}.hab .clay{box-shadow:none;border:1px solid #999;break-inside:avoid}}")


def slug(code, b):
    return "tiny-habits" if code == "en" else "tiny-habits-" + b.LANGS[code][0]


def alternates(b):
    out = [(b.LANGS[c][1], b.BASE + slug(c, b)) for c in b.LANGS]
    return out + [("x-default", b.BASE + "tiny-habits")]


def page(code, b):
    import week
    e, LANGS, BASE = b.e, b.LANGS, b.BASE
    t, x = b.load(code), T[code]
    home, hl, _, pcode = LANGS[code]
    me = slug(code, b)
    canon = BASE + me
    out = b.head_common(t, code, x["title"], x["desc"], canon, "", x["h1a"] + " " + x["h1b"], CSS, alternates=False)
    i = out.index(f'<link rel="canonical" href="{canon}">') + 1
    out[i:i] = [f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alternates(b)]
    out = [s.replace(f'content="{BASE}og.png"', f'content="{BASE}site/img/habits/{code}-og.jpg"') for s in out]
    flat = [s for g in x["ideas"] for s in g]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": canon + "#page", "url": canon, "name": x["title"],
          "description": x["desc"], "inLanguage": hl, "isAccessibleForFree": True, "isPartOf": {"@id": BASE + "#site"},
          "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE},
          "primaryImageOfPage": f"{BASE}site/img/habits/{code}-og.jpg",
          "mainEntity": {"@type": "ItemList", "name": x["all_t"], "numberOfItems": 28, "itemListElement": [
              {"@type": "ListItem", "position": n + 1, "name": s} for n, s in enumerate(flat)]}}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    out.append(f'<script src="site/t.js" defer data-p="{me}"></script><script src="site/habits.js" defer></script>')
    out.append("</head>")
    items = "".join(f'<li><a href="{slug(c, b)}" hreflang="{h}" lang="{h}"' + (' aria-current="page"' if c == code else "") +
                    f'>{e(b.load(c)["lang_name"])}</a></li>' for c, (_s, h, _p, _q) in LANGS.items())
    menu = (f'<details class="langs"><summary><span class="sr">{e(t["lang_label"])}: </span>{b.icon("globe")}'
            f'<span>{e(t["lang_name"])}</span>{b.icon("chev", "ic chev")}</summary><ul>{items}</ul></details>')
    o = [f'<body class="hab"><a class="skip" href="#main">{e(t["skip"])}</a>',
         f'<header class="top wrap"><a class="brand" href="{home}" aria-label="Tanetto"><img src="site/img/icon-80.webp" width="40" height="40" alt=""><span>Tanetto</span></a>',
         menu, "</header>", '<main id="main" class="wrap narrow">',
         f'<div class="hb-hero"><img src="site/img/germo-love.webp" width="104" height="104" alt=""><h1><span>{e(x["h1a"])}</span> <span class="g">{e(x["h1b"])}</span></h1><p class="lead">{e(x["lead"])}</p></div>',
         f'<section class="clay hb-pick" id="pick" aria-labelledby="pk" hidden><h2 id="pk">{e(x["pick"])}</h2><p class="small" id="pk-h">{e(x["keep_help"])}</p><ul data-keep="{e(x["keep"])}"></ul>'
         f'<div class="hb-act"><button class="btn2 main" type="button" id="hb-more">{e(x["more"])}</button><button class="btn2" type="button" id="hb-share" data-t="{e(x["h1a"] + " " + x["h1b"])}" data-ok="{e(x["copied"])}">{e(x["share"])}</button><p role="status"></p><span class="sr" id="hb-say" aria-live="polite"></span></div></section>',
         f'<section class="sec" aria-labelledby="al"><h2 id="al">{e(x["all_t"])}</h2><div class="hb-all" id="all">']
    for g, ideas in zip(x["groups"], x["ideas"]):
        o.append(f'<div class="clay"><h3>{e(g)}</h3><ul>' + "".join(f"<li>{e(s)}</li>" for s in ideas) + "</ul></div>")
    o.append(f'</div></section><section class="sec" aria-labelledby="hw"><div class="clay"><h2 id="hw">{e(x["how_t"])}</h2><ol class="hb-how">' +
             "".join(f"<li><span>{e(s)}</span></li>" for s in x["how"]) + "</ol></div></section>")
    o.append(f'<section class="sec hb-app" aria-labelledby="ap"><div class="clay"><h2 id="ap">{e(x["app_t"])}</h2><p>{e(x["app_p"])}</p><div class="cta">{b.badge(code, t, "habits")}<p class="note">{e(t["cta_note"])} {e(t["age_note"])}</p></div></div></section>')
    o.append(f'<p class="small center">{e(week.T[code]["note"])}</p></main>')
    o.append(f'<footer class="foot"><div class="wrap"><nav aria-label="{e(t["footer_label"])}"><ul class="links"><li><a href="{home}">Tanetto</a></li>'
             f'<li><a href="{b.missed_link(code)[0]}">{e(b.missed_link(code)[1])}</a></li>'
             f'<li><a href="{week.slug(code, b)}">{e(week.T[code]["link"])}</a></li>'
             f'<li><a href="{b.newyear_link(code)[0]}">{e(b.newyear_link(code)[1])}</a></li>'
             f'<li><a href="{b.where_link(code)[0]}">{e(b.where_link(code)[1])}</a></li>'
             f'<li><a href="privacy.html?lang={pcode}#privacy">{e(t["privacy"])}</a></li><li><a href="{b.terms_slug(code)}">{e(t["terms"])}</a></li>'
             f'<li><a href="press-kit">{e(t["press"])}</a></li><li><a href="mailto:tanettoapp@gmail.com">{e(t["contact"])}</a></li></ul></nav>'
             f'<p>{e(t["made_by"])}</p><p class="tm">{e(t["play_tm"])}</p></div></footer></body></html>')
    return "\n".join(out + o) + "\n"
