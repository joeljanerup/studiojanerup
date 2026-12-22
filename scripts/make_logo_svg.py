"""Vektoriserar logotypen (JPG) till en transparent SVG.

Kör: python scripts/make_logo_svg.py <in.jpg> <ut.svg> [färg]
Kräver: pip install potracer pillow numpy
"""
import sys
import numpy as np
import potrace
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
color = sys.argv[3] if len(sys.argv) > 3 else "#443B34"

img = Image.open(src).convert("L")
a = np.array(img)
bitmap = potrace.Bitmap(a >= 140)  # potracer fyller de falska pixlarna, så vi inverterar för att få de mörka formerna
path = bitmap.trace(turdsize=12, alphamax=1.1, opttolerance=0.4)

parts = []
for curve in path:
    s = curve.start_point
    d = [f"M{s.x:.1f},{s.y:.1f}"]
    for seg in curve.segments:
        if seg.is_corner:
            d.append(f"L{seg.c.x:.1f},{seg.c.y:.1f}L{seg.end_point.x:.1f},{seg.end_point.y:.1f}")
        else:
            d.append(
                f"C{seg.c1.x:.1f},{seg.c1.y:.1f} {seg.c2.x:.1f},{seg.c2.y:.1f} "
                f"{seg.end_point.x:.1f},{seg.end_point.y:.1f}"
            )
    d.append("z")
    parts.append("".join(d))

# Beskär till innehållet med lite marginal
ys, xs = np.where(a < 140)
m = 20
x0, x1 = max(xs.min() - m, 0), xs.max() + m
y0, y1 = max(ys.min() - m, 0), ys.max() + m
w, h = x1 - x0, y1 - y0

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}" '
    f'role="img" aria-label="Studio Janerup">'
    f'<path fill="{color}" fill-rule="evenodd" d="{"".join(parts)}"/></svg>'
)
open(dst, "w", encoding="utf-8").write(svg)
print(f"{dst}: {len(svg) // 1024} KB, viewBox {x0} {y0} {w} {h}")
