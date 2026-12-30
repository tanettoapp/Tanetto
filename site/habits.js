/* Tiny habit ideas: suggests three ideas from the list in the page, from three different groups when none is kept. Nothing is stored or sent. */
(function () {
  var d = document, box = d.getElementById("pick"), ul = box.querySelector("ul"), st = box.querySelector("[role=status]"), say = d.getElementById("hb-say"), sh = d.getElementById("hb-share");
  var groups = [].map.call(d.querySelectorAll("#all ul"), function (u) { return [].map.call(u.children, function (l) { return l.textContent; }); });
  var three = [], seen = {};
  function pick(avoid) { /* an idea from a group that is not shown yet, if possible one not seen before */
    var used = avoid.map(function (x) { return x.g; }), pool = [], fresh;
    groups.forEach(function (g, i) { if (used.indexOf(i) < 0) g.forEach(function (s) { pool.push({ g: i, s: s, keep: false }); }); });
    fresh = pool.filter(function (x) { return !seen[x.s]; });
    if (!fresh.length) { seen = {}; three.concat(avoid).forEach(function (x) { seen[x.s] = 1; }); fresh = pool.filter(function (x) { return !seen[x.s]; }); }
    var r = fresh[Math.floor(Math.random() * fresh.length)]; seen[r.s] = 1; return r;
  }
  function draw() {
    ul.textContent = "";
    three.forEach(function (x) {
      var li = d.createElement("li"), b = d.createElement("button"), s = d.createElement("span");
      b.type = "button"; b.setAttribute("aria-pressed", String(x.keep)); s.textContent = x.s; b.appendChild(s);
      b.insertAdjacentHTML("beforeend", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>');
      b.setAttribute("aria-label", x.s + ". " + ul.getAttribute("data-keep"));
      b.addEventListener("click", function () { x.keep = !x.keep; b.setAttribute("aria-pressed", String(x.keep)); more(); });
      li.appendChild(b); ul.appendChild(li);
    });
    more();
  }
  function more() { d.getElementById("hb-more").disabled = three.every(function (x) { return x.keep; }); st.textContent = ""; }
  function deal() {
    var next = three.length ? three.map(function (x) { return x.keep ? x : null; }) : [null, null, null];
    for (var i = 0; i < 3; i++) if (!next[i]) next[i] = pick(next.filter(Boolean));
    three = next; draw();
  }
  d.getElementById("hb-more").addEventListener("click", function () { deal(); say.textContent = three.map(function (x) { return x.s; }).join(". "); });
  sh.addEventListener("click", function () {
    var text = sh.getAttribute("data-t") + "\n" + three.map(function (x) { return "• " + x.s; }).join("\n"), url = d.querySelector("link[rel=canonical]").href;
    function ok() { st.textContent = sh.getAttribute("data-ok"); }
    if (navigator.share) navigator.share({ text: text, url: url }).catch(function () { /* closed */ });
    else if (navigator.clipboard) navigator.clipboard.writeText(text + "\n" + url).then(ok, function () { window.prompt("", text + "\n" + url); });
  });
  if (!navigator.share && !navigator.clipboard) sh.hidden = true;
  deal(); box.hidden = false;
})();
