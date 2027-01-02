/* Tanetto 404: /it/ (with the slash) and the old /<language>.html go to the language page; /app goes to /app/; /who-Cat and /who/ to the quiz. */
(function () {
  var p = location.pathname.toLowerCase(), tail = location.search + location.hash;
  var m = /^\/(en|it|de|es|fr|pt|ja|ko|zh-hans|zh-hant|ru|pl|nl|tr)(\/|\/index\.html)$/.exec(p);
  if (m) { location.replace("/" + m[1] + tail); return; }
  var w = /^\/who(?:-([a-z]*))?(?:\.html)?\/?$/.exec(p); /* the quiz: capitals, a slash at the end or an animal that does not exist */
  if (w) { location.replace("/who" + (/^(sprout|otter|firefly|cat|fox|penguin|dragon)$/.test(w[1]) ? "-" + w[1] : "") + tail); return; }
  if (/^\/(app|tanetto)(\/.*)?$/.test(p) && !/^\/app\//.test(p)) location.replace("/app/" + tail);
})();
