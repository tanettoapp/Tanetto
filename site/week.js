/* "7 days, 7 small steps": keeps the ticks on this device only (localStorage, one key for all languages; the page also works without it). */
(function () {
  var d = document, K = "tanetto-7-steps", b = [], end = d.getElementById("wk-done"), again = d.getElementById("wk-again"), s = "";
  try { s = localStorage.getItem(K) || ""; } catch (e) { /* storage off: ticks last until the page closes */ }
  function n() { return b.filter(function (x) { return x.checked; }).length; }
  function show() { var c = n(); end.textContent = c === 7 ? end.getAttribute("data-t") : ""; again.hidden = c === 0; }
  function save() {
    try {
      if (n()) localStorage.setItem(K, b.map(function (x) { return x.checked ? "1" : "0"; }).join(""));
      else localStorage.removeItem(K);
    } catch (e) { /* nothing */ }
    show();
  }
  for (var i = 1; i <= 7; i++) { var x = d.getElementById("w" + i); x.checked = s.charAt(i - 1) === "1"; x.addEventListener("change", save); b.push(x); }
  again.addEventListener("click", function () { b.forEach(function (x) { x.checked = false; }); save(); b[0].focus(); });
  show();
})();
