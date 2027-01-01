"""Tanetto site: the free page "Missed a day?" (/missed-a-day in English, /missed-a-day-<slug> in the other 13 languages).

Built by build.py with the texts of missed_texts.py. No script of its own: the answers open with <details>. The look comes from habits.py.
Link previews: site/img/missed/<code>-og.jpg (missed_images.py).
"""
import json

import habits
from missed_texts import DOI, T

CSS = habits.CSS + (".ms-why details{border-top:1px solid var(--line)}.ms-why details:first-of-type{border-top:0}.ms-why{margin-top:10px}"
       ".ms-why summary{min-height:56px;display:grid;grid-template-columns:minmax(0,1fr) 24px;gap:14px;align-items:center;cursor:pointer;font-weight:700;list-style:none;padding:8px 0}"
       ".ms-why summary::-webkit-details-marker{display:none}.ms-why summary svg{width:24px;height:24px;color:var(--gi);transition:transform .2s}.ms-why [open] summary svg{transform:rotate(180deg)}"
       ".ms-why summary:focus-visible{outline:3px solid var(--gi);outline-offset:2px;border-radius:10px}.ms-why p{padding:0 0 16px;margin:0}"
       ".hab p+p{margin-top:12px}.ms-src{display:inline-flex;align-items:center;min-height:48px}"
       "@media (prefers-reduced-motion:reduce){.ms-why summary svg{transition:none}}")


def slug(code, b):
    return "missed-a-day" if code == "en" else "missed-a-day-" + b.LANGS[code][0]


def alternates(b):
    out = [(b.LANGS[c][1], b.BASE + slug(c, b)) for c in b.LANGS]
    return out + [("x-default", b.BASE + "missed-a-day")]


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
    out = [s.replace(f'content="{BASE}og.png"', f'content="{BASE}site/img/missed/{code}-og.jpg"') for s in out]
    ld = {"@context": "https://schema.org", "@type": "Article", "@id": canon + "#article", "url": canon, "headline": x["h1a"] + " " + x["h1b"],
          "description": x["desc"], "inLanguage": hl, "isAccessibleForFree": True, "isPartOf": {"@id": BASE + "#site"}, "datePublished": "2026-12-30",
          "author": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE},
          "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE},
          "image": f"{BASE}site/img/missed/{code}-og.jpg",
          "citation": {"@type": "ScholarlyArticle", "name": "How are habits formed: Modelling habit formation in the real world", "sameAs": DOI}}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    out.append(f'<script src="site/t.js" defer data-p="{me}"></script>')
    out.append("</head>")
    items = "".join(f'<li><a href="{slug(c, b)}" hreflang="{h}" lang="{h}"' + (' aria-current="page"' if c == code else "") +
                    f'>{e(b.load(c)["lang_name"])}</a></li>' for c, (_s, h, _p, _q) in LANGS.items())
    menu = (f'<details class="langs"><summary><span class="sr">{e(t["lang_label"])}: </span>{b.icon("globe")}'
            f'<span>{e(t["lang_name"])}</span>{b.icon("chev", "ic chev")}</summary><ul>{items}</ul></details>')
    o = [f'<body class="hab"><a class="skip" href="#main">{e(t["skip"])}</a>',
         f'<header class="top wrap"><a class="brand" href="{home}" aria-label="Tanetto"><img src="site/img/icon-80.webp" width="40" height="40" alt=""><span>Tanetto</span></a>',
         menu, "</header>", '<main id="main" class="wrap narrow">',
         f'<div class="hb-hero"><img src="site/img/germo-love.webp" width="104" height="104" alt=""><h1><span>{e(x["h1a"])}</span> <span class="g">{e(x["h1b"])}</span></h1><p class="lead">{e(x["lead"])}</p></div>',
         f'<section class="clay" style="margin-top:14px" aria-labelledby="wy"><h2 id="wy">{e(x["why_t"])}</h2><div class="ms-why">']
    for q, a in x["why"]:
        o.append(f'<details name="why"><summary><span>{e(q)}</span>{b.icon("chev", "ic chev")}</summary><p>{e(a)}</p></details>')
    o.append(f'</div></section><section class="sec" aria-labelledby="st"><h2 id="st">{e(x["st_t"])}</h2>' + "".join(f"<p>{e(s)}</p>" for s in x["st"]) +
             f'<p><a class="ms-src" href="{DOI}" rel="noopener">{e(x["src"])}</a></p></section>')
    o.append(f'<section class="sec" aria-labelledby="ck"><div class="clay"><h2 id="ck">{e(x["ck_t"])}</h2><ol class="hb-how">' +
             "".join(f"<li><span>{e(s)}</span></li>" for s in x["ck"]) + "</ol></div></section>")
    o.append(f'<section class="sec hb-app" aria-labelledby="ap"><div class="clay"><h2 id="ap">{e(x["app_t"])}</h2><p>{e(x["app_p"])}</p><div class="cta">{b.badge(code, t, "missed")}<p class="note">{e(t["cta_note"])} {e(t["age_note"])}</p></div></div></section>')
    o.append(f'<p class="small center">{e(week.T[code]["note"])}</p></main>')
    o.append(f'<footer class="foot"><div class="wrap"><nav aria-label="{e(t["footer_label"])}"><ul class="links"><li><a href="{home}">Tanetto</a></li>'
             f'<li><a href="{habits.slug(code, b)}">{e(habits.T[code]["link"])}</a></li>'
             f'<li><a href="{week.slug(code, b)}">{e(week.T[code]["link"])}</a></li>'
             f'<li><a href="{b.newyear_link(code)[0]}">{e(b.newyear_link(code)[1])}</a></li>'
             f'<li><a href="{b.where_link(code)[0]}">{e(b.where_link(code)[1])}</a></li>'
             f'<li><a href="privacy.html?lang={pcode}#privacy">{e(t["privacy"])}</a></li><li><a href="{b.terms_slug(code)}">{e(t["terms"])}</a></li>'
             f'<li><a href="press-kit">{e(t["press"])}</a></li><li><a href="mailto:tanettoapp@gmail.com">{e(t["contact"])}</a></li></ul></nav>'
             f'<p>{e(t["made_by"])}</p><p class="tm">{e(t["play_tm"])}</p></div></footer></body></html>')
    return "\n".join(out + o) + "\n"
