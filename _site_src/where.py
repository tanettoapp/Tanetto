"""Tanetto site: Postwhere, the daily geography game (/where in English, /where-<slug> in the other 13 languages).

Built by build.py. Places: where_places.py (append only). Texts: where_t/<code>.py (UI + one line per place: id|name|clue|fact).
Country names: where_countries.json (CLDR). World outline: where_land.txt (where_map.py). Look: where.css. Game: site/where.js, offline: where-sw.js.
Data for the browser: site/where/<code>.json = {u: texts, s: calendar (base64, lightly scrambled), p: [name, country, lat, lon, time zone,
detail a, detail b, clue*, fact*, picture*, other names]} (* = scrambled, so that the answer cannot simply be read in the files).
Pictures: site/img/where/<10 hex>.webp, copies of the app's postcards (app/img/pc). Day 1 is 21/12/2026, so that at the launch (day 15 on
04/01/2027) there is already a small pile of past postcards to play. The calendar is LAPS laps of the 84 places, each in a different order:
the second lap shows a different detail of each picture, then the two alternate; after the last lap it starts again.
WARNING: after the launch never change SEED, FIRST or the places already in the list: the calendar would change under the players' feet.
Link previews: site/img/where/<code>-og.jpg (where_images.py).
"""
import base64
import hashlib
import importlib
import json
import os
import random

import missed
from where_places import IDS, PLACES

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NAME = "Postwhere"
CSS = missed.CSS + open(os.path.join(HERE, "where.css"), encoding="utf-8").read().replace("\n", "")
COUNTRIES = json.load(open(os.path.join(HERE, "where_countries.json"), encoding="utf-8"))
COUNTRIES["ko"].update(AU="호주", AQ="남극", KR="한국")
COUNTRIES["tr"]["US"] = "ABD"
ALIAS = {"US": "usa|america", "GB": "uk|england|great britain", "NL": "holland|nederland", "TR": "turkey", "KR": "korea"}
ALIAS.update({c: "africa" for c in ("EG", "MA", "KE", "ZM", "ZW")})
NEAR = {"pyramids": "cairo", "machupicchu": "cusco|cuzco", "moai": "rapa nui", "matterhorn": "zermatt|cervino", "petra": "wadi musa", "greatwall": "beijing|peking",
        "fuji": "fujisan", "angkor": "siem reap", "reef": "cairns|queensland", "patagonia": "torres del paine|fitz roy", "tajmahal": "agra",
        "titicaca": "puno|uros", "chichenitza": "yucatan", "tenerife": "canary islands|teide", "tatry": "zakopane|morskie oko", "bodensee": "lindau", "piter": "petersburg",
        "sahara": "merzouga", "fjords": "norwegian fjords|geiranger", "iceland": "kirkjufell", "safari": "kilimanjaro|savanna", "tokyo": "skytree", "provence": "valensole",
        "newyork": "nyc|central park", "paris": "eiffel|eiffel tower|tour eiffel|torre eiffel", "london": "big ben", "roma": "colosseum|colosseo|coliseum",
        "hawaii": "kilauea|big island", "banff": "moraine lake|alberta", "jeju": "seongsan", "busan": "gamcheon", "grandcanyon": "arizona", "highlands": "scotland"}
LAND = open(os.path.join(HERE, "where_land.txt")).read()
SEED, LAPS = 20270104, 3
# days 1-14: the pile of past postcards at the launch; days 15-28: the first two weeks
FIRST = ["london", "petra", "rio", "fuji", "banff", "pyramids", "angkor", "paris", "sydney", "krakow", "galapagos", "jeju", "granada", "titicaca",
         "venezia", "safari", "kyoto", "moai", "kapadokya", "newyork", "antarctica", "barcelona", "iguacu", "highlands", "maldives", "moskva", "uyuni", "santorini"]
_T = {}
assert set(NEAR) <= set(IDS)


def texts(code):
    if code not in _T:
        m = importlib.import_module("where_t." + code)
        rows = [line.split("|") for line in m.P.strip().splitlines()]
        assert [r[0] for r in rows] == IDS and all(len(r) == 4 and all(r) for r in rows), code
        _T[code] = (m.UI, rows)
    return _T[code]


