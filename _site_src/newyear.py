"""Tanetto site: the free page "A resolution that holds on rough days" (/new-year in English, /new-year-<slug> in the other 13 languages).

Built by build.py with the texts of newyear_texts.py. site/newyear.js turns the list that is already in the page into a small card
to copy, share or print (without scripts the eight resolutions are still there to read). Nothing is stored or sent.
The look comes from habits.py and missed.py. Link previews: site/img/newyear/<code>-og.jpg (newyear_images.py).
"""
import json

import habits
import missed
from newyear_texts import DOI, T

# moments of the day offered for each resolution (same order as "goals" in the texts); the first one is preselected
GOALS = [("lunch", "wake", "dinner"), ("bed", "coffee", "lunch"), ("dinner", "teeth"), ("wake", "lunch", "home"),
         ("home", "dinner", "coffee"), ("dinner", "home", "lunch"), ("coffee", "lunch", "dinner"), ("wake", "lunch", "teeth")]

CSS = missed.CSS + (
    ".hb-pick ul.ny-goals{grid-template-columns:repeat(auto-fill,minmax(min(100%,max(7em,22%)),1fr));gap:10px;margin:14px 0 18px}.ms-why summary span{text-wrap:balance}.hab h1{font-size:clamp(min(2.2rem,12vw),8vw,3.8rem)}"
    ".hb-pick .ny-goals li button{display:block;height:100%;min-height:60px;padding:10px 8px;text-align:center;font-size:1.02rem;line-height:1.3}"
    ".ny-card{border:2px dashed var(--g);border-radius:22px;padding:18px 18px 8px;background:var(--paper)}"
    ".ny-card .ny-k{font-weight:700;color:var(--muted);font-size:.95rem;margin:0}.ny-card h3{font-size:1.6rem;margin:2px 0 14px;color:var(--gi)}"
    ".ny-card dl,.ny-all dl{margin:0}.ny-card dt,.ny-all dt{font-weight:700;color:var(--gi);font-size:.95rem}.ny-card dd,.ny-all dd{margin:0 0 12px}"
    ".ny-card dd{font-size:1.15rem;line-height:1.4}.ny-url{display:none;margin:0 0 8px;font-size:.9rem}"
    ".ny-when{border:0;padding:0;margin:18px 0;min-width:0}.ny-when legend{font-weight:700;padding:0;margin-bottom:8px}.ny-when div{display:flex;flex-wrap:wrap;gap:10px}"
    ".ny-when label{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:8px 16px;border-radius:24px;background:var(--paper2);border:2px solid transparent;cursor:pointer;line-height:1.3;max-width:100%}"
    ".ny-when input{width:20px;height:20px;flex:none;margin:0;accent-color:var(--btn)}.ny-when label.on{background:var(--gs);border-color:var(--g)}"
    ".ny-when label:focus-within{outline:3px solid var(--gi);outline-offset:2px}.ny-private{margin:14px 0 0}"
    ".ny-all dl{padding:0 0 6px}.ny-all{margin-top:14px}.hb-pick[hidden]{display:none}"
    ".ny-more li{padding:8px 0 10px;border-top:1px solid var(--line)}.ny-more li:first-child{border-top:0}.ny-more a{display:inline-flex;align-items:center;min-height:48px;font-weight:700}.ny-more p{margin:0}"
    "@media print{.ny-on .top,.ny-on .foot,.ny-on .skip,.ny-on main>:not(#maker),.ny-on #maker>:not(.ny-card){display:none}"
    "html,body.ny-on{background:#fff;color:#000}.ny-on::before{display:none}.ny-on #maker{display:block;border:0;box-shadow:none;background:none;padding:0;margin:0}"
    ".ny-on .ny-card{border-color:#555;background:none;break-inside:avoid;max-width:34em;margin-inline:auto}.ny-on .ny-card :is(.ny-k,h3,dt,dd,p){color:#000}.ny-on .ny-url{display:block}}")


def slug(code, b):
    return "new-year" if code == "en" else "new-year-" + b.LANGS[code][0]


