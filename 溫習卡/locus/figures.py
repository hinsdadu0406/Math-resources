# -*- coding: utf-8 -*-
"""Plane figures for the Locus revision cards (Math Gym brand).

Fixed objects (points, lines, shapes, axes) are drawn in ink; the locus (the
answer) is drawn in wine, solid and heavier; auxiliary construction lines are
grey dashed; equal-length ticks / equal-angle arcs are wine.
"""
import math

W, H = 340, 224


def f1(v):
    return "%.1f" % v


def line(p, q, cls="sol"):
    return f'<line x1="{f1(p[0])}" y1="{f1(p[1])}" x2="{f1(q[0])}" y2="{f1(q[1])}" class="{cls}"/>'


def poly(pts, cls="sol", fill="none", close=False):
    d = "M" + " L".join(f"{f1(x)},{f1(y)}" for x, y in pts) + (" Z" if close else "")
    return f'<path d="{d}" class="{cls}" style="fill:{fill}"/>'


def circle(cx, cy, r, cls="loc"):
    return f'<circle cx="{f1(cx)}" cy="{f1(cy)}" r="{f1(r)}" class="{cls}"/>'


def txt(x, y, s, cls="lbl", anchor="start"):
    return f'<text x="{f1(x)}" y="{f1(y)}" class="{cls}" text-anchor="{anchor}">{s}</text>'


def sub(base, s):
    return f'{base}<tspan dy="5" style="font-size:13px">{s}</tspan>'


def dot(p, r=2.7, cls="pt"):
    return f'<circle cx="{f1(p[0])}" cy="{f1(p[1])}" r="{r}" class="{cls}"/>'


def tick(p, q, pos=0.5, half=4.6, cls="mk"):
    mx = p[0] + (q[0] - p[0]) * pos
    my = p[1] + (q[1] - p[1]) * pos
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    return line((mx + nx * half, my + ny * half), (mx - nx * half, my - ny * half), cls)


def right_angle(v, p, q, size=9, cls="rk"):
    """Right-angle square at vertex v, between directions v->p and v->q."""
    ux, uy = p[0] - v[0], p[1] - v[1]
    wx, wy = q[0] - v[0], q[1] - v[1]
    lu, lw = math.hypot(ux, uy) or 1, math.hypot(wx, wy) or 1
    ux, uy, wx, wy = ux / lu, uy / lu, wx / lw, wy / lw
    a = (v[0] + ux * size, v[1] + uy * size)
    b = (v[0] + ux * size + wx * size, v[1] + uy * size + wy * size)
    c = (v[0] + wx * size, v[1] + wy * size)
    return poly([a, b, c], cls)


def arc_ticks(v, ang0, ang1, r, n=1):
    """Arc at vertex v from ang0 to ang1 (degrees, y-down screen angles) with tick."""
    pts = []
    steps = 14
    for i in range(steps + 1):
        t = math.radians(ang0 + (ang1 - ang0) * i / steps)
        pts.append((v[0] + r * math.cos(t), v[1] + r * math.sin(t)))
    out = poly(pts, "arc")
    mid = math.radians((ang0 + ang1) / 2)
    p = (v[0] + (r - 4.2) * math.cos(mid), v[1] + (r - 4.2) * math.sin(mid))
    q = (v[0] + (r + 4.2) * math.cos(mid), v[1] + (r + 4.2) * math.sin(mid))
    out += line(p, q, "mk")
    return out


def axes(ox, oy, x1, y1, xlab="x", ylab="y", o=(0, 0)):
    """Coordinate axes with arrows. (ox, oy) = origin; x1 = right end, y1 = top end."""
    b = ""
    b += line((ox, oy), (x1, oy), "ax") + line((ox, oy), (ox, y1), "ax")
    b += poly([(x1 + 7, oy), (x1 - 1, oy - 3.2), (x1 - 1, oy + 3.2)], "axh", "#1C1A17", True)
    b += poly([(ox, y1 - 7), (ox - 3.2, y1 + 1), (ox + 3.2, y1 + 1)], "axh", "#1C1A17", True)
    b += txt(x1 + 9, oy + 6, xlab, "axt")
    b += txt(ox - 17, y1 + 8, ylab, "axt")
    b += txt(ox + o[0], oy + o[1], "O", "axt")
    return b


