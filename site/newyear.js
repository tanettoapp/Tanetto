/* A resolution that holds: builds a small card from the list in the page, to copy, share or print. Nothing is stored or sent. */
(function () {
  var d = document, box = d.getElementById("maker"), card = d.getElementById("card"), st = box.querySelector("[role=status]"), say = d.getElementById("ny-say");
  var btns = box.querySelectorAll(".ny-goals button"), when = box.querySelector(".ny-when div"), dd = card.querySelectorAll("dd"), timer;
  var goals = [].map.call(d.querySelectorAll("#all details"), function (g) {
    var t = g.querySelectorAll("dd");
    return { name: g.querySelector("summary span").textContent, normal: t[0].textContent, tiny: t[1].textContent,
      moments: [].map.call(t[2].querySelectorAll("li"), function (l) { return l.textContent; }) };
  });
  function quiet() { clearTimeout(timer); st.textContent = ""; }
  function setWhen(label) {
    dd[2].textContent = label.textContent; quiet();
    [].forEach.call(when.children, function (l) { l.className = l === label ? "on" : ""; });
  }
  function show(n) {
    var g = goals[n];
    [].forEach.call(btns, function (b, i) { b.setAttribute("aria-pressed", String(i === n)); });
    card.querySelector("h3").textContent = g.name; dd[0].textContent = g.normal; dd[1].textContent = g.tiny;
    when.textContent = "";
    g.moments.forEach(function (m, i) {
      var l = d.createElement("label"), r = d.createElement("input"), s = d.createElement("span");
      r.type = "radio"; r.name = "moment"; r.checked = !i; r.autocomplete = "off"; s.textContent = m;
      r.addEventListener("change", function () { setWhen(l); });
      l.appendChild(r); l.appendChild(s); when.appendChild(l);
    });
    setWhen(when.firstChild);
  }
  function text() {
    var dt = card.querySelectorAll("dt"), out = [card.querySelector(".ny-k").textContent + ": " + card.querySelector("h3").textContent];
    [].forEach.call(dt, function (t, i) { out.push(t.textContent + ": " + dd[i].textContent); });
    return out.join("\n");
  }
  function url() { return d.querySelector("link[rel=canonical]").href; }
  function done() { quiet(); timer = setTimeout(function () { st.textContent = st.getAttribute("data-ok"); }, 30); }
  function old(s) { /* browsers without the clipboard API, or with it refused */
    var a = d.createElement("textarea"), ok = false, from = d.activeElement;
    a.value = s; a.setAttribute("readonly", ""); a.style.position = "fixed"; a.style.opacity = "0"; d.body.appendChild(a); a.select();
    try { ok = d.execCommand("copy"); } catch (e) { ok = false; }
    d.body.removeChild(a); if (from) from.focus();
    if (ok) done(); else window.prompt("", s);
  }
  [].forEach.call(btns, function (b, i) {
    b.addEventListener("click", function () { show(i); say.textContent = text(); });
  });
  d.getElementById("ny-copy").addEventListener("click", function () {
    var s = text() + "\n" + url();
    if (navigator.clipboard) navigator.clipboard.writeText(s).then(done, function () { old(s); });
    else old(s);
  });
  var sh = d.getElementById("ny-share");
  if (navigator.share) sh.addEventListener("click", function () { navigator.share({ text: text(), url: url() }).catch(function () { /* closed */ }); });
  else sh.hidden = true; /* without a share sheet, "Copy" does the same job */
  d.getElementById("ny-print").addEventListener("click", function () { window.print(); });
  show(0); box.hidden = false; d.body.classList.add("ny-on");
})();
