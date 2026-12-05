# Builds the "leaping dolphin over a network sea" logo scene from the real logo polygons.
import math, random, re, sys
from pathlib import Path
random.seed(7)
HERE = Path(__file__).resolve().parent
src = (HERE.parent / "assets" / "symbol-dark.svg").read_text(encoding="utf-8")
inner = re.sub(r"^.*?<defs></defs>", "", src, flags=re.S).replace("</svg>", "")
W, H = 1600, 900
BG = "#0B1720"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
       '<defs><radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#7fe0d0" stop-opacity=".35"/><stop offset="1" stop-color="#7fe0d0" stop-opacity="0"/></radialGradient>'
       '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd3d6" stop-opacity=".15"/><stop offset="1" stop-color="#5fd3d6" stop-opacity=".9"/></linearGradient></defs>',
       f'<rect width="{W}" height="{H}" fill="{BG}"/>']
# stars
for _ in range(140):
    x, y = random.uniform(0, W), random.uniform(0, H*0.62)
    r = random.choice([1.2, 1.6, 2.0, 2.6])
    out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#8fd9e0" opacity="{random.uniform(.25,.7):.2f}"/>')
# perspective node sea
horizon, rows, cols = 600, 11, 25
def pt(i, j):
    t = i/(rows-1)                    # 0 at horizon, 1 at bottom
    y = horizon + (H-horizon+60)*t**1.6
    spread = 0.55 + 1.9*t
    x = W/2 + (j-(cols-1)/2)*(W/(cols-1))*spread
    y += 10*(0.3+t)*math.sin(j*0.7 + i*1.3)   # gentle waves
    return x, y
P = [[pt(i, j) for j in range(cols)] for i in range(rows)]
lines = []
for i in range(rows):
    for j in range(cols):
        x, y = P[i][j]
        a = 0.18 + 0.6*i/(rows-1)
        if j+1 < cols: lines.append((x, y, *P[i][j+1], a))
        if i+1 < rows: lines.append((x, y, *P[i+1][j], a))
        if i+1 < rows and j+1 < cols and (i+j) % 2 == 0: lines.append((x, y, *P[i+1][j+1], a*0.7))
for x1, y1, x2, y2, a in lines:
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4fc6cf" stroke-width="1.4" opacity="{a:.2f}"/>')
for i in range(rows):
    for j in range(cols):
        x, y = P[i][j]; t = i/(rows-1)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2+4*t:.1f}" fill="#7ee6e6" opacity="{0.35+0.6*t:.2f}"/>')
# splash glow where the tail leaves the water
out.append('<ellipse cx="585" cy="645" rx="260" ry="70" fill="url(#glow)"/>')
# the logo dolphin, turned so it leaps up and to the right
out.append('<g transform="translate(520 655) rotate(-36) scale(5.4) translate(0 -38)">' + inner + '</g>')
out.append('</svg>')
(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "assets" / "logo-leap.svg").write_text("\n".join(out), encoding="utf-8")