def svg(body, vb):
    return (f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'preserveAspectRatio="xMidYMid meet"><g>{body}</g></svg>')


def unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    return dx / L, dy / L


# ------------------------------------------------------------------ 01
def fig_circle():
    cx, cy, r = 128, 116, 60
    th = math.radians(-42)
    P = (cx + r * math.cos(th), cy + r * math.sin(th))
    b = circle(cx, cy, r, "loc")
    b += line((cx, cy), P, "aux")
    b += dot((cx, cy), 2.6, "pt")
    b += txt(cx - 9, cy + 18, "O", "lbl")
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 8, P[1] - 8, "P", "dimlbl")
    b += txt((cx + P[0]) / 2 + 2, (cy + P[1]) / 2 - 7, "r", "dimlbl")
    return svg(b, "56 44 146 144")


# ------------------------------------------------------------------ 02
def fig_perp_bisector():
    A, B = (88, 162), (212, 112)
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    ux, uy = unit(A, B)
    nx, ny = -uy, ux          # perpendicular direction
    P = (M[0] + nx * 40, M[1] + ny * 40)
    q1 = (M[0] + nx * 74, M[1] + ny * 74)
    q2 = (M[0] - nx * 74, M[1] - ny * 74)
    b = line(A, B, "sol")
    b += line(q2, q1, "loc")
    b += line(P, A, "aux") + line(P, B, "aux")
    b += tick(A, M, 0.5) + tick(M, B, 0.5)
    b += tick(P, A, 0.5) + tick(P, B, 0.5)
    b += right_angle(M, B, q1, 8.5)
    b += dot(A, 2.6) + dot(B, 2.6) + dot(P, 3.0, "lpt")
    b += txt(A[0] - 16, A[1] + 8, "A", "lbl")
    b += txt(B[0] + 8, B[1] + 2, "B", "lbl")
    b += txt(P[0] + 9, P[1] + 10, "P", "dimlbl")
    return svg(b, "54 44 186 178")


# ------------------------------------------------------------------ 03
def fig_dist_line():
    yL, d = 152, 44
    x0, x1 = 66, 286
    b = line((x0, yL), (x1, yL), "sol")
    b += line((x0, yL - d), (x1, yL - d), "loc")
    b += line((x0, yL + d), (x1, yL + d), "loc")
    # perpendicular distances
    for x in (126, 222):
        y2 = yL - d if x == 126 else yL + d
        b += line((x, yL), (x, y2), "aux")
        b += right_angle((x, yL), (x + 10, yL), (x, y2 + (10 if y2 < yL else -10)), 8)
    b += txt(110, (yL + yL - d) / 2 + 6, "d", "dimlbl", "end")
    b += txt(238, (yL + yL + d) / 2 + 6, "d", "dimlbl")
    b += txt(x1 + 6, yL + 7, "L", "lbl")
    P = (194, yL - d)
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 2, P[1] - 8, "P", "dimlbl")
    return svg(b, "52 90 258 132")


# ------------------------------------------------------------------ 04
def fig_eq_parallel():
    x0, x1 = 66, 268
    y1, y2 = 92, 176
    ym = (y1 + y2) / 2
    b = line((x0, y1), (x1, y1), "sol")
    b += line((x0, y2), (x1, y2), "sol")
    b += line((x0, ym), (x1, ym), "loc")
    x = 198
    b += line((x, y1), (x, y2), "aux")
    b += tick((x, y1), (x, ym), 0.5) + tick((x, ym), (x, y2), 0.5)
    b += txt(x1 + 6, y1 + 7, sub("L", "1"), "lbl")
    b += txt(x1 + 6, y2 + 7, sub("L", "2"), "lbl")
    P = (106, ym)
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 2, P[1] - 8, "P", "dimlbl")
    return svg(b, "56 78 246 116")


