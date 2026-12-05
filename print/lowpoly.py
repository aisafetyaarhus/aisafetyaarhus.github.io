# Low-poly art in the style of the AI Safety Aarhus dolphin: Delaunay triangles, mint to blue, thin dark seams.
import math, random, colorsys, sys
from pathlib import Path
import numpy as np
from scipy.spatial import Delaunay
from matplotlib.path import Path as MPath

DEEP = "#0B1720"
MINT, BLUE = (0xa6, 0xdf, 0xc8), (0xad, 0xd3, 0xf2)

def mix(t, j):
    r, g, b = [(MINT[k] + (BLUE[k] - MINT[k]) * t) / 255 for k in range(3)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    l = max(0, min(1, l * (1 + j)))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))

def circle(cx, cy, r, n=14):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]

def mesh(poly, step, x0, x1, rng, sw):
    """Triangulate one polygon and return SVG polygons plus seam lines."""
    poly = [tuple(p) for p in poly]
    pts = []
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / step))
        pts += [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n)]
    path = MPath(poly)
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    area_pts = int((max(xs) - min(xs)) * (max(ys) - min(ys)) / (step * step) * 0.9)
    for _ in range(area_pts):
        p = (rng.uniform(min(xs), max(xs)), rng.uniform(min(ys), max(ys)))
        if path.contains_point(p, radius=-step * 0.35):
            pts.append(p)
    P = np.array(pts)
    tri = Delaunay(P)
    out, seams = [], set()
    for a, b, c in tri.simplices:
        cx, cy = P[[a, b, c]].mean(axis=0)
        if not path.contains_point((cx, cy)):
            continue
        t = (cx - x0) / (x1 - x0)
        col = mix(max(0, min(1, t)), rng.uniform(-0.09, 0.07))
        pts_s = " ".join(f"{P[i][0]:.1f},{P[i][1]:.1f}" for i in (a, b, c))
        out.append(f'<polygon points="{pts_s}" fill="{col}" stroke="{col}" stroke-width="{sw*0.8:.2f}" stroke-linejoin="round"/>')
        for u, v in ((a, b), (b, c), (c, a)):
            seams.add((min(u, v), max(u, v)))
    lines = [f'<line x1="{P[u][0]:.1f}" y1="{P[u][1]:.1f}" x2="{P[v][0]:.1f}" y2="{P[v][1]:.1f}"/>' for u, v in seams]
    return out, lines

def render(shapes, step, x0, x1, sw, seed):
    rng = random.Random(seed)
    polys, lines = [], []
    for s in shapes:
        xs, ys = [q[0] for q in s], [q[1] for q in s]
        local = max(step * 0.55, min(step, (max(xs) - min(xs)) / 5, (max(ys) - min(ys)) / 5))
        a, b = mesh(s, local, x0, x1, rng, sw)
        polys += a; lines += b
    return "\n".join(polys) + f'\n<g stroke="{DEEP}" stroke-width="{sw}" opacity=".45">' + "\n".join(lines) + "</g>"

