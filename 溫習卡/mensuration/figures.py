# -*- coding: utf-8 -*-
"""Solid figures for the Mensuration revision cards (Math Gym brand).

All solids are drawn from explicit coordinates on a 340 x 224 canvas:
ink outlines, grey dashed hidden edges, wine dimension marks and Cambria italic
labels.  No gradients, no fills except small white knock-outs for top faces.

Lengths are labelled with the script ell U+2113 (Cambria italic), so the slant
height / edge length can never be confused with the digit 1.
"""
import math

W, H = 340, 224
SL = "\u2113"          # script small l


def f1(v):
    return "%.1f" % v


def line(p, q, cls="sol"):
    return f'<line x1="{f1(p[0])}" y1="{f1(p[1])}" x2="{f1(q[0])}" y2="{f1(q[1])}" class="{cls}"/>'


def poly(pts, cls="sol", fill="none", close=True):
    d = "M" + " L".join(f"{f1(x)},{f1(y)}" for x, y in pts) + (" Z" if close else "")
    return f'<path d="{d}" class="{cls}" style="fill:{fill}"/>'


def ell(cx, cy, rx, ry, cls="sol", fill="#FFFFFF"):
    return f'<ellipse cx="{f1(cx)}" cy="{f1(cy)}" rx="{f1(rx)}" ry="{f1(ry)}" class="{cls}" style="fill:{fill}"/>'


def arc(cx, cy, rx, ry, a0, a1, cls="sol", n=56):
    pts = []
    for i in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t)))
    return poly(pts, cls, close=False)


def txt(x, y, s, cls="lbl", anchor="start"):
    return f'<text x="{f1(x)}" y="{f1(y)}" class="{cls}" text-anchor="{anchor}">{s}</text>'


def dot(p, r=2.3, cls="pt"):
    return f'<circle cx="{f1(p[0])}" cy="{f1(p[1])}" r="{r}" class="{cls}"/>'


def tick(p, q, pos=0.5, half=4.2, cls="mk"):
    """Small equal-length tick across segment pq at fractional position pos."""
    mx = p[0] + (q[0] - p[0]) * pos
    my = p[1] + (q[1] - p[1]) * pos
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    return line((mx + nx * half, my + ny * half), (mx - nx * half, my - ny * half), cls)


def svg(body, vb):
    return (f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'preserveAspectRatio="xMidYMid meet"><g>{body}</g></svg>')


def side_label(p, q, off, dy=6, cls="dimlbl", s=SL):
    """Label just outside the segment pq: mid-point pushed along the right-hand
    normal (when pq runs bottom -> top) by off units, anchored at its start."""
    dx, dy_ = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy_)
    nx, ny = dy_ / L, -dx / L
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    return txt(mx + nx * off, my + ny * off + dy, s, cls)


# =====================================================================
# 01  prism  (right pentagonal prism standing on its base, base area A)
# =====================================================================
def fig_prism():
    cx = 168
    yb, yt = 170, 60
    rx, ry = 54, 17
    ang = [-90, -18, 54, 126, 198]
    base = [(cx + rx * math.cos(math.radians(t)), yb + ry * math.sin(math.radians(t))) for t in ang]
    top = [(x, y - (yb - yt)) for x, y in base]
    b = ""
    # hidden base edges (around the back vertex 0) and its hidden vertical edge
    b += line(base[0], base[1], "hid") + line(base[4], base[0], "hid")
    b += line(base[0], top[0], "hid")
    # visible base edges (front chain 1-2-3-4)
    for i in range(1, 4):
        b += line(base[i], base[i + 1], "sol")
    # visible vertical edges
    for i in (1, 2, 3, 4):
        b += line(base[i], top[i], "sol")
    # top pentagon
    b += poly(top, "sol", "#FFFFFF")
    # labels: base area A sits on the ground (base face); h beside the right edge
    b += txt(cx, yb + 9, "A", "lbl", "middle")
    b += txt(base[1][0] + 13, (yt + yb) / 2 + 4, "h", "dimlbl")
    return svg(b, "110 37 142 155")


# =====================================================================
# 02  cylinder
# =====================================================================
def fig_cylinder():
    cx, rx, ry = 164, 54, 15
    yt, yb = 74, 170
    b = ""
    b += arc(cx, yb, rx, ry, 180, 360, "hid")
    b += arc(cx, yb, rx, ry, 0, 180, "sol")
    b += line((cx - rx, yt), (cx - rx, yb), "sol")
    b += line((cx + rx, yt), (cx + rx, yb), "sol")
    b += ell(cx, yt, rx, ry, "sol", "#FFFFFF")
    # dimensions: h on the axis, r on the base (ground)
    b += line((cx, yt), (cx, yb), "dim")
    b += line((cx, yb), (cx + rx, yb), "dim")
    b += txt(cx - 11, (yt + yb) / 2 + 4, "h", "dimlbl", "end")
    b += txt(cx + rx + 9, yb + 5, "r", "dimlbl")
    return svg(b, "104 53 138 138")