# ------------------------------------------------------------------ 05
def fig_two_lines():
    O = (170, 118)
    a1, a2 = -32, 18
    dirs = []
    for ang in (a1, a2):
        t = math.radians(60)
        dirs.append((math.cos(t) * 0 + math.cos(math.radians(ang)), math.sin(math.radians(ang))))
    u1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
    u2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
    b = ""
    # fixed intersecting lines
    b += line((O[0] - u1[0] * 104, O[1] - u1[1] * 104), (O[0] + u1[0] * 100, O[1] + u1[1] * 100), "sol")
    b += line((O[0] - u2[0] * 100, O[1] - u2[1] * 100), (O[0] + u2[0] * 100, O[1] + u2[1] * 100), "sol")
    # the two angle bisectors (perpendicular)
    b1 = (math.cos(math.radians(-7)), math.sin(math.radians(-7)))
    b1p = (-b1[1], b1[0])
    for u in (b1, b1p):
        b += line((O[0] - u[0] * 94, O[1] - u[1] * 94), (O[0] + u[0] * 94, O[1] + u[1] * 94), "loc")
    # equal-angle arcs and right angle between bisectors
    # equal-angle ticks on one acute angle (right) and one obtuse angle (top)
    b += arc_ticks(O, a1, -7, 30)
    b += arc_ticks(O, -7, a2, 30)
    b += arc_ticks(O, 198, 263, 30)
    b += arc_ticks(O, 263, 328, 30)
    b += right_angle(O, (O[0] + b1[0] * 20, O[1] + b1[1] * 20), (O[0] + b1p[0] * 20, O[1] + b1p[1] * 20), 9)
    b += dot(O, 2.6)
    P = (O[0] + b1[0] * 62, O[1] + b1[1] * 62)
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 1, P[1] + 22, "P", "dimlbl")
    b += txt(O[0] + u1[0] * 100 + 8, O[1] + u1[1] * 100 + 4, "L" + "1", "lbl")
    b += txt(O[0] + u2[0] * 100 + 8, O[1] + u2[1] * 100 + 10, "L" + "2", "lbl")
    return svg(b, "64 16 242 212")


# ------------------------------------------------------------------ 06
def fig_angle_bisector():
    B = (86, 132)
    aA, aC = -35, 25
    uA = (math.cos(math.radians(aA)), math.sin(math.radians(aA)))
    uC = (math.cos(math.radians(aC)), math.sin(math.radians(aC)))
    A = (B[0] + uA[0] * 132, B[1] + uA[1] * 132)
    C = (B[0] + uC[0] * 132, B[1] + uC[1] * 132)
    ub = (math.cos(math.radians(-5)), math.sin(math.radians(-5)))
    Pend = (B[0] + ub[0] * 122, B[1] + ub[1] * 122)
    b = line(B, A, "sol") + line(B, C, "sol")
    b += line(B, Pend, "loc")
    b += arc_ticks(B, aA, -5, 36)
    b += arc_ticks(B, -5, aC, 36)
    P = (B[0] + ub[0] * 86, B[1] + ub[1] * 86)
    # perpendicular distances from P to BA and BC (feet D, E) — the equal distances
    tA = (P[0] - B[0]) * uA[0] + (P[1] - B[1]) * uA[1]
    tC = (P[0] - B[0]) * uC[0] + (P[1] - B[1]) * uC[1]
    D = (B[0] + uA[0] * tA, B[1] + uA[1] * tA)
    E = (B[0] + uC[0] * tC, B[1] + uC[1] * tC)
    b += line(P, D, "aux") + line(P, E, "aux")
    b += right_angle(D, B, P, 8) + right_angle(E, B, P, 8)
    b += tick(P, D, 0.5, 4.2) + tick(P, E, 0.5, 4.2)
    b += dot(D, 2.2) + dot(E, 2.2)
    b += txt(D[0] - 8, D[1] - 5, "D", "lbl", "end")
    b += txt(E[0] + 9, E[1] + 23, "E", "lbl")
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 4, P[1] - 9, "P", "dimlbl")
    b += dot(B, 2.6)
    b += txt(B[0] - 18, B[1] + 8, "B", "lbl")
    b += txt(A[0] + 6, A[1] + 2, "A", "lbl")
    b += txt(C[0] + 4, C[1] + 6, "C", "lbl")
    return svg(b, "56 38 174 168")