# ---------- Aarhus skyline, west to east ----------
def skyline():
    G = 250  # ground line
    aros = [(70, G), (70, 150), (330, 150), (330, G)]
    radhus = [(410, G), (410, 182), (535, 182), (535, 60), (578, 60), (578, 182), (610, 182), (610, G)]
    dom_nave = [(700, G), (700, 168), (800, 140), (905, 168), (905, G)]
    dom_tower = [(655, G), (655, 112), (668, 100), (680, 22), (692, 100), (705, 112), (705, G)]
    dokk1 = [(985, G), (985, 212), (960, 206), (975, 196), (1005, 196), (1005, 178), (1160, 178), (1160, 196), (1190, 196), (1205, 206), (1180, 212), (1180, G)]
    iceberg = [(1245, G), (1262, 150), (1298, 196), (1330, 104), (1366, 182), (1394, 126), (1440, G)]
    light = [(1490, G), (1490, 40), (1512, 18), (1530, 30), (1530, G)]
    shapes = [aros, radhus, dom_nave, dom_tower, dokk1, iceberg, light]
    body = render(shapes, 30, 60, 1540, 0.9, 11)
    # low blocks of the city behind the landmarks, in a muted tone so the landmarks lead
    back = []
    rngb = random.Random(21)
    x = 0
    while x < 1600:
        w = rngb.randint(40, 90); h = rngb.randint(18, 60)
        back.append(f'<rect x="{x}" y="{G-h}" width="{w-4}" height="{h}" fill="#183740"/>')
        x += w
    body = "".join(back) + body
    extra = []
    # ARoS: Your rainbow panorama, a ring on slim posts over the roof
    cx, cy, rx, ry = 200, 132, 112, 16
    for k in range(0, 112, 16):
        extra.append(f'<line x1="{cx-rx+k*2:.0f}" y1="150" x2="{cx-rx+k*2:.0f}" y2="{cy+4}" stroke="#a6dfc8" stroke-width="2" opacity=".7"/>')
    rainbow = ["#f28b82", "#f6b26b", "#ffe08a", "#a6dfc8", "#9fc5f8", "#c4a7e7"]
    for i, col in enumerate(rainbow):
        a0, a1 = i * 60, (i + 1) * 60
        p0 = (cx + rx * math.cos(math.radians(a0)), cy + ry * math.sin(math.radians(a0)))
        p1 = (cx + rx * math.cos(math.radians(a1)), cy + ry * math.sin(math.radians(a1)))
        extra.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{rx},{ry} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="9"/>')
    # City hall: open frame at the top of the tower and the clock
    for y in (66, 76):
        extra.append(f'<line x1="537" y1="{y}" x2="576" y2="{y}" stroke="{DEEP}" stroke-width="2.2" opacity=".7"/>')
    for x in (546, 556, 567):
        extra.append(f'<line x1="{x}" y1="62" x2="{x}" y2="84" stroke="{DEEP}" stroke-width="2.2" opacity=".7"/>')
    extra.append(f'<circle cx="556.5" cy="100" r="9" fill="none" stroke="{DEEP}" stroke-width="2.2" opacity=".7"/>')
    # Iceberg: the blue glass stripes
    for x0, y0, x1, y1 in ((1270, 175, 1282, 245), (1318, 150, 1330, 245), (1378, 170, 1388, 245)):
        extra.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#4a8fd0" stroke-width="5" opacity=".55"/>')
    city = body + "\n" + "\n".join(extra)
    water = [f'<line x1="0" y1="{G}" x2="1600" y2="{G}" stroke="#5fd3d6" stroke-width="2" opacity=".8"/>',
             f'<g transform="translate(0 {2*G}) scale(1 -1)" opacity=".12">{city}</g>']
    rng = random.Random(3)
    for row in range(4):
        y = G + 12 + row * 13
        for x in range(10 + row * 7, 1600, 34 - row * 3):
            water.append(f'<circle cx="{x}" cy="{y}" r="{1.6+row*.5:.1f}" fill="#7ee6e6" opacity="{.25+row*.12:.2f}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 310" preserveAspectRatio="xMidYMax slice"><defs><clipPath id="c"><rect width="1600" height="310"/></clipPath></defs><g clip-path="url(#c)">{city}\n' + "\n".join(water) + "</g></svg>"

# ---------- Icons for the three reasons ----------
def icon(shapes, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{render(shapes, 17, 0, 100, 0.5, 5)}{extra}</svg>'

def talk():
    big = [(8, 14), (64, 14), (70, 20), (70, 50), (64, 56), (30, 56), (18, 68), (20, 56), (8, 56), (2, 50), (2, 20)]
    small = [(76, 38), (92, 38), (98, 44), (98, 70), (92, 76), (88, 76), (90, 90), (76, 76), (52, 76), (46, 70), (46, 62), (70, 62), (76, 56)]
    dots = "".join(f'<circle cx="{x}" cy="35" r="4" fill="{DEEP}"/>' for x in (22, 36, 50))
    return icon([big, small], dots)

def build():
    teeth, pts = 8, []
    for i in range(teeth * 2):
        a0 = 2 * math.pi * i / (teeth * 2)
        r = 44 if i % 2 == 0 else 34
        for d in (-0.14, 0.14):
            pts.append((50 + r * math.cos(a0 + d), 50 + r * math.sin(a0 + d)))
    return icon([pts], f'<circle cx="50" cy="50" r="13" fill="{DEEP}"/>')

def people():
    shapes = []
    for cx, cy, s in ((24, 44, .8), (76, 44, .8), (50, 36, 1)):
        shapes.append(circle(cx, cy - 2, 11 * s))
        w, top = 21 * s, cy + 13 * s
        arc = [(cx - w * math.cos(math.pi * k / 8), top + 16 * s - 16 * s * math.sin(math.pi * k / 8)) for k in range(9)]
        shapes.append([(cx - w, 96)] + arc + [(cx + w, 96)])
    return icon(shapes)

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
(out / "skyline-aarhus.svg").write_text(skyline(), encoding="utf-8")
(out / "icon-talk.svg").write_text(talk(), encoding="utf-8")
(out / "icon-build.svg").write_text(build(), encoding="utf-8")
(out / "icon-people.svg").write_text(people(), encoding="utf-8")
print("ok")
