/* Postwhere, the daily geography game. Everybody gets the same place on the same date (the player's own calendar day).
   Guesses, streak and album are kept only in this browser (localStorage "tanetto_where"). On the real site, anonymous counts
   (no cookies) go to GoatCounter through site/t.js: game started, outcome, copy/share, opened from a shared link.
   Built texts: site/where/<language>.json (see _site_src/where.py for the format). */
(function () {
  var d = document, $ = function (i) { return d.getElementById(i); }, game = $("game"), D, U, P, today, cur, more = false, lap, place, st, K = "tanetto_where", TRIES = 5;
  var lang = d.documentElement.lang, calm = matchMedia("(prefers-reduced-motion:reduce)"), chosen = -1, active = -1, shown = [], img, S = 0, busy = 0, clock, count = window.tanettoCount || function () {};
  var miles = /^en-(US|GB|LR)$/i.test(navigator.language || ""), loc = (navigator.language || "").slice(0, 2) === lang.slice(0, 2) && lang.length < 3 ? navigator.language : lang, nf = new Intl.NumberFormat(loc, { useGrouping: "always" }), comma = lang === "ja" ? "\u3001" : /^zh/.test(lang) ? "\uff0c" : ", ";
  var IC = ["M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9M9.5 4.5L12 7l2.5-2.5M9.5 19.5L12 17l2.5 2.5", "M7 18h10a4 4 0 0 0 .6-7.9A6 6 0 0 0 6 11.200A3.500 3.500 0 0 0 7 18z",
    "M9 19h8a3.500 3.500 0 0 0 .4-7A5 5 0 0 0 8 13a3 3 0 0 0 1 6zM5 10a4 4 0 0 1 6-3.400M8 2.500v1.500M2.500 9H4M3.800 4.300l1.100 1.100", "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2.500M12 19.500V22M2 12h2.500M19.500 12H22M4.900 4.900l1.800 1.800M17.300 17.300l1.800 1.800M19.100 4.900l-1.800 1.800M6.700 17.300l-1.800 1.800",
    "M12 21a6.500 6.500 0 0 0 6.500-6.500c0-4.500-3.500-6-4-11.500-3 1.500-4.500 4.500-4 7.500-1-.3-1.800-1.200-2-2.500-2 2-3 4-3 6.500A6.500 6.500 0 0 0 12 21z", "M3 6h18v12H3zM3 7l9 7 9-7"];
  var EM = ["\u{1F9CA}", "\u{1F327}\uFE0F", "\u26C5", "\u2600\uFE0F", "\u{1F525}", "\u{1F48C}"], AR = ["\u2B06\uFE0F", "\u2197\uFE0F", "\u27A1\uFE0F", "\u2198\uFE0F", "\u2B07\uFE0F", "\u2199\uFE0F", "\u2B05\uFE0F", "\u2196\uFE0F"];
  var HOLE = [.47, .56, .66, .78, .9, 1], CROP = [.24, .35, .5, .7, .9, 1], POSE = ["depart", "reading", "wave", "postcard", "celebrate", "return"];

  function el(t, c, x) { var n = d.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function svg(t, a) { var n = d.createElementNS("http://www.w3.org/2000/svg", t); for (var k in a) n.setAttribute(k, a[k]); return n; }
  function f(s, v) { return s.replace(/\{(\w)\}/g, function (_, k) { return v[k]; }); }
  function plain(s) { var o = ""; for (var i = 0; i < s.length; i++) o += String.fromCharCode(s.charCodeAt(i) ^ 5); return o; }
  function norm(s) { return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/\u0142/g, "l").replace(/\u0131/g, "i").replace(/[\u2019'’.\-]/g, " ").replace(/\s+/g, " ").trim(); }

  /* ---------- calendar ---------- */
  function dayNo(t) { return Math.max(1, Math.round((Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()) - Date.UTC(2026, 11, 21)) / 864e5) + 1); }
  function indexOf(n) { var b = atob(D.s), i = (n - 1) % b.length; return b.charCodeAt(i) ^ (((i * 73 + 41) ^ ((i >> 2) * 29)) & 255); }

  /* ---------- saved on this device only ---------- */
  function load() { var o; try { o = JSON.parse(localStorage.getItem(K)); } catch (e) { o = null; } if (!o || !o.days) return { v: 1, days: {} };
    Object.keys(o.days).forEach(function (n) { var x = o.days[n]; if (!x || !Array.isArray(x.g) || !x.g.every(function (i) { return P[i] && i === +i; })) delete o.days[n]; }); /* a damaged day is dropped, not the game */
    return o; }
  function save() { try { localStorage.setItem(K, JSON.stringify(st)); } catch (e) { /* private window: the game still works */ } }
  function got(n) { var o = st.days[n]; return o && o.d && !o.l; } /* played on its own day */
  function row() { /* days in a row; one skipped day between two played days is forgiven */
    var n = today, c = 0, miss = 0;
    if (!got(n)) n--;
    for (; n > 0 && miss < 2; n--) if (got(n)) { c++; miss = 0; } else miss++;
    return c;
  }

  /* ---------- geography ---------- */
  var R = Math.PI / 180;
  function km(a, b) { var s = Math.sin((b.y - a.y) * R / 2), t = Math.sin((b.x - a.x) * R / 2); return 12742 * Math.asin(Math.sqrt(s * s + Math.cos(a.y * R) * Math.cos(b.y * R) * t * t)); }
  function bearing(a, b) { /* constant compass direction: agrees with what the flat map shows */
    var dx = (b.x - a.x + 540) % 360 - 180, m = function (y) { return Math.log(Math.tan(Math.PI / 4 + Math.max(-85, Math.min(85, y)) * R / 2)); };
    return (Math.atan2(dx * R, m(b.y) - m(a.y)) / R + 360) % 360;
  }
  function band(k) { return k > 8000 ? 0 : k > 4000 ? 1 : k > 1500 ? 2 : k > 400 ? 3 : 4; }
  function far(k) { var v = miles ? k / 1.609344 : k; return nf.format(v < 10 ? Math.max(1, Math.round(v)) : Math.round(v)) + "\u00a0" + (miles ? "mi" : lang === "ru" ? "км" : "km"); }
  function X(x) { return ((x + 170 + 360) % 360) * 2; }
  function Y(y) { return (84 - y) * 2.4; }

  /* ---------- the envelope and its hole ---------- */
  function draw(s) {
    S = s;
    var i = Math.min(4, Math.floor(s)), t = s - i, h = HOLE[i] + (HOLE[i + 1] - HOLE[i]) * t, c = CROP[i] + (CROP[i + 1] - CROP[i]) * t;
    var box = $("stage"), W = box.clientWidth, w = W * h, hole = $("hole"), cv = hole.firstElementChild, r = Math.min(2.5, window.devicePixelRatio || 1), g;
    hole.style.width = w + "px"; hole.style.height = w / 1.5 + "px"; hole.style.margin = -w / 3 + "px 0 0 " + -w / 2 + "px";
    hole.style.borderRadius = s >= 5 ? "3px" : Math.round(w * .33 * Math.max(.12, 1 - s * .2)) + "px";
    if (!img) return;
    var cw = Math.round(w * r), ch = Math.round(w / 1.5 * r);
    if (cv.width !== cw || cv.height !== ch) { cv.width = cw; cv.height = ch; }
    g = cv.getContext("2d"); g.imageSmoothingQuality = "high";
    var sx = Math.min(Math.max(place.fx - c / 2, 0), 1 - c) * img.width, sy = Math.min(Math.max(place.fy - c / 2, 0), 1 - c) * img.height;
    g.drawImage(img, sx, sy, img.width * c, img.height * c, 0, 0, cv.width, cv.height);
  }
  function openTo(s) {
    if (calm.matches || S === s) return draw(s);
    var a = S, me = ++busy, t0 = performance.now(), ms = s === 5 ? 1100 : 800;
    (function step(now) { if (me !== busy) return; var t = Math.min(1, Math.max(0, now - t0) / ms), q = 1 - Math.pow(1 - t, 3); draw(a + (s - a) * q); if (t < 1) requestAnimationFrame(step); })(t0);
  }

  /* ---------- map ---------- */
  function ring(a, k) { /* every point of the Earth at k km from a, as a line on the flat map */
    var o = "", px = null, r = k / 6371, la = a.y * R;
    for (var i = 0; i <= 180; i++) {
      var b = i * 2 * R, y = Math.asin(Math.sin(la) * Math.cos(r) + Math.cos(la) * Math.sin(r) * Math.cos(b)), x = a.x + Math.atan2(Math.sin(b) * Math.sin(r) * Math.cos(la), Math.cos(r) - Math.sin(la) * Math.sin(y)) / R;
      var u = X(x), v = Y(y / R); o += (px === null || Math.abs(u - px) > 300 ? "M" : "L") + u.toFixed(1) + " " + v.toFixed(1); px = u;
    }
    return o;
  }
  function pin(p, c) { return svg("circle", { cx: X(p.x), cy: Y(p.y), r: 6.5, "class": "pin " + c }); }
  function marks() {
    var g = $("marks"), day = st.days[cur] || { g: [] }, last = null;
    g.textContent = "";
    day.g.forEach(function (i) { if (i !== place.i) { var k = km(P[i], place), c = "t" + band(k); if (!day.d) g.appendChild(svg("path", { d: ring(P[i], k), "class": "ring " + c })); last = P[i]; } });
    if (day.d && last) { var x1 = X(last.x), x2 = X(place.x), y1 = Y(last.y), y2 = Y(place.y); g.appendChild(svg("path", { "class": "way", d: "M" + x1 + " " + y1 + "Q" + (x1 + x2) / 2 + " " + (Math.min(y1, y2) - Math.abs(x2 - x1) * .22 - 8) + " " + x2 + " " + y2 })); }
    day.g.forEach(function (i) { if (i !== place.i) g.appendChild(pin(P[i], "t" + band(km(P[i], place)))); });
    if (day.d) g.appendChild(svg("image", { href: "site/img/where/pin.webp", x: X(place.x) - 21, y: Y(place.y) - 38, width: 42, height: 42 }));
  }
  function tapMap(ev) {
    if ((st.days[cur] || {}).d) return;
    var b = $("map").getBoundingClientRect(), u = (ev.clientX - b.left) / b.width * 720, v = (ev.clientY - b.top) / b.height * 374, p = { x: u / 2 - 170, y: 84 - v / 2.4 }, ul = $("near").querySelector("ul"), used = (st.days[cur] || { g: [] }).g;
    var old = $("tapm"); if (old) old.remove();
    $("map").appendChild(svg("circle", { id: "tapm", cx: u, cy: v, r: 9, "class": "tap" }));
    ul.textContent = "";
    P.filter(function (q) { return used.indexOf(q.i) < 0; }).map(function (q) { return [Math.hypot(X(q.x) - u, Y(q.y) - v), q]; }).sort(function (a, c) { return a[0] - c[0]; }).slice(0, 6).forEach(function (z) {
      var li = el("li"), bt = el("button"); bt.type = "button"; label(bt, z[1]);
      bt.addEventListener("click", function () { choose(z[1].i); $("go").focus({ preventScroll: true }); $("form").scrollIntoView({ block: "center", behavior: calm.matches ? "auto" : "smooth" }); });
      li.appendChild(bt); ul.appendChild(li);
    });
    $("near").hidden = false;
  }

  /* ---------- choosing a place ---------- */
  function label(n, p) { n.appendChild(d.createTextNode(p.n)); if (p.c !== p.n) { n.appendChild(d.createTextNode(" ")); n.appendChild(el("span", "", p.c)); } }
  function full(p) { return p.c !== p.n ? p.n + comma + p.c : p.n; }
  function choose(i) { chosen = i; $("q").value = full(P[i]); close(); msg(""); }
  function close() { $("list").hidden = true; $("q").setAttribute("aria-expanded", "false"); $("q").removeAttribute("aria-activedescendant"); active = -1; }
  function msg(s) { $("msg").textContent = s; }
  function find(s) {
    var q = norm(s); if (!q) return [];
    return P.map(function (p) { var k = -1; p.k.forEach(function (w, j) { var at = w.indexOf(q); if (at >= 0) { var v = (at === 0 ? 0 : w.charAt(at - 1) === " " ? 2 : 6) + (j ? 1 : 0); if (k < 0 || v < k) k = v; } }); return [k, p]; })
      .filter(function (z) { return z[0] >= 0; }).sort(function (a, b) { return a[0] - b[0] || a[1].n.localeCompare(b[1].n, lang); }).map(function (z) { return z[1]; });
  }
  function slip(a, b) { /* at most one wrong, missing or extra letter */
    var i = 0, n = a.length, m = b.length;
    if (Math.abs(n - m) > 1) return false;
    while (i < n && a[i] === b[i]) i++;
    return a.slice(i + (n >= m ? 1 : 0)) === b.slice(i + (m >= n ? 1 : 0));
  }
  function close1(s) { var q = norm(s); return q.length < 5 ? [] : P.filter(function (p) { return p.k.some(function (w) { return slip(q, w); }); }); }
  function suggest() {
    var ul = $("list"), used = (st.days[cur] || { g: [] }).g;
    shown = find($("q").value); if (!shown.length) shown = close1($("q").value); ul.textContent = ""; active = -1; $("q").removeAttribute("aria-activedescendant");
    shown.forEach(function (p, i) {
      var li = el("li"); li.id = "o" + i; li.setAttribute("role", "option"); li.setAttribute("aria-selected", "false"); label(li, p);
      if (used.indexOf(p.i) >= 0) li.setAttribute("aria-disabled", "true");
      li.addEventListener("pointerdown", function (e) { e.preventDefault(); });
      li.addEventListener("click", function () { choose(p.i); $("go").focus({ preventScroll: true }); });
      ul.appendChild(li);
    });
    ul.hidden = !shown.length; $("q").setAttribute("aria-expanded", String(!!shown.length)); if (shown.length) ul.scrollIntoView({ block: "nearest" });
    msg($("q").value.trim() && !shown.length ? U.none : "");
  }
  function move(k) {
    if ($("list").hidden) suggest();
    if (!shown.length) return;
    var o = $("list").children; if (active >= 0) o[active].setAttribute("aria-selected", "false");
    active = (active + k + shown.length + (active < 0 && k < 0 ? 1 : 0)) % shown.length;
    o[active].setAttribute("aria-selected", "true"); o[active].scrollIntoView({ block: "nearest" }); $("q").setAttribute("aria-activedescendant", "o" + active);
  }
  function submit(e) {
    e.preventDefault();
    if (chosen < 0) { var s = find($("q").value), q = norm($("q").value); if (q && (s.length === 1 || (s[0] && norm(s[0].n) === q))) chosen = s[0].i; }
    if (chosen < 0) { suggest(); if (shown.length || !$("q").value.trim()) msg(U.pick); $("q").focus(); return; }
    var day = st.days[cur] || (st.days[cur] = { g: [], d: 0 });
    if (day.g.indexOf(chosen) >= 0) { msg(U.dup); $("q").select(); chosen = -1; return; }
    if (!day.g.length) count(cur === today ? "where-start" : "where-start-past");
    day.g.push(chosen); day.d = chosen === place.i ? 1 : day.g.length >= TRIES ? 2 : 0;
    if (day.d && cur !== today) day.l = 1;
    save(); chosen = -1; $("q").value = ""; close(); msg(""); $("near").hidden = true; var t = $("tapm"); if (t) t.remove();
    if (day.d) count(cur !== today ? "where-past" : day.d === 1 ? "where-found" + day.g.length : "where-lost");
    render(true);
    var g = P[day.g[day.g.length - 1]];
    $("heard").textContent = day.d ? "" : g.n + comma + far(km(g, place)) + comma + U.dirs[Math.round(bearing(g, place) / 45) % 8];
    if (!day.d && matchMedia("(max-width:899px)").matches) { $("stage").focus({ preventScroll: true }); $("stage").scrollIntoView({ block: "start", behavior: calm.matches ? "auto" : "smooth" }); }
  }

  /* ---------- what the page shows ---------- */
  function note(key, title, text, cls) { return { k: key, t: title, x: text, c: cls }; }
  function notes(day, miss) {
    var o = [], c = place.c, h, time;
    if (miss || day.p) o.push(note("n", U.note, place.clue));
    if (miss > 1) {
      try { time = new Intl.DateTimeFormat(loc, { hour: "numeric", minute: "2-digit", timeZone: place.z }).format(new Date()); h = +new Intl.DateTimeFormat("en", { hour: "numeric", hourCycle: "h23", timeZone: place.z }).format(new Date()); } catch (e) { time = ""; }
      if (time) o.push(note("t", U.time, f(h >= 7 && h < 22 ? U.day : U.night, { t: time })));
    }
    if (miss > 3) o.push(note("s", U.stamp, f(U.stamp_b, { c: c })));
    else if (miss > 2) o.push(note("s", U.stamp, f(U.stamp_a, { c: c.split(" · ").map(function (w) { var a = Array.from(w); return a[0] + a.slice(1).map(function (z) { return z === " " ? "  " : "\u00a0_"; }).join(""); }).join(" · ") })));
    return o;
  }
  function say(pose, text) { $("germo").src = "site/img/where/g-" + pose + ".webp"; if ($("talk").textContent !== text) $("talk").textContent = text; }
  function result(day) {
    var o = ["Postwhere #" + cur + " " + (day.d === 1 ? day.g.length : "X") + "/" + TRIES];
    o.push(day.g.map(function (i) { return i === place.i ? EM[5] : EM[band(km(P[i], place))] + AR[Math.round(bearing(P[i], place) / 45) % 8]; }).join(" "));
    o.push("\u201c" + (day.d === 1 ? U.win[day.g.length - 1] : U.lose) + "\u201d");
    return o.join("\n");
  }
  function link() { return d.querySelector("link[rel=canonical]").href + "#" + cur; }
  function render(fresh) {
    var day = st.days[cur] || { g: [], d: 0 }, miss = day.g.length - (day.d === 1 ? 1 : 0), ul = $("tries"), nl = $("notes");
    ul.textContent = ""; game.classList.toggle("first", !day.g.length);
    day.g.forEach(function (i) {
      var p = P[i], k = km(p, place), ok = i === place.i, t = ok ? 5 : band(k), li = el("li"), b = el("span", "wh-t t" + t), ic = svg("svg", { viewBox: "0 0 24 24", "aria-hidden": "true" }), n = el("span"), a = Math.round(bearing(p, place));
      ic.appendChild(svg("path", { d: IC[t] })); b.appendChild(ic); li.appendChild(b); n.appendChild(el("b", "", p.n)); li.appendChild(n); li.appendChild(el("span", "d", ok ? "" : far(k)));
      if (!ok) { var s = svg("svg", { viewBox: "0 0 24 24", "class": "wh-ar", role: "img", "aria-label": U.dirs[Math.round(a / 45) % 8] }); s.appendChild(svg("path", { d: "M12 20V5M6 11l6-6 6 6", transform: "rotate(" + a + " 12 12)" })); li.appendChild(s); }
      ul.appendChild(li);
    });
    var had = nl.children.length; nl.textContent = "";
    (day.d ? [] : notes(day, miss)).forEach(function (o, i, all) { var li = el("li", fresh && i === all.length - 1 && (miss > 1 || !had) ? "new" : ""); li.appendChild(el("h3", "", o.t)); li.appendChild(el("p", "", o.x)); nl.insertBefore(li, nl.firstChild); });
    $("left").textContent = f(U.left, { n: TRIES - day.g.length }); $("peek").hidden = !!(miss || day.p);
    $("stage").classList.toggle("open", !!day.d); $("stage").classList.toggle("wide", miss > 2); $("form").hidden = !!day.d; $("mapp").hidden = !!day.d; $("end").hidden = !day.d;
    $("hole").firstElementChild.setAttribute("aria-label", day.d ? f(U.picfull, { p: full(place) }) : U.pic);
    if (fresh) openTo(day.d ? 5 : miss); else draw(day.d ? 5 : miss);
    marks(); pile(); $("cap").hidden = !day.d; $("back").hidden = cur === today;
    if (!day.d) {
      $("more").hidden = true;
      if (!day.g.length) say("depart", U.hi); else { var l = day.g[day.g.length - 1], kb = band(km(P[l], place)); say(POSE[Math.min(3, 1 + miss % 3)], U.hot[kb][day.g.length % 2]); }
      return;
    }
    $("cap").textContent = full(place); say(day.d === 1 ? "celebrate" : "return", U.bye[day.d - 1]);
    $("where").textContent = U.was.replace("{p}", ""); $("where").appendChild(el("span", "", full(place))); $("fact").textContent = place.fact; $("shr").textContent = result(day) + "\n" + link();
    var all = Object.keys(st.days).map(Number).filter(function (n) { return st.days[n].d; }).sort(function (a, b) { return b - a; });
    $("sf").textContent = all.filter(function (n) { return st.days[n].d === 1; }).length + "/" + all.length; $("sr").textContent = row(); $("sr").parentNode.hidden = row() === 1;
    var nx = nextPast(); $("more").hidden = !nx; tick();
    if (fresh) setTimeout(function () { $("where").focus({ preventScroll: true }); if (matchMedia("(max-width:899px)").matches) $("stage").scrollIntoView({ block: "start", behavior: calm.matches ? "auto" : "smooth" }); }, 60);
  }
  function nextPast() { for (var n = today - 1; n > 0; n--) if (!(st.days[n] || {}).d && n !== cur) return n; return cur !== today && !(st.days[today] || {}).d ? today : 0; }
  function pile() { /* every postcard sent so far: the picture if played, a sealed envelope if not (never the answer) */
    var ul = $("album"), n = today - 1, from = more ? 1 : Math.max(1, today - 12); ul.textContent = "";
    for (; n >= from; n--) {
      var o = st.days[n] || {}, li = el("li"), bt = el("button", o.d ? "pc" : "env"), p = P[indexOf(n)];
      bt.type = "button"; if (n === cur) bt.setAttribute("aria-current", "true");
      if (o.d) { var im = el("img"); im.loading = "lazy"; im.width = 960; im.height = 640; im.alt = ""; im.src = "site/img/where/" + p.f + ".webp"; bt.appendChild(im); bt.appendChild(el("span", "", "#" + n + " " + p.n)); }
      else { bt.appendChild(el("i")); bt.appendChild(el("span", "", "#" + n)); bt.setAttribute("aria-label", f(U.no, { n: n })); }
      bt.addEventListener("click", go.bind(null, n)); li.appendChild(bt); ul.appendChild(li);
    }
    $("alb").hidden = today < 2; $("all").hidden = from === 1;
  }
  function setPlace(n) {
    cur = n; place = P[indexOf(n)]; lap = Math.floor((n - 1) / P.length) % 2; place.fx = lap ? place.b[0] : place.a[0]; place.fy = lap ? place.b[1] : place.a[1];
    [].forEach.call(d.querySelectorAll("[data-no]"), function (x) { x.textContent = f(x.getAttribute("data-no"), { n: n }); });
    img = null; S = 0; var c = $("hole").firstElementChild; c.width = c.width; var pic = new Image(); /* canvas wiped: no trace of the previous picture */
    pic.onload = function () { if (cur === n) { img = pic; draw(S); } }; pic.onerror = fail; pic.src = "site/img/where/" + place.f + ".webp";
  }
  function go(n) {
    if (n === cur) return; chosen = -1; $("q").value = ""; msg(""); $("ok").textContent = $("heard").textContent = ""; $("near").hidden = true; var t = $("tapm"); if (t) t.remove();
    busy++; setPlace(n); render(false); $("main").scrollIntoView({ block: "start", behavior: calm.matches ? "auto" : "smooth" });
    if ((st.days[n] || {}).d) $("where").focus({ preventScroll: true }); else $("stage").focus({ preventScroll: true });
  }
  function tick() {
    clearTimeout(clock);
    var n = new Date(), m = new Date(n.getFullYear(), n.getMonth(), n.getDate() + 1) - n, two = function (v) { return ("0" + Math.floor(v)).slice(-2); };
    if (dayNo(n) !== today) { $("next").textContent = ""; $("again").hidden = false; return; }
    $("next").textContent = f(U.next, { t: two(m / 36e5) + ":" + two(m / 6e4 % 60) + ":" + two(m / 1e3 % 60) });
    clock = setTimeout(tick, 1000 - n.getMilliseconds());
  }

  /* ---------- share ---------- */
  function ok() { var s = $("ok"); s.textContent = ""; setTimeout(function () { s.textContent = U.copied; }, 30); count("where-copy"); }
  function old(s) { var a = el("textarea"), y = false, from = d.activeElement; a.value = s; a.readOnly = true; a.style.cssText = "position:fixed;opacity:0"; d.body.appendChild(a); a.select(); try { y = d.execCommand("copy"); } catch (e) { y = false; } a.remove(); if (from) from.focus(); if (y) ok(); else window.prompt("", s); }

  /* ---------- start ---------- */
  function start() {
    st = load(); today = dayNo(new Date());
    var g = $("dots"); P.forEach(function (p) { g.appendChild(svg("circle", { cx: X(p.x), cy: Y(p.y), r: 2.6, "class": "dot" })); });
    var h = +location.hash.slice(1); setPlace(h > 0 && h < today && h % 1 === 0 ? h : today); /* a friend's link opens the friend's postcard */
    $("wait").hidden = true; game.hidden = false; render(false);
    if (location.hash.length > 1) { count("where-from-share"); history.replaceState(null, "", location.pathname + location.search); }
    offline();
  }
  function fail() { $("wait").hidden = false; $("wait").firstElementChild.textContent = $("wait").getAttribute("data-err"); $("retry").hidden = false; game.hidden = true; }
  function offline() { /* after the first visit the game also opens without a connection, tomorrow's postcard included */
    if (!("serviceWorker" in navigator) || !/^https:|^http:\/\/(localhost|127\.)/.test(location.href)) return;
    navigator.serviceWorker.register("where-sw.js", { scope: "where" }).then(function () { return navigator.serviceWorker.ready; }).then(function (r) {
      var u = [location.origin + location.pathname, "site/img/where/" + P[indexOf(today + 1)].f + ".webp"].concat(POSE.map(function (p) { return "site/img/where/g-" + p + ".webp"; }), "site/img/where/pin.webp");
      performance.getEntriesByType("resource").forEach(function (e) { if (e.name.indexOf(location.origin + "/") === 0) u.push(e.name); });
      r.active.postMessage(u);
    }).catch(function () { /* the game works anyway */ });
  }
  function get() {
    fetch("site/where/" + game.getAttribute("data-l") + ".json").then(function (r) { if (!r.ok) throw r; return r.json(); }).then(function (j) {
      D = j; U = j.u;
      P = j.p.map(function (a, i) { return { i: i, n: a[0], c: a[1], y: a[2], x: a[3], z: a[4], a: [a[5], a[6]], b: [a[7], a[8]], clue: plain(a[9]), fact: plain(a[10]), f: plain(a[11]), k: [a[0], a[1]].concat(a[12].split("|")).map(norm) }; });
      start();
    }).catch(fail);
  }
  $("retry").addEventListener("click", function () { location.reload(); }); $("again").addEventListener("click", function () { location.reload(); });
  $("form").addEventListener("submit", submit);
  $("q").addEventListener("input", function () { chosen = -1; suggest(); });
  $("q").addEventListener("keydown", function (e) {
    if (e.isComposing) return;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); move(e.key === "ArrowDown" ? 1 : -1); }
    else if (e.key === "Enter" && active >= 0) { e.preventDefault(); choose(shown[active].i); }
    else if (e.key === "Escape") { if (!$("list").hidden) close(); else { $("q").value = ""; chosen = -1; } }
  });
  $("q").addEventListener("blur", function () { setTimeout(function () { if (d.activeElement !== $("q")) close(); }, 120); });
  $("map").addEventListener("click", tapMap);
  $("more").addEventListener("click", function () { var n = nextPast(); if (n) go(n); });
  $("back").addEventListener("click", function () { go(today); });
  $("all").addEventListener("click", function () { more = true; pile(); });
  $("peek").addEventListener("click", function () { var day = st.days[cur] || (st.days[cur] = { g: [], d: 0 }); day.p = 1; save(); render(true); $("q").focus({ preventScroll: true }); });
  $("copy").addEventListener("click", copy);
  function copy() { var s = $("shr").textContent; if (navigator.clipboard) navigator.clipboard.writeText(s).then(ok, function () { old(s); }); else old(s); }
  if (navigator.share) $("share").addEventListener("click", function () { navigator.share({ text: $("shr").textContent }).then(function () { count("where-share"); }, function (e) { if (!e || e.name !== "AbortError") copy(); /* closed by the player: nothing; not allowed here (inside a game directory): copy */ }); });
  else { $("share").hidden = true; $("copy").classList.add("main"); }
  /* inside another site's frame (game directories) the store and our other pages open in a new tab: Google Play refuses to open in a frame */
  var fuori = true; try { fuori = window.top !== window.self; } catch (e) { /* another site: yes, a frame */ }
  if (fuori) d.querySelectorAll("a[href]").forEach(function (a) { var h = a.getAttribute("href"); if (h.charAt(0) !== "#" && !a.hasAttribute("hreflang")) { a.target = "_blank"; a.rel = "noopener"; } });
  var rs; addEventListener("resize", function () { cancelAnimationFrame(rs); rs = requestAnimationFrame(function () { if (place) draw(S); }); });
  d.addEventListener("visibilitychange", function () { if (!d.hidden && place && cur === today && dayNo(new Date()) !== today && !((st.days[cur] || {}).g || []).length) location.reload(); });
  get();
})();