def alternates(b):
    out = [(b.LANGS[c][1], b.BASE + slug(c, b)) for c in b.LANGS]
    return out + [("x-default", b.BASE + "new-year")]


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
    out = [s.replace(f'content="{BASE}og.png"', f'content="{BASE}site/img/newyear/{code}-og.jpg"') for s in out]
    ld = {"@context": "https://schema.org", "@type": "Article", "@id": canon + "#article", "url": canon, "headline": x["h1a"] + " " + x["h1b"],
          "description": x["desc"], "inLanguage": hl, "isAccessibleForFree": True, "isPartOf": {"@id": BASE + "#site"}, "datePublished": "2026-12-31",
          "author": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE},
          "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE},
          "image": f"{BASE}site/img/newyear/{code}-og.jpg",
          "citation": {"@type": "ScholarlyArticle", "name": "Implementation intentions and goal achievement: a meta-analysis of effects and processes", "sameAs": DOI}}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    out.append(f'<script src="site/t.js" defer data-p="{me}"></script><script src="site/newyear.js" defer></script>')
    out.append("</head>")
    items = "".join(f'<li><a href="{slug(c, b)}" hreflang="{h}" lang="{h}"' + (' aria-current="page"' if c == code else "") +
                    f'>{e(b.load(c)["lang_name"])}</a></li>' for c, (_s, h, _p, _q) in LANGS.items())
    menu = (f'<details class="langs"><summary><span class="sr">{e(t["lang_label"])}: </span>{b.icon("globe")}'
            f'<span>{e(t["lang_name"])}</span>{b.icon("chev", "ic chev")}</summary><ul>{items}</ul></details>')
    o = [f'<body class="hab"><a class="skip" href="#main">{e(t["skip"])}</a>',
         f'<header class="top wrap"><a class="brand" href="{home}" aria-label="Tanetto"><img src="site/img/icon-80.webp" width="40" height="40" alt=""><span>Tanetto</span></a>',
         menu, "</header>", '<main id="main" class="wrap narrow">',
         f'<div class="hb-hero"><img src="site/img/germo-love.webp" width="104" height="104" alt=""><h1><span>{e(x["h1a"])}</span> <span class="g">{e(x["h1b"])}</span></h1><p class="lead">{e(x["lead"])}</p></div>']
    # the card maker (shown by site/newyear.js)
    o.append(f'<section class="clay hb-pick" id="maker" aria-labelledby="pk" hidden><h2 id="pk">{e(x["pick"])}</h2><ul class="ny-goals">' +
             "".join(f'<li><button type="button" aria-pressed="false">{e(g[0])}</button></li>' for g in x["goals"]) + "</ul>"
             f'<div class="ny-card" id="card"><p class="ny-k">{e(x["card_t"])}</p><h3></h3><dl><dt>{e(x["normal"])}</dt><dd></dd><dt>{e(x["tiny"])}</dt><dd></dd>'
             f'<dt>{e(x["when"])}</dt><dd></dd></dl><p class="ny-url">tanetto.app/{me}</p></div>'
             f'<fieldset class="ny-when"><legend>{e(x["when_pick"])}</legend><div></div></fieldset>'
             f'<div class="hb-act"><button class="btn2 main" type="button" id="ny-copy">{e(x["copy"])}</button><button class="btn2" type="button" id="ny-share">{e(x["share"])}</button>'
             f'<button class="btn2" type="button" id="ny-print">{e(x["print"])}</button><p role="status" data-ok="{e(x["copied"])}"></p></div>'
             f'<p class="small ny-private">{e(x["private"])}</p><span class="sr" id="ny-say" aria-live="polite"></span></section>')
    # the eight resolutions, readable without scripts (and read by the script)
    o.append(f'<section class="sec" aria-labelledby="al"><h2 id="al">{e(x["all_t"])}</h2><div class="clay ms-why ny-all" id="all">')
    for (name, normal, tiny), keys in zip(x["goals"], GOALS):
        moments = "".join(f"<li>{e(x['moments'][k])}</li>" for k in keys)
        o.append(f'<details name="goal"><summary><span>{e(name)}</span>{b.icon("chev", "ic chev")}</summary><dl><dt>{e(x["normal"])}</dt><dd>{e(normal)}</dd>'
                 f'<dt>{e(x["tiny"])}</dt><dd>{e(tiny)}</dd><dt>{e(x["when"])}</dt><dd><ul>{moments}</ul></dd></dl></details>')
    o.append(f'</div></section><section class="sec" aria-labelledby="qa"><h2 id="qa">{e(x["faq_t"])}</h2><div class="clay ms-why">')
    for n, (q, a) in enumerate(x["faq"]):
        src = f' <a class="ms-src" href="{DOI}" rel="noopener">{e(x["src"])}</a>' if n == 1 else ""
        o.append(f'<details name="why"><summary><span>{e(q)}</span>{b.icon("chev", "ic chev")}</summary><p>{e(a)}{src}</p></details>')
    links = [b.habits_link(code), b.week_link(code), b.missed_link(code)]
    foot = links + [b.where_link(code)]
    o.append(f'</div></section><section class="sec" aria-labelledby="mo"><div class="clay"><h2 id="mo">{e(x["more_t"])}</h2><ul class="ny-more">' +
             "".join(f'<li><a href="{u}">{e(n)}</a><p>{e(d)}</p></li>' for (u, n), d in zip(links, x["more"])) + "</ul></div></section>")
    o.append(f'<section class="sec hb-app" aria-labelledby="ap"><div class="clay"><h2 id="ap">{e(x["app_t"])}</h2><p>{e(x["app_p"])}</p><div class="cta">{b.badge(code, t, "newyear")}<p class="note">{e(t["cta_note"])} {e(t["age_note"])}</p></div></div></section>')
    o.append(f'<p class="small center">{e(week.T[code]["note"])}</p></main>')
    o.append(f'<footer class="foot"><div class="wrap"><nav aria-label="{e(t["footer_label"])}"><ul class="links"><li><a href="{home}">Tanetto</a></li>'
             + "".join(f'<li><a href="{u}">{e(n)}</a></li>' for u, n in foot) +
             f'<li><a href="privacy.html?lang={pcode}#privacy">{e(t["privacy"])}</a></li><li><a href="{b.terms_slug(code)}">{e(t["terms"])}</a></li>'
             f'<li><a href="press-kit">{e(t["press"])}</a></li><li><a href="mailto:tanettoapp@gmail.com">{e(t["contact"])}</a></li></ul></nav>'
             f'<p>{e(t["made_by"])}</p><p class="tm">{e(t["play_tm"])}</p></div></footer></body></html>')
    return "\n".join(out + o) + "\n"