def calendar():
    """Order of the places: never the same country two days running, never two places under 900 km apart within three days."""
    from math import asin, cos, radians as r, sin, sqrt

    def km(a, b):
        p, q = PLACES[a], PLACES[b]
        return 12742 * asin(sqrt(sin(r(q["lat"] - p["lat"]) / 2) ** 2 + cos(r(p["lat"])) * cos(r(q["lat"])) * sin(r(q["lon"] - p["lon"]) / 2) ** 2))

    def europe(i):
        return PLACES[i]["lat"] > 35 and -25 < PLACES[i]["lon"] < 31

    def fits(i, seq):
        return all(km(i, j) > 900 for j in seq[-3:]) and not (seq and set(PLACES[i]["cc"]) & set(PLACES[seq[-1]]["cc"])) and i not in seq[-40:]

    rnd, out = random.Random(SEED), []
    for n, i in enumerate(FIRST):
        assert fits(IDS.index(i), out), i
        out.append(IDS.index(i))
    for lap in range(LAPS):
        while True:
            seq = list(out)
            left = [i for i in range(len(IDS)) if lap or i not in seq]
            while left:
                ok = [i for i in left if fits(i, seq)]
                if not ok:
                    break
                eu, share = [i for i in ok if europe(i)], sum(map(europe, left)) / len(left)  # Europe is spread evenly over the lap
                seq.append(rnd.choice(eu if eu and rnd.random() < share * 1.15 else ok))
                left.remove(seq[-1])
            if not left:
                out = seq
                break
    return out


def scramble(s):
    return "".join(chr(ord(c) ^ 5) for c in s)


def pic(i):
    return hashlib.sha256(("tanetto where " + i).encode()).hexdigest()[:10]


def country(code, cc):
    return " · ".join(COUNTRIES[code][c] for c in cc)


def data(code):
    ui, rows = texts(code)
    en = texts("en")[1]
    cal = bytes(v ^ (((i * 73 + 41) ^ ((i >> 2) * 29)) & 255) for i, v in enumerate(calendar()))
    ps = []
    for p, r, x in zip(PLACES, rows, en):
        al = [x[1], country("en", p["cc"]), p["id"]] + [ALIAS[c] for c in p["cc"] if c in ALIAS] + ([NEAR[p["id"]]] if p["id"] in NEAR else [])
        ps.append([r[1], country(code, p["cc"]), p["lat"], p["lon"], p["tz"], *p["a"], *p["b"], scramble(r[2]), scramble(r[3]), scramble(pic(p["id"])), "|".join(al)])
    keys = "hi no pic picfull none pick dup left dirs hot note time night day stamp stamp_a stamp_b win bye lose was copied next".split()
    return {"u": {k: ui[k] for k in keys}, "s": base64.b64encode(cal).decode(), "p": ps}


def write(code):
    os.makedirs(os.path.join(ROOT, "site", "where"), exist_ok=True)
    with open(os.path.join(ROOT, "site", "where", code + ".json"), "w", encoding="utf-8") as f:
        json.dump(data(code), f, ensure_ascii=False, separators=(",", ":"))