# =====================================================================
# 03  pyramid (general: quadrilateral base, base area A)
# =====================================================================
def fig_pyramid():
    cx = 168
    V = (cx, 42)
    # base quadrilateral in perspective: front-left, front-right, back-right, back-left
    P1, P2, P3, P4 = (cx - 56, 174), (cx + 48, 178), (cx + 40, 148), (cx - 28, 140)
    G = (cx + 1, 160)
    b = ""
    b += line(P3, P4, "hid")           # hidden back edge
    b += line(P1, P2, "sol") + line(P2, P3, "sol") + line(P4, P1, "sol")
    for p in (P1, P2, P3, P4):
        b += line(V, p, "sol")
    b += line(V, G, "dim")
    b += txt(G[0] + 5, (V[1] + G[1]) / 2 + 10, "h", "dimlbl")
    b += txt(cx - 16, 169, "A", "lbl", "middle")
    return svg(b, "106 36 116 148")


# =====================================================================
# 04  circular cone
# =====================================================================
def fig_cone():
    cx, rx, ry = 164, 52, 15
    V = (cx, 34)
    yb = 174
    B = (cx + rx, yb)
    b = ""
    b += arc(cx, yb, rx, ry, 180, 360, "hid")
    b += arc(cx, yb, rx, ry, 0, 180, "sol")
    b += line(V, (cx - rx, yb), "sol")
    b += line(V, B, "sol")
    # dimensions: h on the axis, r along the base radius, l outside the slant edge
    b += line(V, (cx, yb), "dim")
    b += line((cx, yb), B, "dim")
    b += txt(cx - 4, (V[1] + yb) / 2 + 3, "h", "dimlbl", "end")
    b += txt(cx + rx + 9, yb + 5, "r", "dimlbl")
    b += side_label(V, B, 15)
    return svg(b, "106 28 131 167")


# =====================================================================
# 05  square pyramid (base side a, height h, slant height l on a face)
# =====================================================================
def fig_square_pyramid():
    cx = 168
    A = (cx - 56, 176)     # front-left
    B = (cx + 48, 176)     # front-right
    D = (cx - 34, 154)     # back-left
    C = (cx + 70, 154)     # back-right
    C0 = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)   # centre of base
    V = (C0[0], 36)
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)    # mid-point of BC
    b = ""
    # hidden edge + hidden back lateral edge
    b += line(C, D, "hid")
    b += line(V, D, "hid")
    # visible base edges
    b += line(A, B, "sol") + line(B, C, "sol") + line(D, A, "sol")
    # visible lateral edges
    b += line(V, A, "sol") + line(V, B, "sol") + line(V, C, "sol")
    # dimensions
    b += line(V, C0, "dim")
    b += line(V, M, "dim")
    b += txt(C0[0] - 5, (V[1] + C0[1]) / 2 + 4, "h", "dimlbl", "end")
    b += side_label(V, M, 15)
    b += txt((A[0] + B[0]) / 2, A[1] + 17, "a", "dimlbl", "middle")
    return svg(b, "106 30 142 172")


# =====================================================================
# 06  regular tetrahedron (apex D, base ABC, edge a, height h)
# =====================================================================
def fig_tetra():
    # true parallel projection of a regular tetrahedron (edge 1): apex D over the
    # centroid of base ABC, so h is a vertical and edge DB stays clear of it.
    R, H = 1 / math.sqrt(3), math.sqrt(2 / 3)
    az, el = math.radians(20), math.radians(18)
    base = [(R * math.cos(math.radians(b)), R * math.sin(math.radians(b)), 0.0)
            for b in (150, -90, 30)]                    # A back-left, B front, C back-right
    apex = (0.0, 0.0, H)
    S, X0, Y0 = 150.0, 155.2, 157.7

    def P(p):
        x, y, z = p
        x1 = x * math.cos(az) + y * math.sin(az)
        y1 = -x * math.sin(az) + y * math.cos(az)
        up = z * math.cos(el) + y1 * math.sin(el)
        return (X0 + x1 * S, Y0 - up * S)

    A, B, C, D = [P(p) for p in base] + [P(apex)]
    G = P((0.0, 0.0, 0.0))
    b = ""
    b += line(A, C, "hid")                       # hidden back edge
    b += line(A, B, "sol") + line(B, C, "sol")
    b += line(D, A, "sol") + line(D, B, "sol") + line(D, C, "sol")
    # regular tetrahedron: the same single tick on all six edges
    for p, q in ((A, B), (B, C), (C, A), (D, A), (D, B), (D, C)):
        b += tick(p, q, 0.5, 3.4)
    # height from D to the centroid G of the base
    b += line(D, G, "dim")
    b += txt(D[0] + 8, (D[1] + G[1]) / 2 + 7, "h", "dimlbl")
    # edge label a, just outside the front-left edge AB
    b += txt(99.5, 174.5, "a", "dimlbl", "middle")
    return svg(b, "86 32 166 164")