# ------------------------------------------------------------------ 07
def fig_xy():
    ox, oy = 86, 174
    b = axes(ox, oy, 282, 38, "x", "y", (0, 0))
    b = b.replace('<text x="69" y="182" class="axt"', '<text x="69" y="164" class="axt"')
    # generic locus curve
    b += '<path d="M 108,166 Q 146,106 250,60" class="loc"/>'
    P = (172, 107)
    b += line((P[0], P[1]), (P[0], oy), "aux") + line((P[0], P[1]), (ox, P[1]), "aux")
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 9, P[1] + 22, "P(x, y)", "dimlbl")
    return svg(b, "62 32 250 170")


# ------------------------------------------------------------------ 08
def fig_circle_eq():
    ox, oy = 64, 176
    b = axes(ox, oy, 296, 28, "x", "y", (0, 0))
    A = (168, 118)
    r = 50
    th = math.radians(-36)
    P = (A[0] + r * math.cos(th), A[1] + r * math.sin(th))
    b += circle(A[0], A[1], r, "loc")
    b += line(A, P, "aux")
    b += txt((A[0] + P[0]) / 2 - 8, (A[1] + P[1]) / 2 + 2, "r", "dimlbl", "end")
    b += dot(A, 2.6) + dot(P, 3.0, "lpt")
    b += txt(A[0], A[1] + 25, "A(h, k)", "lbl", "middle")
    b += txt(P[0] + 8, P[1] - 6, "P(x, y)", "lbl")
    return svg(b, "34 14 290 182")


# ------------------------------------------------------------------ 09
def fig_perp_eq():
    ox, oy = 58, 182
    b = axes(ox, oy, 298, 28, "x", "y", (0, 0))
    A, B = (98, 150), (248, 92)
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    ux, uy = unit(A, B)
    nx, ny = -uy, ux
    q1 = (M[0] + nx * 68, M[1] + ny * 68)
    q2 = (M[0] - nx * 68, M[1] - ny * 68)
    P = (M[0] + nx * 30, M[1] + ny * 30)
    b += line(A, B, "sol")
    b += line(q2, q1, "loc")
    b += line(P, A, "aux") + line(P, B, "aux")
    b += tick(A, M, 0.5) + tick(M, B, 0.5)
    b += tick(P, A, 0.5) + tick(P, B, 0.5)
    b += right_angle(M, B, q1, 8.5)
    b += dot(A, 2.6) + dot(B, 2.6) + dot(P, 3.0, "lpt")
    b += txt(A[0] - 16, A[1] + 8, "A", "lbl")
    b += txt(B[0] + 8, B[1] - 2, "B", "lbl")
    b += txt(P[0] - 6, P[1] + 24, "P(x, y)", "dimlbl", "end")
    b += txt(M[0] - 9, M[1] - 4, "M", "lbl", "end")
    return svg(b, "28 24 294 174")


# ------------------------------------------------------------------ 10
def fig_parabola():
    ox, oy = 164, 158
    b = axes(ox, oy, 288, 28, "x", "y", (-14, 16))
    A = (164, 102)
    pts = [(164 + dx, 130 - dx * dx / 112.0) for dx in range(-76, 78, 4)]
    b += poly(pts, "loc")
    P = (204, 130 - 40 * 40 / 112.0)
    Q = (P[0], 158)
    b += line(P, A, "aux") + line(P, Q, "aux")
    b += tick(P, A, 0.5) + tick(P, Q, 0.5)
    b += right_angle(Q, (Q[0] - 12, Q[1]), (Q[0], Q[1] - 12), 8)
    b += dot(A, 2.6)
    b += txt(A[0] - 12, A[1] + 6, "A", "lbl", "end")
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] + 9, P[1] + 4, "P", "dimlbl")
    b += dot(Q, 2.4)
    b += txt(Q[0] + 6, Q[1] + 18, "Q", "lbl")
    return svg(b, "44 22 272 170")


