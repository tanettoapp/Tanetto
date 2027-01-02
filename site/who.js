/* "Which Tanetto are you?" (/who). Texts: site/who-data.js, built from _site_src/who_texts.py (see who.py for the links).
   Nothing leaves the browser except anonymous counts through site/t.js. The link carries only the type: /who-cat, /who-penguin#cat.
   The pictures to share are drawn here, in a canvas. */
(function () {
  var d = document, D = window.TANETTO_WHO, $ = function (i) { return d.getElementById(i); }, root = d.documentElement, B = d.body, KEY = "tanetto_who", INK = "#24164A", CREAM = "#FFF7E3";
  var base = B.getAttribute("data-b"), count = window.tanettoCount || function () {}, VIEWS = ["intro", "quiz", "pair", "own"];
  var me = null, friend = null, step = 0, picks = [], lock = 0, pics = {}, shot = ["own", 0], turn = 0, since = 0;
  if (!D) return;
  var at = /^#([a-z]+)(?:\+([a-z]+))?$/i.exec(location.hash); /* /who#cat is /who-cat */
  if (at && !B.hasAttribute("data-f") && D.t.indexOf(at[1].toLowerCase()) >= 0) { location.replace("who-" + at[1].toLowerCase() + (at[2] ? "#" + at[2].toLowerCase() : "")); return; }
  var C = { /* ground, circle, hill, words */
    sprout: ["#FFD35A", "#FFE592", "#F7B733", "#2C7A45"], otter: ["#86E0C0", "#B4F0DB", "#46BF95", "#8A4B2E"], firefly: ["#2E1F63", "#4A3494", "#22154F", "#5B3FC4"], cat: ["#FF8A7A", "#FFAFA3", "#E85F50", "#B5352A"],
    fox: ["#A691FF", "#C6B9FF", "#8466EE", "#B8430F"], penguin: ["#FF9DBB", "#FFC2D5", "#F0718F", "#B32655"], dragon: ["#FFAE73", "#FFCDA6", "#EE8740", "#0F766E"] };
  var GIFT = { sprout: "Germo grows a new leaf", otter: "Ondi saves you a pebble", firefly: "Lumi glows a little brighter", cat: "Miko purrs", fox: "Rufi wants to know what's next", penguin: "Pingo does a spin on the ice", dragon: "Dori's little flame gets warmer" };

  function ok(t) { return D.t.indexOf(t) >= 0; }
  function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function src(t, k) { return "site/img/who/" + t + "-" + k + ".webp"; }
  function get(s, k) { try { return s.getItem(k); } catch (e) { return null; } }
  function put(s, k, v) { try { s.setItem(k, v); } catch (e) { /* private window: the quiz still works */ } }
  function store(w) { try { return window[w]; } catch (e) { return null; } }
  var L = store("localStorage"), SS = store("sessionStorage");
  function color(t) { if (t) root.setAttribute("data-c", t); else root.removeAttribute("data-c"); d.querySelector("meta[name=theme-color]").content = t ? C[t][0] : "#68BFF5"; }
  function view(names, focus) {
    VIEWS.forEach(function (v) { $(v).hidden = names.indexOf(v) < 0; });
    if (names.indexOf("pair") >= 0) { var p = texts("pair")[3]; stand($("ph"), [[p[0], "a"], [p[1], p[0] === p[1] ? "b" : "a"]]); }
    if (names.indexOf("own") >= 0) stand($("oh"), [[me, "a"]]);
    B.classList.toggle("quiz", names[0] === "quiz");
    window.scrollTo(0, 0); if (focus) focus.focus({ preventScroll: true });
  }
  function anim(n, c) { n.classList.remove(c); void n.offsetWidth; n.classList.add(c); }
  function joke(n, a, b) { n.textContent = a + " "; var i = d.createElement("i"); i.textContent = b; n.appendChild(i); }

  /* ---------- the seven questions ---------- */
  function ask(i, heard) {
    step = i; lock = 0; var q = D.q[i], t = q[1], h = $("host"), box = $("ans");
    color(t); h.src = src(t, "q"); h.classList.remove("hop"); anim(h, "up"); $("card").classList.remove("drop"); anim($("card"), "drop");
    $("num").textContent = (i + 1) + "/7"; [].forEach.call($("dots").children, function (x, n) { x.className = n <= i ? "on" : ""; });
    $("qt").textContent = ""; var s = d.createElement("span"); s.className = "sr"; s.textContent = (heard ? heard + " " : "") + "Question " + (i + 1) + " of 7. "; $("qt").appendChild(s); $("qt").appendChild(d.createTextNode(q[0]));
    $("qt").hidden = false; $("say").hidden = true; $("say").textContent = ""; box.className = ""; box.textContent = "";
    q[2].forEach(function (a, n) { var b = d.createElement("button"); b.type = "button"; b.textContent = a[0]; if (picks[i] === n && heard === null) b.setAttribute("aria-description", "your last answer"); b.addEventListener("click", function () { choose(n, b); }); box.appendChild(b); });
    anim(box, "in"); new Image().src = src(t, "r"); if (D.q[i + 1]) new Image().src = src(D.q[i + 1][1], "q");
    $("qt").focus({ preventScroll: true }); window.scrollTo(0, 0);
  }
  function choose(n, b) {
    if (lock) { if (Date.now() - since > 350) next(); return; } /* a second tap moves on; a double tap does not */
    var q = D.q[step], t = q[1], line = q[2][n][3], h = $("host");
    lock = 1; since = Date.now(); if (step === 0) count("who-start"); picks[step] = n; b.classList.add("me"); $("ans").classList.add("done");
    h.src = src(t, "r"); h.classList.remove("up"); anim(h, "hop"); $("qt").hidden = true; $("say").hidden = false; $("say").textContent = line;
    if (step === 6) { var r = result(); new Image().src = src(r, "a"); if (friend) pairOf(r, friend).forEach(function (x, k, p) { new Image().src = src(x, p[0] === x && k ? "b" : "a"); }); }
    var mine = ++turn; lock = setTimeout(function () { if (mine === turn) next(D.n[t] + " says: " + line); }, 1050 + line.length * 24);
  }
  function next(heard) { clearTimeout(lock); turn++; if (step < 6) ask(step + 1, heard || ""); else done(); }
  function result() { /* the answer's own type counts 3, its second type 1; a tie goes to the latest answer. Same rule as who_texts.py */
    var s = D.t.map(function () { return 0; }), last = D.t.map(function () { return -1; }), best = 0;
    picks.forEach(function (n, i) { var a = D.q[i][2][n]; s[a[1]] += 3; s[a[2]] += 1; last[a[1]] = i; });
    s.forEach(function (v, i) { if (v > s[best] || (v === s[best] && last[i] > last[best])) best = i; });
    return D.t[best];
  }
  function done() { me = result(); put(L, KEY, me); count("who-done-" + me, "who"); if (friend) count("who-pair"); show(true); }

  /* ---------- what you are, what you two are ---------- */
  function pairOf(a, b) { return D.p[a + "+" + b] ? [a, b] : [b, a]; }
  function pairName(p) { return p[0] === p[1] ? D.two[p[0]] : cap(p[0]) + " + " + cap(p[1]); }
  function link(k) { return base + (k === "pair" ? "who-" + (me || sender) + "#" + (me ? friend : other) : "who-" + me); }
  function path(k) { return link(k).slice(base.length); }
  function size(t, k, W, H, n) { /* width of the whole picture so that the body takes its share of W and nothing is taller than H */
    var m = D.m[t + "-" + k]; return Math.min(W * (n === 1 ? .8 : .47) / m[2], H * m[0]); }
  function stand(h, list) { /* Tanetti side by side, placed by their bodies: tails, wings and speed lines may go past the edge */
    h.textContent = ""; h.who = list; var n = list.length, W = h.clientWidth || 328, H = h.clientHeight || 220;
    list.forEach(function (x, i) { var m = D.m[x[0] + "-" + x[1]], w = size(x[0], x[1], W, H, n), c = i ? 1 - m[1] : m[1], e = new Image(); e.src = src(x[0], x[1]); e.alt = D.n[x[0]]; e.className = "up" + (i ? " fl2" : ""); e.style.width = w + "px"; e.style.left = W * (n === 1 ? .5 : i ? .76 : .24) - c * w + "px"; h.appendChild(e); });
  }
  function texts(k) {
    if (k === "own") return ["I'm the " + cap(me) + ". " + D.r[me][0] + " " + D.r[me][1] + "\nWhat are you?", D.r[me], "I'm the " + cap(me)];
    var p = pairOf(me || sender, me ? friend : other), j = D.p[p[0] + "+" + p[1]];
    return [pairName(p) + ". " + j[0] + " " + j[1], j, pairName(p), p];
  }
  function showPair() {
    var t = texts("pair"), p = t[3];
    $("pn").textContent = t[2]; joke($("pj"), t[1][0], t[1][1]); $("pr").textContent = t[1][2];
    $("pw").textContent = !me ? "These two took the quiz. It explains a lot." : me === friend ? "You're both the " + cap(me) + ". Nobody else should have to sit between you." : "You're the " + cap(me) + ". Your friend is the " + cap(friend) + ". They should probably know."; 
    [].forEach.call($("pair").querySelectorAll(".act"), function (x) { x.hidden = !me; }); $("mine").hidden = !!me;
  }
  function show(fresh) {
    var two = !!friend, r = D.r[me], n = D.n[me]; pics = {}; color(me);
    $("on").textContent = "You're the " + cap(me); joke($("oj"), r[0], r[1]);
    $("ro").textContent = ""; r[2].split(/(?<=[.”]) (?=[A-Z])/).forEach(function (s) { var p = d.createElement("p"); p.textContent = s; $("ro").appendChild(p); });
    $("fr").textContent = r[3]; $("fg").textContent = r[4];
    joke($("sh"), two ? "That's one friend." : "Who's", two ? "Who's next?" : "your person?");
    $("sp").textContent = two ? "Send yours to somebody else. They take the quiz, and you find out what you two are." : "Somebody came to mind already. They take the quiz, and you find out what you two are together.";
    joke($("hh"), "A tiny habit,", "made for the " + cap(me)); $("ha").textContent = r[5];
    joke($("ah"), "Your " + cap(me), "lives here.");
    $("ap").textContent = n + " is one of seven companions in Tanetto, a cozy app for tiny habits. You drink a glass of water, " + GIFT[me] + ". " +
      (D.x.indexOf(me) < 0 ? n + " is free, and so is the app." : n + " comes with Tanetto Plus, the optional subscription. Germo, Ondi and Lumi are free.");
    $("os").hidden = two; if (two) showPair();
    view(two ? ["pair", "own"] : ["own"], two ? $("pj") : $("oj"));
    put(SS, KEY, path(two ? "pair" : "own")); try { history.replaceState(null, "", path(two ? "pair" : "own")); } catch (e) { /* in a frame */ }
    setTimeout(function () { ready("own"); if (two) ready("pair"); }, fresh ? 700 : 100);
  }

  /* ---------- the pictures ---------- */
  function load(s) { return new Promise(function (y, n) { var i = new Image(); i.onload = function () { y(i); }; i.onerror = n; i.src = s; }); }
  function lines(g, s, w) { /* as few lines as possible, then as even as possible */
    var W = s.split(" "), best = null, n;
    function cut(from, left) { if (left === 1) { var l = W.slice(from).join(" "), m = g.measureText(l).width; return m <= w ? [(w - m) * (w - m), [l]] : null; }
      var b = null; for (var i = from + 1; i <= W.length - left + 1; i++) { var h = W.slice(from, i).join(" "), q = g.measureText(h).width; if (q > w) break; var r = cut(i, left - 1), v = r && r[0] + (w - q) * (w - q); if (r && (!b || v < b[0])) b = [v, [h].concat(r[1])]; } return b; }
    for (n = 1; n < 5 && !best; n++) best = cut(0, n);
    return best && best[1];
  }
  function rr(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
  function font(g, f, z) { g.font = f === "Ds" ? "italic 400 " + z + "px Ds,Georgia,serif" : f + " " + z + "px Br,sans-serif"; if ("letterSpacing" in g) g.letterSpacing = (f === "Ds" ? -.015 : f === "800" ? -.045 : -.015) * z + "px"; }
  function disc(g, x, y, r, c) { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
  function hill(g, H, y, c, x0, x1) { g.save(); g.beginPath(); g.rect(x0, 0, x1 - x0, H); g.clip(); g.fillStyle = c; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(300, y - 90, 740, y + 70, 1080, y - 20); g.lineTo(1080, H); g.lineTo(0, H); g.fill(); g.restore(); }
  function put3d(g, i, key, x, bottom, H, body, flip) { var m = D.m[key], w = Math.min(body / m[2], H * m[0]), h = w / m[0]; g.save(); g.translate(x, bottom - h); if (flip) g.scale(-1, 1); g.drawImage(i, -m[1] * w, 0, w, h); g.restore(); }
  function draw(k, sq) {
    var t = texts(k), two = k === "pair", p = two ? t[3] : [me, me], H = sq ? 1080 : 1920;
    return Promise.all([load(src(p[0], "a")), load(src(p[1], two && p[0] === p[1] ? "b" : "a")), d.fonts ? d.fonts.load("800 90px Br") : 0, d.fonts ? d.fonts.load("italic 90px Ds") : 0]).then(function (a) {
      var c = d.createElement("canvas"), g, a0 = C[p[0]], a1 = C[p[1]], z, l1, l2, x = 62, w = 956, pad = 58, foot = 118, lead = sq ? 64 : 76, ac = two ? "#5A3FB5" : a0[3];
      c.width = 1080; c.height = H; g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.textBaseline = "alphabetic";
      for (var most = 2; most < 6; most++) { /* big letters first, but a shorter joke on fewer lines beats a bigger one */
        for (z = sq ? 92 : 118; z >= (most === 2 && !sq ? 84 : most < 5 ? sq ? 78 : 98 : 50); z -= 2) { font(g, "800", z); l1 = lines(g, t[1][0], w - pad * 2); font(g, "Ds", z * 1.02); l2 = lines(g, t[1][1], w - pad * 2); if (l1 && l2 && l1.length + l2.length <= most) { most = 9; break; } }
      }
      var th = z * .98 * l1.length + z * 1.05 * l2.length + 16, ch = lead + th + foot + 34, by = sq ? 1006 : 1600, cy = by - ch, ground = sq ? 930 : 1500, mid = cy - (sq ? 190 : 250);
      /* ground: one color, or the two of them side by side */
      g.fillStyle = a0[0]; g.fillRect(0, 0, 1080, H);
      if (two && p[0] !== p[1]) { g.fillStyle = a1[0]; g.fillRect(540, 0, 540, H); g.save(); g.beginPath(); g.rect(0, 0, 540, H); g.clip(); disc(g, 540, mid, sq ? 470 : 640, a0[1]); g.restore(); g.save(); g.beginPath(); g.rect(540, 0, 540, H); g.clip(); disc(g, 540, mid, sq ? 470 : 640, a1[1]); g.restore(); hill(g, H, ground, a0[2], 0, 540); hill(g, H, ground, a1[2], 540, 1080); }
      else { disc(g, 540, mid, sq ? 470 : 640, a0[1]); hill(g, H, ground, a0[2], 0, 1080); }
      /* who */
      var label = t[2], lz = sq ? 50 : 66, ly = sq ? 44 : 262; font(g, "800", lz); var lw = g.measureText(label).width + lz * 1.3, lh = lz * 1.62; g.textAlign = "center";
      var room = cy - ly - lh - (sq ? 2 : 34), over = sq ? 80 : 130;
      var second = p[1] + (two && p[0] === p[1] ? "-b" : "-a");
      if (two) { put3d(g, a[0], p[0] + "-a", 278, cy + over, room + over, sq ? 410 : 490); put3d(g, a[1], second, 802, cy + over, room + over, sq ? 410 : 490, true); } else put3d(g, a[0], me + "-a", 540, cy + over, room + over, sq ? 560 : 800);
      rr(g, 540 - lw / 2, ly, lw, lh, lh / 2); g.fillStyle = INK; g.fill(); g.fillStyle = CREAM; g.fillText(label, 540, ly + lh / 2 + lz * .33);
      /* the card */
      g.save(); g.translate(540, cy + ch / 2); g.rotate(-.021); g.translate(-540, -cy - ch / 2);
      g.shadowColor = "rgba(34,19,79,.34)"; g.shadowBlur = 64; g.shadowOffsetY = 30; rr(g, x, cy, w, ch, 46); g.fillStyle = "#FFFEFA"; g.fill(); g.shadowColor = "transparent";
      g.textAlign = "left"; var y = cy + lead; font(g, "800", z); g.fillStyle = INK; l1.forEach(function (s) { y += z * (s === l1[0] ? .76 : .98); g.fillText(s, x + pad, y); });
      font(g, "Ds", z * 1.02); g.fillStyle = ac; y += 16; l2.forEach(function (s) { y += z * 1.05; g.fillText(s, x + pad, y); });
      var fy = cy + ch - 56; font(g, "600", 35); g.fillStyle = "#5A4E79"; g.fillText(two ? "And you two?" : "Which one are you?", x + pad, fy); g.textAlign = "right"; font(g, "800", 43); g.fillStyle = ac; g.fillText("tanetto.app/who", x + w - pad, fy); g.restore();
      var url = c.toDataURL("image/jpeg", .92), bin = atob(url.slice(23)), u8 = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
      return { url: url, file: window.File ? new File([u8], "tanetto-" + (two ? p.join("-") : me) + (sq ? "" : "-story") + ".jpg", { type: "image/jpeg" }) : null };
    });
  }
  function ready(k) { return pics[k] || (pics[k] = Promise.all([draw(k, 0), draw(k, 1)]).then(function (a) { pics[k].v = a; return a; }, function () { delete pics[k]; })); }

  /* ---------- share: the phone's own sheet; if it is not allowed here, copy; if that is not allowed either, show the words ---------- */
  function can(f) { try { return !!(f && navigator.share && navigator.canShare && navigator.canShare({ files: [f] })); } catch (e) { return false; } }
  function told(r, s) { var o = r.nextElementSibling; o.textContent = ""; setTimeout(function () { o.textContent = s; }, 30); }
  function open(g) { if (!g.open) { if (g.showModal) g.showModal(); else g.setAttribute("open", ""); } }
  function copy(s, r, msg) {
    function old() { var a = d.createElement("textarea"), y = false, from = d.activeElement; a.value = s; a.readOnly = true; a.style.cssText = "position:fixed;top:0;opacity:0"; B.appendChild(a); a.select(); try { y = d.execCommand("copy"); } catch (e) { y = false; } a.remove(); if (from) from.focus({ preventScroll: true }); if (y) told(r, msg); else { $("lx").value = s; open($("lnk")); $("lx").focus(); $("lx").select(); } }
    if (navigator.clipboard) navigator.clipboard.writeText(s).then(function () { told(r, msg); }, old); else old();
  }
  function send(k, r) { /* words and link only: a picture attached would turn the message into a photo, without the tappable preview */
    var s = texts(k)[0] + "\n" + link(k);
    function plan() { count("who-copy"); copy(s, r, "Copied. Now paste it in their chat."); }
    if (!navigator.share) return plan();
    navigator.share({ text: s }).then(function () { count("who-share"); }, function (e) { if (!e || e.name !== "AbortError") plan(); });
  }
  function picture(k, sq) {
    shot = [k, sq]; ready(k).then(function (v) {
      if (!v) return; var g = $("dlg"), p = v[sq], w = texts(k); $("pic").src = p.url; $("pic").alt = w[2] + ". " + w[1][0] + " " + w[1][1]; $("psv").href = p.url; $("psv").download = p.file ? p.file.name : "tanetto.jpg"; $("psh").hidden = !can(p.file); $("psv").hidden = !navigator.share && matchMedia("(pointer:coarse)").matches; /* in-app browsers block downloads: press and hold works */
      [].forEach.call(g.querySelectorAll("[data-s]"), function (b) { b.setAttribute("aria-pressed", String(+b.getAttribute("data-s") === sq)); });
      if (!g.open) count("who-picture"); open(g);
    });
  }
  function shut(g) { if (g.close) g.close(); else g.removeAttribute("open"); }
  [].forEach.call(d.querySelectorAll(".act[data-k]"), function (r) {
    var k = r.getAttribute("data-k"); r.addEventListener("click", function (e) {
      var b = e.target.closest("button"), w = b && b.getAttribute("data-do"); if (w === "send") send(k, r); else if (w === "pic") picture(k, 0); else if (w === "copy") { count("who-link"); copy(link(k), r, "Link copied. Paste it in their chat."); } });
  });
  $("dlg").addEventListener("click", function (e) { var s = e.target.getAttribute("data-s"); if (s !== null) picture(shot[0], +s); else if (e.target === $("dlg") || e.target === $("pcl")) shut($("dlg")); });
  $("lnk").addEventListener("click", function (e) { if (e.target === $("lnk") || e.target === $("lcl")) shut($("lnk")); });
  $("psh").addEventListener("click", function () { var v = pics[shot[0]].v[shot[1]]; navigator.share({ files: [v.file] }).then(function () { count("who-share"); }, function () { /* closed, or not allowed: the picture is still there to save */ }); });
  $("psv").addEventListener("click", function () { count("who-save"); });

  /* ---------- start: where the link comes from ---------- */
  function begin() { picks = []; view(["quiz"]); ask(0, ""); }
  $("start").addEventListener("click", begin); $("mine").addEventListener("click", begin); $("again").addEventListener("click", begin);
  $("known").addEventListener("click", function () { if (friend) count("who-pair"); show(true); });
  $("back").addEventListener("click", function () { clearTimeout(lock); turn++; if (step) ask(step - 1, null); else if (pairLink && !me) view(["pair"], $("pj")); else { color(sender); view(["intro"], $("h1")); } });
  $("card").addEventListener("click", function () { if (lock && Date.now() - since > 350) next(); });
  d.addEventListener("keydown", function (e) { if (B.classList.contains("quiz") && /^[1-4]$/.test(e.key) && !e.ctrlKey && !e.metaKey && !e.altKey) $("ans").children[e.key - 1].click(); });
  var bits = location.hash.slice(1).toLowerCase().split("+").filter(ok), sender = B.getAttribute("data-f") || bits.shift() || null, other = bits[0] || null, pairLink = !!(sender && other), had = get(L, KEY);
  if (!ok(had)) had = null;
  friend = sender;
  if (had && get(SS, KEY) === (B.getAttribute("data-f") ? "who-" + sender + (other ? "#" + other : "") : "-")) { me = had; friend = other; show(false); } /* same tab, page loaded again: the result is still there */
  else if (pairLink) {
    count("who-from-friend");
    if (had && (had === other || had === sender)) { me = had; friend = had === sender ? other : sender; show(false); } /* the answer to your own link */
    else { color(sender); showPair(); view(["pair"]); }
  } else {
    if (sender) { count("who-from-friend"); color(sender); }
    if (had) { me = had; $("known").hidden = false; $("known").textContent = sender ? "Still the " + cap(had) + "? See the two of you" : "Still the " + cap(had) + "? See your result"; }
  }
  /* inside another site's frame the store and our other pages open in a new tab, as in site/where.js */
  var out = true; try { out = window.top !== window.self; } catch (e) { /* another site: yes, a frame */ }
  if (out) d.querySelectorAll("a[href]").forEach(function (a) { if (a.getAttribute("href").charAt(0) !== "#" && a.id !== "psv") { a.target = "_blank"; a.rel = "noopener"; } });
  addEventListener("resize", function () { ["ph", "oh"].forEach(function (i) { var h = $(i); if (h.who && h.clientWidth) { stand(h, h.who); [].forEach.call(h.children, function (x) { x.classList.remove("up"); }); } }); });
  addEventListener("hashchange", function () { location.reload(); });
})();
