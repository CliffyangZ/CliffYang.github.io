#!/usr/bin/env python3
"""Draw a pixel-art cover (96x48 grid) and save it as an SVG.

  python3 tools/pixel_cover.py my-cover        -> assets/covers/my-cover.svg

Edit scene() below. Helpers: c.r(x,y,w,h,color) filled rect, c.box(...) outline,
c.line(x0,y0,x1,y1,color,dash=0), c.disc(cx,cy,radius,color), c.p(x,y,color).
Tips: keep the key subject inside the middle 96x34 rows (cards crop the bottom),
use 4-6 colours, and add a cyan/yellow "detection box" for an AI feel.
"""
import sys, pathlib
W, H = 96, 48

class C:
    def __init__(s, bg): s.g = [[bg] * W for _ in range(H)]
    def p(s, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < W and 0 <= y < H: s.g[y][x] = c
    def r(s, x, y, w, h, c):
        for j in range(h):
            for i in range(w): s.p(x + i, y + j, c)
    def box(s, x, y, w, h, c):
        for i in range(w): s.p(x + i, y, c); s.p(x + i, y + h - 1, c)
        for j in range(h): s.p(x, y + j, c); s.p(x + w - 1, y + j, c)
    def line(s, x0, y0, x1, y1, c, dash=0):
        dx, dy = abs(x1 - x0), abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; e = dx - dy; n = 0
        while True:
            if not dash or (n // dash) % 2 == 0: s.p(x0, y0, c)
            if (x0, y0) == (x1, y1): break
            e2 = 2 * e
            if e2 > -dy: e -= dy; x0 += sx
            if e2 < dx: e += dx; y0 += sy
            n += 1
    def disc(s, cx, cy, rad, c):
        for y in range(H):
            for x in range(W):
                if (x - cx) ** 2 + (y - cy) ** 2 <= rad * rad + 0.5: s.p(x, y, c)
    def save(s, path):
        out = []
        for y in range(H):
            x = 0
            while x < W:
                c = s.g[y][x]; x2 = x
                while x2 + 1 < W and s.g[y][x2 + 1] == c: x2 += 1
                out.append(f'<rect x="{x}" y="{y}" width="{x2 - x + 1}" height="1" fill="{c}"/>')
                x = x2 + 1
        pathlib.Path(path).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" shape-rendering="crispEdges" '
            f'preserveAspectRatio="xMidYMid slice">' + ''.join(out) + '</svg>')

def scene():
    c = C('#141b3a')                       # background
    c.r(0, 38, W, 10, '#2a2f5a')            # ground
    c.disc(30, 22, 8, '#ffd23f')            # a round subject
    c.box(18, 10, 24, 24, '#3ee6ff')        # detection box
    c.r(60, 14, 20, 14, '#3b9ad9')          # a rectangle
    return c

if __name__ == '__main__':
    name = sys.argv[1] if len(sys.argv) > 1 else 'new-cover'
    out = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'covers' / f'{name}.svg'
    scene().save(out); print('wrote', out)