# =====================================================================
# 07  sphere
# =====================================================================
def fig_sphere():
    cx, cy, r = 168, 112, 64
    b = f'<circle cx="{f1(cx)}" cy="{f1(cy)}" r="{f1(r)}" class="sol"/>'
    b += arc(cx, cy, r, 18, 180, 360, "hid")
    b += arc(cx, cy, r, 18, 0, 180, "sol")
    b += line((cx, cy), (cx + r, cy), "dim")
    b += txt(cx + r + 14, cy + 5, "r", "dimlbl")
    b += dot((cx, cy), 2.0)
    return svg(b, "94 40 170 144")


# =====================================================================
# 08  hemisphere
# =====================================================================
def fig_hemisphere():
    cx, cy, rx, ry = 168, 92, 60, 68
    b = ""
    # bowl (lower half)
    pts = [(cx + rx * math.cos(math.radians(t)), cy + ry * math.sin(math.radians(t)))
           for t in range(180, -1, -3)]
    b += poly(pts, "sol", close=False)
    # rim
    b += ell(cx, cy, rx, 15, "sol", "#FFFFFF")
    b += line((cx, cy), (cx + rx, cy), "dim")
    b += txt(cx + rx + 14, cy + 5, "r", "dimlbl")
    b += dot((cx, cy), 2.0)
    return svg(b, "94 66 172 105")


# =====================================================================
# 09  frustum of a circular cone (upper radius r, lower radius R)
# =====================================================================
def fig_frustum():
    cx = 164
    yt, yb = 72, 170
    rxt, ryt = 32, 10
    rxb, ryb = 58, 16
    b = ""
    b += arc(cx, yb, rxb, ryb, 180, 360, "hid")
    b += arc(cx, yb, rxb, ryb, 0, 180, "sol")
    b += line((cx - rxt, yt), (cx - rxb, yb), "sol")
    b += line((cx + rxt, yt), (cx + rxb, yb), "sol")
    b += ell(cx, yt, rxt, ryt, "sol", "#FFFFFF")
    # dimensions
    b += line((cx, yt), (cx, yb), "dim")
    b += line((cx, yt), (cx + rxt, yt), "dim")
    b += line((cx, yb), (cx + rxb, yb), "dim")
    b += txt(cx - 11, (yt + yb) / 2 + 3, "h", "dimlbl", "end")
    b += txt(cx + rxt + 12, yt + 5, "r", "dimlbl")
    b += txt(cx + rxb + 8, yb + 5, "R", "dimlbl")
    b += side_label((cx + rxt, yt), (cx + rxb, yb), 15)
    return svg(b, "100 56 148 136")


# =====================================================================
# 10  similar solids (two similar cubes, corresponding edge l1, l2)
# =====================================================================
def _cube(x, y, s, dx, dy):
    """Cube with front top-left corner (x, y), side s, depth offset (dx, dy)."""
    ftl = (x, y); ftr = (x + s, y); fbr = (x + s, y + s); fbl = (x, y + s)
    btl = (x + dx, y - dy); btr = (x + s + dx, y - dy); bbr = (x + s + dx, y + s - dy); bbl = (x + dx, y + s - dy)
    out = ""
    # hidden edges
    out += line(btl, bbl, "hid") + line(bbl, bbr, "hid") + line(fbl, bbl, "hid")
    # visible edges
    out += poly([ftl, ftr, fbr, fbl], "sol")
    out += poly([ftl, ftr, btr, btl], "sol")
    out += poly([ftr, btr, bbr, fbr], "sol")
    return out


def _sub(base, sub):
    return f'{base}<tspan dy="5" style="font-size:13px">{sub}</tspan>'


def fig_similar():
    b = ""
    # small cube
    b += _cube(58, 132, 46, 17, 12)
    # big cube
    b += _cube(174, 92, 86, 28, 19)
    # labels on front bottom edges
    b += txt(58 + 23, 196, _sub(SL, "1"), "lbl", "middle")
    b += txt(174 + 43, 196, _sub(SL, "2"), "lbl", "middle")
    return svg(b, "52 67 242 151")


FIGS = [fig_prism, fig_cylinder, fig_pyramid, fig_cone, fig_square_pyramid,
        fig_tetra, fig_sphere, fig_hemisphere, fig_frustum, fig_similar]


if __name__ == "__main__":
    for i, fn in enumerate(FIGS, 1):
        print(i, fn.__name__, len(fn()))