def pictures():
    """Copies the app's postcards under names that say nothing, and the little pictures of Germo (today's Germo). Run by hand:
    python3 -c "import sys; sys.path.insert(0, '_site_src'); import where; where.pictures()" """
    from PIL import Image
    out = os.path.join(ROOT, "site", "img", "where")
    os.makedirs(out, exist_ok=True)
    for i in IDS:
        src = next(p for p in (os.path.join(ROOT, "app", "img", "pc", f"{k}_{i}.webp") for k in "rw") if os.path.exists(p))
        with open(src, "rb") as f, open(os.path.join(out, pic(i) + ".webp"), "wb") as g:
            g.write(f.read())
    for name, src, size in [("g-" + n, "m/" + n, 300) for n in ("depart", "reading", "wave", "postcard", "celebrate", "return")] + [("pin", "pet/germo", 126), ("stamp", "pet/germo", 220)]:
        im = Image.open(os.path.join(ROOT, "app", "img", src + ".webp")).convert("RGBA")
        x0, y0, x1, y1 = im.split()[3].point(lambda v: 255 if v > 90 else 0).getbbox()
        s = max(x1 - x0, y1 - y0) + 20
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        im = im.crop((cx - s // 2, cy - s // 2, cx - s // 2 + s, cy - s // 2 + s))
        im.resize((size, size), Image.LANCZOS).save(os.path.join(out, name + ".webp"), quality=84, method=6)


def slug(code, b):
    return "where" if code == "en" else "where-" + b.LANGS[code][0]


def alternates(b):
    out = [(b.LANGS[c][1], b.BASE + slug(c, b)) for c in b.LANGS]
    return out + [("x-default", b.BASE + "where")]


def page(code, b):
    e, LANGS, BASE = b.e, b.LANGS, b.BASE
    t, x = b.load(code), texts(code)[0]
    home, hl, _, pcode = LANGS[code]
    me = slug(code, b)
    canon = BASE + me
    out = b.head_common(t, code, x["title"], x["desc"], canon, "", NAME + ": " + x["h1a"] + " " + x["h1b"], CSS, alternates=False)
    if code == "en":
        out.append(b.DLEDEX)
    i = out.index(f'<link rel="canonical" href="{canon}">') + 1
    if code == "en":  # proof for the directory Alldle that this page is ours
        out.insert(i, '<meta name="alldle-verify" content="ByacP0UrwPLsNy-Ru2VGvUVqqdy5lRxL">')
    out[i:i] = [f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alternates(b)]
    out = [s.replace(f'content="{BASE}og.png"', f'content="{BASE}site/img/where/{code}-og.jpg"').replace('property="og:site_name" content="Tanetto"', f'property="og:site_name" content="{NAME}"') for s in out]
    ld = {"@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"], "@id": canon + "#game", "url": canon, "name": NAME, "alternateName": x["link"], "description": x["desc"],
          "inLanguage": hl, "isAccessibleForFree": True, "genre": ["Geography", "Quiz", "Puzzle"], "gamePlatform": "Web browser", "applicationCategory": "GameApplication",
          "operatingSystem": "Any", "playMode": "SinglePlayer", "isPartOf": {"@id": BASE + "#site"}, "datePublished": "2027-01-01",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "publisher": {"@type": "Organization", "@id": BASE + "#org", "name": "Snugbloom Studio", "url": BASE}, "image": f"{BASE}site/img/where/{code}-og.jpg"}
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    out.append(f'<link rel="preload" href="site/where/{code}.json" as="fetch" crossorigin><script src="site/t.js" defer data-p="{me}"></script><script src="site/where.js" defer></script>')
    out.append("</head>")
    items = "".join(f'<li><a href="{slug(c, b)}" hreflang="{h}" lang="{h}"' + (' aria-current="page"' if c == code else "") +
                    f'>{e(b.load(c)["lang_name"])}</a></li>' for c, (_s, h, _p, _q) in LANGS.items())
    menu = (f'<details class="langs"><summary><span class="sr">{e(t["lang_label"])}: </span>{b.icon("globe")}'
            f'<span>{e(t["lang_name"])}</span>{b.icon("chev", "ic chev")}</summary><ul>{items}</ul></details>')
    wave = "".join(f'<path d="M96 {y}q8 -7 16 0t16 0 16 0 16 0" fill="none" stroke="currentColor" stroke-width="3"/>' for y in (36, 48, 60))
    o = [f'<body class="hab"><a class="skip" href="#main">{e(t["skip"])}</a>',
         f'<header class="top wrap"><a class="brand" href="{home}" aria-label="Tanetto"><img src="site/img/icon-80.webp" width="40" height="40" alt=""><span>Tanetto</span></a>',
         menu, "</header>", '<main id="main" class="wrap wh">',
         f'<div class="wh-top"><h1><span class="eyebrow">{NAME} · {e(x["kind"])}</span><span>{e(x["h1a"])}</span> <span class="g">{e(x["h1b"])}</span></h1><p class="lead">{e(x["lead"])}</p></div>',
         f'<div id="wait" class="clay" data-err="{e(x["err"])}"><p role="status"></p><button class="btn2 main" type="button" id="retry" hidden>{e(x["retry"])}</button><noscript><p>{e(x["nojs"])}</p></noscript></div>',
         f'<div class="wh-game" id="game" data-l="{code}" hidden>',
         # the envelope
         f'<section class="wh-card" aria-labelledby="stno"><h2 class="sr" id="stno" data-no="{e(x["no"])}"></h2><div class="wh-stage" id="stage" tabindex="-1"><p class="wh-hand a" lang="{hl}">{e(x["from"])}</p><p class="wh-hand b" lang="{hl}">{e(x["to"])}</p>'
         f'<div class="wh-hole" id="hole"><canvas role="img" aria-label="{e(x["pic"])}"></canvas></div>'
         f'<span class="wh-stamp" aria-hidden="true"><i><img src="site/img/where/stamp.webp" width="110" height="110" alt=""></i></span>'
         f'<svg class="wh-mark" viewBox="0 0 164 96" aria-hidden="true"><circle cx="48" cy="48" r="40" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="48" cy="48" r="28" fill="none" stroke="currentColor" stroke-width="2"/><text x="48" y="54" data-no="{{n}}"></text>{wave}</svg></div>'
         f'<p class="wh-cap" id="cap" lang="{hl}" hidden></p></section>',
         # play
         f'<section class="wh-play" aria-label="{e(x["kind"])}"><div class="wh-say"><img id="germo" src="site/img/where/g-depart.webp" width="96" height="96" alt="Germo"><div class="wh-bub" role="status"><p id="talk"></p></div></div>',
         f'<form class="wh-form" id="form" autocomplete="off"><label for="q">{e(x["label"])}</label><div class="wh-row"><input id="q" type="text" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="list" aria-describedby="msg" placeholder="{e(x["ph"])}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="go">'
         f'<button class="btn2 main" type="submit" id="go">{e(x["go"])}</button></div><ul class="wh-list" id="list" role="listbox" aria-label="{e(x["label"])}" hidden></ul><p class="wh-msg" id="msg" role="status"></p>'
         f'<div class="wh-sub"><p class="wh-left" id="left"></p><button class="wh-link" type="button" id="peek">{e(x["peek"])}</button></div></form>',
         f'<div class="clay wh-end" id="end" hidden><h2 id="where" tabindex="-1"></h2><div class="wh-fact"><h3>{e(x["fact"])}</h3><p id="fact"></p></div>'
         f'<h3>{e(x["share_t"])}</h3><p class="wh-shr" id="shr"></p><div class="hb-act"><button class="btn2 main" type="button" id="share">{e(x["share"])}</button><button class="btn2" type="button" id="copy">{e(x["copy"])}</button><p role="status" id="ok"></p></div>'
         f'<dl class="wh-st"><div><dt>{e(x["st_found"])}</dt><dd id="sf"></dd></div><div><dt>{e(x["st_row"])}</dt><dd id="sr"></dd></div></dl><p class="small">{e(x["st_p"])}</p>'
         f'<p class="wh-nx" id="next" role="timer" aria-live="off"></p><button class="btn2 main" type="button" id="again" hidden>{e(x["ready"])}</button></div>',
         f'<div class="wh-more"><button class="btn2" type="button" id="more" hidden>{e(x["more"])}</button><button class="wh-link" type="button" id="back" hidden>{e(x["back"])}</button></div>',
         f'<p class="sr" id="heard" role="status"></p><ul class="wh-notes" id="notes" aria-live="polite"></ul><ul class="wh-g" id="tries" aria-label="{e(x["tries"])}"></ul></section>',
         # map
         f'<section class="wh-map" aria-labelledby="mt"><h2 id="mt">{e(x["map"])}</h2><svg class="m" id="map" viewBox="0 0 720 374" role="img" aria-labelledby="mt"><path class="land" d="{LAND}"/><g id="dots"></g><g id="marks"></g></svg>'
         f'<div class="wh-near" id="near" role="group" aria-label="{e(x["tap"])}" hidden><p>{e(x["tap"])}</p><ul></ul></div><p id="mapp">{e(x["map_p"])}</p></section></div>',
         f'<section class="sec wh-alb" id="alb" aria-labelledby="at" hidden><h2 id="at">{e(x["album"])}</h2><p class="small">{e(x["album_p"])}</p><ul id="album"></ul><button class="btn2" type="button" id="all" hidden>{e(x["all"])}</button></section>',
         f'<section class="sec" aria-labelledby="hw"><div class="clay"><h2 id="hw">{e(x["how_t"])}</h2><ol class="hb-how">' + "".join(f"<li><span>{e(s)}</span></li>" for s in x["how"]) + "</ol></div></section>",
         f'<section class="sec hb-app wh-app" aria-labelledby="ap"><div class="clay"><h2 id="ap">{e(x["app_t"])}</h2><img class="p" src="site/img/where/g-wave.webp" width="220" height="220" alt="" loading="lazy"><p>{e(x["app_p"])}</p>'
         f'<div><div class="cta">{b.badge(code, t, "where").replace("utm_medium%3Dweb", "utm_medium%3Dwhere")}<p class="note">{e(t["cta_note"])} {e(t["age_note"])}</p></div>'
         f'<p class="web">{b.icon("arrow")}<a href="app/?src=where" data-ev="web-where">{e(t["web_link"])}</a></p></div></div>{b.WHO if code == "en" else ""}</section></main>']
    featured = "".join(f'<a href="{u}" target="_blank" rel="noopener"><img src="site/img/badge-{f}.svg" width="{w}" height="{h}" alt="Featured on {n}"></a>'
                       for u, f, n, w, h in (("https://dle.directory", "dle-directory", "DLE.Directory", 227, 54), ("https://dles.games", "dles-games", "dles.games", 182, 55)))
    links = [b.habits_link(code), b.week_link(code), b.missed_link(code), b.newyear_link(code)]
    o.append(f'<footer class="foot"><div class="wrap"><p class="wh-feat">{featured}</p><nav aria-label="{e(t["footer_label"])}"><ul class="links"><li><a href="{home}">Tanetto</a></li>'
             + "".join(f'<li><a href="{u}">{e(n)}</a></li>' for u, n in links) +
             f'<li><a href="privacy.html?lang={pcode}#privacy">{e(t["privacy"])}</a></li><li><a href="{b.terms_slug(code)}">{e(t["terms"])}</a></li>'
             f'<li><a href="press-kit">{e(t["press"])}</a></li><li><a href="mailto:tanettoapp@gmail.com">{e(t["contact"])}</a></li></ul></nav>'
             f'<p>{e(t["made_by"])}</p><p class="tm">{e(t["play_tm"])}</p></div></footer></body></html>')
    return "\n".join(out + o) + "\n"