# ------------------------------------------------------------------ 11
def fig_thales():
    C, D = (96, 140), (236, 140)
    M = ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2)
    r = 70
    th = math.radians(-52)
    P = (M[0] + r * math.cos(th), M[1] + r * math.sin(th))
    b = circle(M[0], M[1], r, "loc")
    b += line(C, D, "sol")
    b += line(P, C, "aux") + line(P, D, "aux")
    b += right_angle(P, C, D, 9)
    b += dot(C, 2.6) + dot(D, 2.6) + dot(P, 3.0, "lpt")
    b += txt(C[0] - 16, C[1] + 8, "C", "lbl")
    b += txt(D[0] + 8, D[1] + 8, "D", "lbl")
    b += txt(P[0] + 9, P[1] - 2, "P", "dimlbl")
    return svg(b, "74 54 186 166")


# ------------------------------------------------------------------ 12
def fig_parallel_eq():
    ox, oy = 62, 180
    b = axes(ox, oy, 300, 28, "x", "y", (-14, 16))
    x0, x1 = 62, 258
    m = -0.28

    def y_at(b0, x):
        return b0 + m * (x - x0)

    b += line((x0, y_at(96, x0)), (x1, y_at(96, x1)), "sol")
    b += line((x0, y_at(160, x0)), (x1, y_at(160, x1)), "sol")
    b += line((x0, y_at(128, x0)), (x1, y_at(128, x1)), "loc")
    # y-intercepts: equal ticks on the y-axis
    b += tick((ox, y_at(96, ox)), (ox, y_at(128, ox)), 0.5)
    b += tick((ox, y_at(128, ox)), (ox, y_at(160, ox)), 0.5)
    P = (208, y_at(128, 208))
    b += dot(P, 3.0, "lpt")
    b += txt(P[0] - 2, P[1] - 9, "P", "dimlbl")
    b += txt(x1 + 8, y_at(96, x1) + 4, sub("L", "1"), "lbl")
    b += txt(x1 + 8, y_at(160, x1) + 2, sub("L", "2"), "lbl")
    return svg(b, "32 18 300 184")


# ------------------------------------------------------------------ 13
def fig_far_near():
    G = (182, 112)
    r = 54
    F = (72, 112)
    P1 = (G[0] - r, G[1])
    P2 = (G[0] + r, G[1])
    b = circle(G[0], G[1], r, "sol")
    b += line((56, 112), (272, 112), "aux")
    b += dot(F, 2.6) + dot(G, 2.6)
    b += dot(P1, 3.0, "lpt") + dot(P2, 3.0, "lpt")
    b += txt(F[0] - 6, F[1] - 10, "F", "lbl")
    b += txt(G[0] - 4, G[1] + 20, "G", "lbl")
    b += txt(P1[0] - 7, P1[1] - 9, "P", "dimlbl", "end")
    b += txt(P2[0] + 2, P2[1] - 12, "P", "dimlbl")
    b += txt(G[0] + 44, G[1] - 56, "C", "lbl")
    return svg(b, "50 48 228 132")


# ------------------------------------------------------------------ 14
def fig_area():
    y0, d = 156, 48
    A, B = (112, y0), (236, y0)
    b = line((74, y0), (276, y0), "aux")
    b += line(A, B, "sol")
    b += line((76, y0 - d), (274, y0 - d), "loc")
    b += line((76, y0 + d), (274, y0 + d), "loc")
    P = (198, y0 - d)
    Q = (P[0], y0)
    b += line(P, A, "aux") + line(P, B, "aux") + line(P, Q, "aux")
    b += right_angle(Q, (Q[0] - 12, Q[1]), (Q[0], Q[1] - 12), 8)
    b += txt(Q[0] + 7, (y0 + P[1]) / 2 + 6, "d", "dimlbl")
    b += dot(A, 2.6) + dot(B, 2.6) + dot(P, 3.0, "lpt")
    b += txt(A[0] - 14, A[1] + 20, "A", "lbl")
    b += txt(B[0] + 6, B[1] + 20, "B", "lbl")
    b += txt(P[0] + 7, P[1] - 5, "P", "dimlbl")
    return svg(b, "60 94 228 128")


FIGS = [fig_circle, fig_perp_bisector, fig_dist_line, fig_eq_parallel, fig_two_lines,
        fig_angle_bisector, fig_xy, fig_circle_eq, fig_perp_eq, fig_parabola,
        fig_thales, fig_parallel_eq, fig_far_near, fig_area]


if __name__ == "__main__":
    for i, fn in enumerate(FIGS, 1):
        print(i, fn.__name__, len(fn()))
