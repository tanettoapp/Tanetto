"""Draws the world outline of /where once (site/… is not touched): python3 _site_src/where_map.py <land-110m.json of world-atlas>
Natural Earth, public domain. Writes _site_src/where_land.txt, an SVG path in the same flat projection used by site/where.js:
x = (lon + 170) * 2, y = (84 - lat) * 2.4, so 720 x 374 (from 84 N to 72 S; the map starts at 170 W to keep Siberia in one piece)."""
import json, os, sys
t = json.load(open(sys.argv[1])); (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
arcs = []
for a in t["arcs"]:
    x = y = 0; o = []
    for dx, dy in a:
        x += dx; y += dy; o.append((x * sx + tx, y * sy + ty))
    arcs.append(o)
def ring(r):
    o = []
    for i in r:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]; o += a[1:] if o else a
    return o
def simp(p, tol):
    if len(p) < 3: return p
    (x1, y1), (x2, y2) = p[0], p[-1]; L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; m, k = 0, 0
    for i in range(1, len(p) - 1):
        x, y = p[i]; d = abs((x2 - x1) * (y1 - y) - (x1 - x) * (y2 - y1)) / L if L else ((x - x1) ** 2 + (y - y1) ** 2) ** .5
        if d > m: m, k = d, i
    return simp(p[:k + 1], tol)[:-1] + simp(p[k:], tol) if m > tol else [p[0], p[-1]]
polys = []
for g in t["objects"]["land"]["geometries"]: polys += [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]
out = []
for po in polys:
    r = ring(po[0]); shifts = [0]
    if any(abs(a[0] - b[0]) > 300 for a, b in zip(r, r[1:])) and r[0][1] > -60: r = [(x + 360 if x < -100 else x, y) for x, y in r]
    if max(x for x, _ in r) < -168: shifts = [360]
    if min(x for x, _ in r) < -179 and max(x for x, _ in r) > 179: shifts = [0, 360]
    for s in shifts:
        q = [((x + s + 170) * 2, (84 - y) * 2.4) for x, y in r]
        h = len(q) // 2; q = simp(q[:h + 1], .7)[:-1] + simp(q[h:], .7)
        if len(q) < 5: continue
        d, px, py = "", None, None
        for x, y in q:
            X, Y = round(x), round(min(y, 380))
            if px is None: d = f"M{X} {Y}l"
            elif (X, Y) != (px, py): d += f"{' ' if d[-1] != 'l' and X >= px else ''}{X - px}{' ' if Y >= py else ''}{Y - py}"
            px, py = X, Y
        if not d.endswith("l"): out.append(d + "z")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "where_land.txt"), "w").write("".join(out)); print(len("".join(out)), len(out))
