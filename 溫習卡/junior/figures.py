# -*- coding: utf-8 -*-
"""Geometry figures for the Junior Geometry revision cards (Math Gym brand edition).

All coordinates are computed from explicit points so lines are straight, parallel
marks sit on the lines and angles are drawn between the right rays.
Canvas: roughly 360-400 wide x 236 high; each figure ships its own tight viewBox.
"""
import math


# ---------- vector helpers ----------
def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, k):
    return (a[0] * k, a[1] * k)


def norm(a):
    l = math.hypot(a[0], a[1]) or 1.0
    return (a[0] / l, a[1] / l)


def mid(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def f(v):
    return "%0.1f" % v


def centroid(pts):
    n = len(pts)
    return (sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n)


# ---------- svg primitives ----------
def s_line(p, q, cls="seg"):
    return f'<line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}" class="{cls}"/>'


def s_poly(pts, cls="seg", closed=True):
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
    if closed:
        d += " Z"
    return f'<path d="{d}" class="{cls}"/>'


def s_dot(p, cls="dot"):
    return f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="2.9" class="{cls}"/>'


def s_label(p, text, dx=0, dy=0, cls="lbl", anchor="middle", halo=0):
    h = f'<circle cx="{f(p[0] + dx)}" cy="{f(p[1] + dy)}" r="{f(halo)}" fill="#FFFFFF"/>' if halo else ""
    return h + (f'<text x="{f(p[0] + dx)}" y="{f(p[1] + dy)}" class="{cls}" '
                f'text-anchor="{anchor}" dominant-baseline="central">{text}</text>')


def s_out(p, text, cx, cy, dist=15, cls="lbl"):
    u = norm(sub(p, (cx, cy)))
    return s_label((p[0] + u[0] * dist, p[1] + u[1] * dist), text, cls=cls)


def angle_between(V, A, B):
    a1 = math.atan2(A[1] - V[1], A[0] - V[0])
    a2 = math.atan2(B[1] - V[1], B[0] - V[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    return a1, d


def s_angle(V, A, B, rad=16, marks=1, label=None, ldist=None, cls="ang",
            label_cls="angtxt", double=False, halo=0):
    """Angle arc at V between rays VA and VB. `marks` = number of concentric arcs."""
    a1, d = angle_between(V, A, B)
    out = ""
    n = max(marks, 2 if double else 1)
    for i in range(n if marks > 1 or double else marks):
        r = rad + i * 4.6
        xs, ys = V[0] + r * math.cos(a1), V[1] + r * math.sin(a1)
        xe, ye = V[0] + r * math.cos(a1 + d), V[1] + r * math.sin(a1 + d)
        sweep = 1 if d > 0 else 0
        out += f'<path d="M{f(xs)},{f(ys)} A {f(r)},{f(r)} 0 0 {sweep} {f(xe)},{f(ye)}" class="{cls}"/>'
    if label:
        if ldist is None:
            ldist = rad + (n - 1) * 4.6 + 12
        ma = a1 + d / 2
        lp = (V[0] + ldist * math.cos(ma), V[1] + ldist * math.sin(ma))
        out += s_label(lp, label, cls=label_cls, halo=halo)
    return out


def s_ticks(p, q, n=1, half=5.4, gap=4.4, cls="tick", pos=0.5, slant=0.0):
    m = (p[0] + (q[0] - p[0]) * pos, p[1] + (q[1] - p[1]) * pos)
    d = norm(sub(q, p))
    nn = (-d[1], d[0])
    td = norm((nn[0] + slant * d[0], nn[1] + slant * d[1]))
    out = []
    for i in range(n):
        off = (i - (n - 1) / 2) * gap
        c = add(m, mul(d, off))
        a = add(c, mul(td, half))
        b = sub(c, mul(td, half))
        out.append(s_line(a, b, cls))
    return "".join(out)


def s_par(p, q, pos=0.3, n=1, size=8.0, gap=10.0, cls="par"):
    """Chevron arrow-head(s) on segment pq indicating a parallel direction."""
    d = norm(sub(q, p))
    L = math.hypot(q[0] - p[0], q[1] - p[1])
    out = ""
    for wing in (150.0, -150.0):
        ang = math.radians(wing)
        w = (d[0] * math.cos(ang) - d[1] * math.sin(ang),
             d[0] * math.sin(ang) + d[1] * math.cos(ang))
        if wing > 0:
            w1 = w
        else:
            w2 = w
    for i in range(n):
        t = L * pos + (i - (n - 1) / 2) * gap
        tip = add(p, mul(d, t))
        a = add(tip, mul(w1, size))
        b = add(tip, mul(w2, size))
        out += f'<path d="M{f(a[0])},{f(a[1])} L{f(tip[0])},{f(tip[1])} L{f(b[0])},{f(b[1])}" class="{cls}"/>'
    return out


def svg(vb, body):
    return (f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'preserveAspectRatio="xMidYMid meet"><g>{body}</g></svg>')


def s_sidelabel(p, q, text, g, dist=13, cls="lbl2"):
    """Label for side pq pushed away from centroid g (so it sits outside)."""
    m = mid(p, q)
    d = norm(sub(q, p))
    n = (-d[1], d[0])
    if (m[0] + n[0] - g[0]) ** 2 + (m[1] + n[1] - g[1]) ** 2 < (m[0] - n[0] - g[0]) ** 2 + (m[1] - n[1] - g[1]) ** 2:
        n = (d[1], -d[0])
    return s_label((m[0] + n[0] * dist, m[1] + n[1] * dist), text, cls=cls)


def s_right(V, A, B, k=12):
    u = norm(sub(A, V))
    v = norm(sub(B, V))
    a = add(V, mul(u, k))
    b = add(a, mul(v, k))
    c = add(V, mul(v, k))
    return f'<path d="M{f(a[0])},{f(a[1])} L{f(b[0])},{f(b[1])} L{f(c[0])},{f(c[1])}" class="ra"/>'


# =====================================================================
# 1. Lines & angles (F1 Ch9.1-9.2)
# =====================================================================
def fig01_adj():
    """adj. ∠s on st. line : x + y = 180"""
    A, O, B = (58, 142), (186, 142), (312, 142)
    D = (186 + 128 * math.cos(math.radians(58)), 142 - 128 * math.sin(math.radians(58)))
    b = s_line(A, B, "seg") + s_line(O, D, "seg") + s_dot(O)
    b += s_angle(O, A, D, rad=24, label="y", ldist=46)
    b += s_angle(O, D, B, rad=20, label="x", ldist=38)
    b += s_label(A, "A", dx=-14, dy=2) + s_label(B, "B", dx=14, dy=2)
    b += s_label(O, "O", dx=-2, dy=16) + s_label(D, "D", dx=10, dy=-12)
    return svg("38 4 300 164", b)


def fig02_vert():
    """vert. opp. ∠s"""
    O = (186, 122)
    A, B = (72, 50), (300, 194)
    C, D = (72, 194), (300, 50)
    b = s_line(A, B, "seg") + s_line(C, D, "seg")
    b += s_angle(O, A, C, rad=24, label="x", ldist=44)
    b += s_angle(O, B, D, rad=24, label="x", ldist=44)
    b += s_angle(O, A, D, rad=14, label="y", ldist=28)
    b += s_angle(O, C, B, rad=14, label="y", ldist=28)
    b += s_label(A, "A", dx=-13, dy=-8) + s_label(B, "B", dx=13, dy=9)
    b += s_label(C, "C", dx=-13, dy=9) + s_label(D, "D", dx=13, dy=-8)
    b += s_label(O, "O", dx=-1, dy=1, halo=9)
    return svg("44 14 284 200", b)


# --- shared transversal setup for parallel lines ---
TA, TP, TB = (44, 86), (152, 86), (332, 86)
TC, TQ, TD = (44, 176), (228, 176), (332, 176)
TE = (106.4, 32)
TF = (273.6, 230)


def _trans_lines(par=True):
    b = s_line(TA, TB, "seg") + s_line(TC, TD, "seg") + s_line(TE, TF, "seg")
    if par:
        b += s_par((TA[0], TA[1]), TB, pos=0.14, size=7.5)
        b += s_par(TC, TD, pos=0.80, size=7.5)
    return b


def _trans_labels():
    return (s_label(TA, "A", dx=-13, dy=-9) + s_label(TB, "B", dx=13, dy=-9)
            + s_label(TC, "C", dx=-13, dy=11) + s_label(TD, "D", dx=13, dy=11)
            + s_label(TE, "E", dx=-12, dy=-10) + s_label(TF, "F", dx=11, dy=10)
            + s_label(TP, "P", dx=-12, dy=12) + s_label(TQ, "Q", dx=-15, dy=13))


def fig03_corr_eq():
    """parallel lines: corr. ∠s equal (x = x)"""
    b = _trans_lines()
    b += s_angle(TP, TE, TB, rad=20, label="x", ldist=36)
    b += s_angle(TQ, TP, TD, rad=20, label="x", ldist=36)
    b += _trans_labels()
    return svg("14 2 340 248", b)


def fig04_alt_eq():
    """parallel lines: alt. ∠s equal (x = x)"""
    b = _trans_lines()
    b += s_angle(TP, TB, TQ, rad=20, label="x", ldist=34)
    b += s_angle(TQ, TC, TP, rad=20, label="x", ldist=34)
    b += _trans_labels()
    return svg("14 2 340 248", b)


def fig05_int_supp():
    """parallel lines: int. ∠s supp. (x + y = 180)"""
    b = _trans_lines()
    b += s_angle(TP, TB, TQ, rad=20, label="x", ldist=34)
    b += s_angle(TQ, TP, TD, rad=20, label="y", ldist=38)
    b += _trans_labels()
    return svg("14 2 340 248", b)


def fig06_corr_con():
    """prove AB // CD : corr. ∠s equal"""
    b = _trans_lines(par=False)
    b += s_angle(TP, TE, TB, rad=20, label="x", ldist=36)
    b += s_angle(TQ, TP, TD, rad=20, label="x", ldist=36)
    b += _trans_labels()
    return svg("14 2 340 248", b)


def fig07_alt_con():
    """prove AB // CD : alt. ∠s equal"""
    b = _trans_lines(par=False)
    b += s_angle(TP, TB, TQ, rad=20, label="x", ldist=34)
    b += s_angle(TQ, TC, TP, rad=20, label="x", ldist=34)
    b += _trans_labels()
    return svg("14 2 340 248", b)


def fig08_int_con():
    """prove AB // CD : int. ∠s supp."""
    b = _trans_lines(par=False)
    b += s_angle(TP, TB, TQ, rad=20, label="x", ldist=34)
    b += s_angle(TQ, TP, TD, rad=20, label="y", ldist=38)
    b += _trans_labels()
    return svg("14 2 340 248", b)


# =====================================================================
# 2. Triangles: angle sum, exterior angle, isosceles (F1 9.3 / F2 9.2)
# =====================================================================
def fig09_tri_sum():
    A, B, C = (188, 44), (66, 198), (310, 198)
    g = centroid([A, B, C])
    b = s_poly([A, B, C])
    b += s_angle(A, B, C, rad=20, label="x", ldist=42)
    b += s_angle(B, A, C, rad=22, label="y", ldist=38)
    b += s_angle(C, A, B, rad=22, label="z", ldist=38)
    for p, t in [(A, "A"), (B, "B"), (C, "C")]:
        b += s_dot(p) + s_out(p, t, g[0], g[1], 17)
    return svg("30 8 300 228", b)


def fig10_tri_ext():
    B, C, A = (72, 196), (216, 196), (122, 56)
    D = (318, 196)
    g = centroid([A, B, C])
    b = s_poly([A, B, C])
    b += s_line(C, D, "seg")
    b += s_angle(A, B, C, rad=18, label="x", ldist=40)
    b += s_angle(B, A, C, rad=22, label="y", ldist=38)
    b += s_angle(C, A, D, rad=20, label="z", ldist=38)
    for p, t in [(A, "A"), (B, "B")]:
        b += s_dot(p) + s_out(p, t, g[0], g[1], 17)
    b += s_dot(C) + s_label(C, "C", dx=-2, dy=16) + s_label(D, "D", dx=14, dy=2)
    return svg("36 4 318 226", b)


def fig11_isos_fwd():
    """isosceles: AB = AC -> base ∠s equal"""
    A, B, C = (188, 46), (78, 198), (298, 198)
    g = centroid([A, B, C])
    b = s_poly([A, B, C])
    b += s_ticks(A, B, 1, pos=0.5) + s_ticks(A, C, 1, pos=0.5)
    b += s_angle(B, A, C, rad=22, label="x", ldist=38)
    b += s_angle(C, A, B, rad=22, label="x", ldist=38)
    for p, t in [(A, "A"), (B, "B"), (C, "C")]:
        b += s_dot(p) + s_out(p, t, g[0], g[1], 17)
    return svg("30 6 316 228", b)


def fig12_isos_conv():
    """equal base ∠s -> AB = AC"""
    A, B, C = (188, 46), (78, 198), (298, 198)
    g = centroid([A, B, C])
    b = s_poly([A, B, C])
    b += s_angle(B, A, C, rad=22, label="x", ldist=38)
    b += s_angle(C, A, B, rad=22, label="x", ldist=38)
    b += s_ticks(A, B, 1, pos=0.34) + s_ticks(A, C, 1, pos=0.34)
    for p, t in [(A, "A"), (B, "B"), (C, "C")]:
        b += s_dot(p) + s_out(p, t, g[0], g[1], 17)
    return svg("30 6 316 228", b)


# =====================================================================
# 3. Congruence (F1 Ch10.1-10.2)
# =====================================================================
# translated pair: ABC on the left, PQR on the right (same orientation)
CA1, CB1, CC1 = (62, 46), (46, 188), (190, 160)
CP1, CQ1, CR1 = (232, 46), (216, 188), (360, 160)

# half-turned pair: PQR is the 180° rotation of ABC
CP2, CQ2, CR2 = (338, 186), (354, 48), (210, 74)


def _tri_pair(variant=1):
    if variant == 1:
        L, R = (CA1, CB1, CC1), (CP1, CQ1, CR1)
    else:
        L, R = (CA1, CB1, CC1), (CP2, CQ2, CR2)
    return L, R


def _labels_pair(L, R, gL, gR):
    b = ""
    for p, t in zip(L, "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip(R, "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 15)
    return b


def fig13_sss():
    L, R = _tri_pair(1)
    A, B, C = L
    P, Q, Rr = R
    gL, gR = centroid(L), centroid(R)
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    for (p1, p2, n) in [((A, B), (P, Q), 1), ((B, C), (Q, Rr), 2), ((C, A), (Rr, P), 3)]:
        b += s_ticks(p1[0], p1[1], n) + s_ticks(p2[0], p2[1], n)
    b += _labels_pair(L, R, gL, gR)
    return svg("20 6 386 212", b)


def fig14_sas():
    L, R = _tri_pair(1)
    A, B, C = L
    P, Q, Rr = R
    gL, gR = centroid(L), centroid(R)
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_ticks(A, B, 1) + s_ticks(P, Q, 1)
    b += s_ticks(A, C, 2) + s_ticks(P, Rr, 2)
    b += s_angle(A, B, C, rad=17, label="x", ldist=34)
    b += s_angle(P, Q, Rr, rad=17, label="x", ldist=34)
    b += _labels_pair(L, R, gL, gR)
    return svg("20 6 386 212", b)


def fig15_asa():
    L, R = _tri_pair(1)
    A, B, C = L
    P, Q, Rr = R
    gL, gR = centroid(L), centroid(R)
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_angle(A, B, C, rad=17, label="x", ldist=36)
    b += s_angle(P, Q, Rr, rad=17, label="x", ldist=36)
    b += s_angle(B, A, C, rad=17, marks=2, label="y", ldist=36)
    b += s_angle(Q, P, Rr, rad=17, marks=2, label="y", ldist=36)
    b += s_ticks(A, B, 1, pos=0.42) + s_ticks(P, Q, 1, pos=0.42)
    b += _labels_pair(L, R, gL, gR)
    return svg("20 6 386 212", b)


def fig16_aas():
    L, R = _tri_pair(1)
    A, B, C = L
    P, Q, Rr = R
    gL, gR = centroid(L), centroid(R)
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_angle(A, B, C, rad=17, label="x", ldist=36)
    b += s_angle(P, Q, Rr, rad=17, label="x", ldist=36)
    b += s_angle(C, A, B, rad=17, marks=2, label="y", ldist=36)
    b += s_angle(Rr, P, Q, rad=17, marks=2, label="y", ldist=36)
    b += s_ticks(A, B, 1, pos=0.58) + s_ticks(P, Q, 1, pos=0.58)
    b += _labels_pair(L, R, gL, gR)
    return svg("20 6 386 212", b)


def fig17_rhs():
    A, B, C = (56, 48), (56, 188), (192, 188)
    P, Q, Rr = (264, 48), (264, 188), (400, 188)
    gL = centroid([A, B, C])
    gR = centroid([P, Q, Rr])
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_right(B, A, C, 13) + s_right(Q, P, Rr, 13)
    b += s_ticks(A, C, 1, pos=0.5) + s_ticks(P, Rr, 1, pos=0.5)
    b += s_ticks(A, B, 2, pos=0.5) + s_ticks(P, Q, 2, pos=0.5)
    b += _labels_pair((A, B, C), (P, Q, Rr), gL, gR)
    return svg("16 4 416 220", b)


def fig18_corr_sides_cong():
    """congruent triangles: corresponding sides equal (half-turned pair)"""
    L, R = _tri_pair(2)
    A, B, C = L
    P, Q, Rr = R
    gL, gR = centroid(L), centroid(R)
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    for (p1, p2, n) in [((A, B), (P, Q), 1), ((B, C), (Q, Rr), 2), ((C, A), (Rr, P), 3)]:
        b += s_ticks(p1[0], p1[1], n) + s_ticks(p2[0], p2[1], n)
    b += _labels_pair(L, R, gL, gR)
    return svg("20 6 386 226", b)


def fig19_corr_angles_cong():
    L, R = _tri_pair(2)
    A, B, C = L
    P, Q, Rr = R
    gL, gR = centroid(L), centroid(R)
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_angle(A, B, C, rad=17, marks=1, label="x", ldist=34)
    b += s_angle(P, Q, Rr, rad=17, marks=1, label="x", ldist=34)
    b += s_angle(B, A, C, rad=17, marks=2, label="y", ldist=34)
    b += s_angle(Q, P, Rr, rad=17, marks=2, label="y", ldist=34)
    b += s_angle(C, A, B, rad=17, marks=3, label="z", ldist=34)
    b += s_angle(Rr, P, Q, rad=17, marks=3, label="z", ldist=34)
    b += _labels_pair(L, R, gL, gR)
    return svg("20 6 386 226", b)


# =====================================================================
# 4. Similarity (F1 Ch10.3-10.4)
# =====================================================================
SA, SB, SC = (64, 52), (46, 196), (200, 162)     # big triangle
SP, SQ, SR = (252, 98), (241, 187), (336, 166)   # small triangle (same shape, ~0.6x)


def fig20_aaa():
    gL, gR = centroid([SA, SB, SC]), centroid([SP, SQ, SR])
    b = s_poly([SA, SB, SC]) + s_poly([SP, SQ, SR])
    b += s_angle(SA, SB, SC, rad=18, marks=1, label="x", ldist=36)
    b += s_angle(SP, SQ, SR, rad=15, marks=1, label="x", ldist=30)
    b += s_angle(SB, SA, SC, rad=18, marks=2, label="y", ldist=36)
    b += s_angle(SQ, SP, SR, rad=15, marks=2, label="y", ldist=30)
    b += s_angle(SC, SA, SB, rad=18, marks=3, label="z", ldist=36)
    b += s_angle(SR, SP, SQ, rad=15, marks=3, label="z", ldist=30)
    for p, t in zip([SA, SB, SC], "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip([SP, SQ, SR], "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 15)
    return svg("22 8 344 220", b)


def fig21_ratio2():
    """2 sides in ratio + included angle"""
    A, B, C = (66, 58), (53, 186), (186, 164)        # sides AB ~ 3, AC ~ 4
    P, Q, Rr = (252, 96), (245, 173), (325, 160)     # scaled by 0.6
    gL, gR = centroid([A, B, C]), centroid([P, Q, Rr])
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_angle(A, B, C, rad=18, label="x", ldist=38)
    b += s_angle(P, Q, Rr, rad=15, label="x", ldist=30)
    b += s_sidelabel(A, B, "6", gL, 14)
    b += s_sidelabel(A, C, "8", gL, 14)
    b += s_sidelabel(P, Q, "3", gR, 12)
    b += s_sidelabel(P, Rr, "4", gR, 12)
    for p, t in zip([A, B, C], "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip([P, Q, Rr], "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 15)
    return svg("22 8 330 214", b)


def fig22_ratio3():
    """3 sides proportional : 4,6,8 vs 2,3,4 (ratio 2)"""
    A, B, C = (70, 48), (70, 188), (190, 188)   # AB = 140 (8), BC = 120 (6), CA ~ 184 (10)?? -> see labels
    # AB:BC:CA = 140:120:184  (8 : 6 : 10.5) -> use labels 8, 6, 10 (close enough ratios? 8:6:10 = 140:105:175)
    C = (175, 188)
    P, Q, Rr = (256, 112), (256, 172), (316, 172)  # half size: PQ 60 (4), QR 52.5-> use 52.5 (3), PR 87.5 (5)
    gL, gR = centroid([A, B, C]), centroid([P, Q, Rr])
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_sidelabel(A, B, "8", gL, 14)
    b += s_sidelabel(B, C, "6", gL, 15)
    b += s_sidelabel(A, C, "10", gL, 14)
    b += s_sidelabel(P, Q, "4", gR, 12)
    b += s_sidelabel(Q, Rr, "3", gR, 13)
    b += s_sidelabel(P, Rr, "5", gR, 12)
    for p, t in zip([A, B, C], "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip([P, Q, Rr], "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 14)
    return svg("24 8 330 218", b)


def fig23_corr_sides_sim():
    """similar triangles: corr. sides prop. (no marks except letters)"""
    gL, gR = centroid([SA, SB, SC]), centroid([SP, SQ, SR])
    b = s_poly([SA, SB, SC]) + s_poly([SP, SQ, SR])
    for p, t in zip([SA, SB, SC], "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip([SP, SQ, SR], "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 15)
    return svg("22 8 344 220", b)


def fig24_corr_angles_sim():
    gL, gR = centroid([SA, SB, SC]), centroid([SP, SQ, SR])
    b = s_poly([SA, SB, SC]) + s_poly([SP, SQ, SR])
    b += s_angle(SA, SB, SC, rad=18, marks=1, label="x", ldist=36)
    b += s_angle(SP, SQ, SR, rad=15, marks=1, label="x", ldist=30)
    b += s_angle(SB, SA, SC, rad=18, marks=2, label="y", ldist=36)
    b += s_angle(SQ, SP, SR, rad=15, marks=2, label="y", ldist=30)
    b += s_angle(SC, SA, SB, rad=18, marks=3, label="z", ldist=36)
    b += s_angle(SR, SP, SQ, rad=15, marks=3, label="z", ldist=30)
    for p, t in zip([SA, SB, SC], "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip([SP, SQ, SR], "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 15)
    return svg("22 8 344 220", b)


# =====================================================================
# 5. Polygons (F2 Ch10)
# =====================================================================
def _ngon(cx, cy, r, n, start=90.0):
    return [(cx + r * math.cos(math.radians(start - 360.0 * k / n)),
             cy - r * math.sin(math.radians(start - 360.0 * k / n))) for k in range(n)]


def fig25_poly_sum():
    """Σ interior angles = (n-2)*180  (pentagon split into 3 triangles)"""
    P = _ngon(186, 128, 96, 5)
    A = P[0]
    b = s_poly(P)
    for q in (P[2], P[3]):
        b += s_line(A, q, "dash")
    for v in P:
        b += s_angle(v, [p for p in P if p is not v][0], [p for p in P if p is not v][1], rad=17)
    for p, t in zip(P, "ABCDE"):
        b += s_dot(p) + s_out(p, t, 186, 128, 16)
    return svg("48 8 280 244", b)


def fig26_poly_ext():
    """sum of exterior angles of a convex polygon = 360"""
    P = _ngon(186, 128, 86, 5)
    n = len(P)
    b = s_poly(P)
    for i in range(n):
        a, v, w = P[i], P[(i + 1) % n], P[(i + 2) % n]
        e = add(v, mul(norm(sub(v, a)), 46))
        b += s_line(v, e, "seg")
        b += s_angle(v, e, w, rad=16)
    for p, t in zip(P, "ABCDE"):
        b += s_dot(p) + s_out(p, t, 186, 128, 15)
    return svg("40 6 300 250", b)


def fig27_reg_int():
    P = _ngon(186, 126, 88, 6)
    n = len(P)
    b = s_poly(P)
    A, B = P[0], P[1]
    b += s_angle(B, A, P[2], rad=22, label="x", ldist=44)
    for p, t in zip(P[:3], "ABC"):
        b += s_dot(p) + s_out(p, t, 186, 126, 15)
    b += s_dot(P[3]) + s_dot(P[4]) + s_dot(P[5])
    return svg("72 4 236 220", b)


def fig28_reg_ext():
    P = _ngon(186, 126, 88, 6)
    n = len(P)
    b = s_poly(P)
    A, B, C = P[0], P[1], P[2]
    e = add(B, mul(norm(sub(B, A)), 58))
    b += s_line(B, e, "seg")
    b += s_angle(B, e, C, rad=20, label="y", ldist=40)
    for p, t in zip(P[:3], "ABC"):
        b += s_dot(p) + s_out(p, t, 186, 126, 15)
    b += s_dot(P[3]) + s_dot(P[4]) + s_dot(P[5])
    return svg("72 2 252 228", b)


# =====================================================================
# 6. Parallelograms (F3 Ch8)
# =====================================================================
PA, PB, PC, PD = (72, 62), (254, 62), (306, 190), (124, 190)
PO = (188, 126)   # intersection of diagonals (midpoint of AC and BD)


def _pgram(inner):
    b = s_poly([PA, PB, PC, PD])
    b += inner
    g = (188, 126)
    for p, t in zip([PA, PB, PC, PD], "ABCD"):
        b += s_dot(p) + s_out(p, t, g[0], g[1], 16)
    return b


def fig29_pgram_sides():
    inner = ""
    inner += s_par(PA, PB, pos=0.16) + s_par(PD, PC, pos=0.16)
    inner += s_par(PA, PD, pos=0.30, n=1) + s_par(PB, PC, pos=0.30, n=1)
    inner += s_ticks(PA, PB, 1, pos=0.74) + s_ticks(PD, PC, 1, pos=0.74)
    inner += s_ticks(PA, PD, 2, pos=0.66) + s_ticks(PB, PC, 2, pos=0.66)
    return svg("36 30 336 196", _pgram(inner))


def fig30_pgram_angles():
    inner = ""
    inner += s_par(PA, PB, pos=0.30) + s_par(PD, PC, pos=0.30)
    inner += s_par(PA, PD, pos=0.42) + s_par(PB, PC, pos=0.42)
    inner += s_angle(PA, PB, PD, rad=26, label="x", ldist=46)
    inner += s_angle(PC, PB, PD, rad=26, label="x", ldist=46)
    inner += s_angle(PB, PA, PC, rad=24, label="y", ldist=44)
    inner += s_angle(PD, PA, PC, rad=24, label="y", ldist=44)
    return svg("36 30 336 196", _pgram(inner))


def fig31_pgram_diags():
    inner = s_line(PA, PC, "seg") + s_line(PB, PD, "seg") + s_dot(PO)
    inner += s_ticks(PA, PO, 1, pos=0.55) + s_ticks(PO, PC, 1, pos=0.45)
    inner += s_ticks(PB, PO, 2, pos=0.55) + s_ticks(PO, PD, 2, pos=0.45)
    inner += s_label(PO, "O", dx=0, dy=21)
    inner += s_par(PA, PB, pos=0.82) + s_par(PD, PC, pos=0.82)
    return svg("36 30 336 196", _pgram(inner))


def fig32_pgram_prove():
    inner = ""
    inner += s_par(PA, PB, pos=0.22) + s_par(PD, PC, pos=0.22)
    inner += s_ticks(PA, PB, 1, pos=0.68) + s_ticks(PD, PC, 1, pos=0.68)
    return svg("36 30 336 196", _pgram(inner))


# =====================================================================
# 7. Mid-point theorem, intercept theorem (F3 Ch8.5) & similar ratios (F3 10.5)
# =====================================================================
def fig33_midpt():
    A, B, C = (192, 44), (58, 192), (320, 180)
    D, E = mid(A, B), mid(A, C)
    g = centroid([A, B, C])
    b = s_poly([A, B, C])
    b += s_line(D, E, "seg")
    b += s_par(D, E, pos=0.28) + s_par(B, C, pos=0.28)
    b += s_ticks(A, D, 1, pos=0.5) + s_ticks(D, B, 1, pos=0.5)
    b += s_ticks(A, E, 2, pos=0.5) + s_ticks(E, C, 2, pos=0.5)
    for p, t in [(A, "A"), (B, "B"), (C, "C")]:
        b += s_dot(p) + s_out(p, t, g[0], g[1], 16)
    b += s_dot(D) + s_out(D, "D", g[0], g[1], 15) + s_dot(E) + s_out(E, "E", g[0], g[1], 15)
    return svg("34 10 310 212", b)


def fig34_intercept():
    A, B, C = (192, 42), (58, 194), (324, 184)
    D = add(A, mul(sub(B, A), 0.4))
    E = add(A, mul(sub(C, A), 0.4))
    g = centroid([A, B, C])
    b = s_poly([A, B, C])
    b += s_line(D, E, "seg")
    b += s_par(D, E, pos=0.24) + s_par(B, C, pos=0.24)
    for p, t in [(A, "A"), (B, "B"), (C, "C")]:
        b += s_dot(p) + s_out(p, t, g[0], g[1], 16)
    b += s_dot(D) + s_label(D, "D", dx=-17, dy=2) + s_dot(E) + s_label(E, "E", dx=17, dy=2)
    return svg("34 10 314 212", b)


def fig35_sim_area():
    """two similar triangles, corresponding side 6 and 2"""
    A, B, C = (60, 50), (44, 196), (198, 162)
    P, Q, Rr = (250, 104), (240, 190), (278, 170)
    # make the small one a clean 1:3 scale of ABC
    k = 1.0 / 3.0
    P = (250, 108)
    Q = add(P, mul(sub(B, A), k))
    Rr = add(P, mul(sub(C, A), k))
    # shift a bit so it doesn't sit on the text area
    P = (262, 104)
    Q = add(P, mul(sub(B, A), k))
    Rr = add(P, mul(sub(C, A), k))
    gL, gR = centroid([A, B, C]), centroid([P, Q, Rr])
    b = s_poly([A, B, C]) + s_poly([P, Q, Rr])
    b += s_sidelabel(B, C, "6", gL, 15)
    b += s_sidelabel(Q, Rr, "2", gR, 13)
    for p, t in zip([A, B, C], "ABC"):
        b += s_dot(p) + s_out(p, t, gL[0], gL[1], 15)
    for p, t in zip([P, Q, Rr], "PQR"):
        b += s_dot(p) + s_out(p, t, gR[0], gR[1], 13)
    return svg("22 8 340 220", b)


def _cube(x0, y0, s, dx, dy):
    """oblique cube: front bottom-left at (x0, y0), side s, depth (dx, -dy)"""
    fbl = (x0, y0)
    fbr = (x0 + s, y0)
    ftr = (x0 + s, y0 - s)
    ftl = (x0, y0 - s)
    btl = (x0 + dx, y0 - s - dy)  # hidden bottom-left-back
    btr = (x0 + s + dx, y0 - s - dy)
    ttl = (x0 + dx, y0 - s - dy)  # top-left-back  (same as btl, cube: back face same size)
    # define back face corners: shifted by (dx, -dy)
    bfbl = (x0 + dx, y0 - dy)
    bfbr = (x0 + s + dx, y0 - dy)
    bftr = (x0 + s + dx, y0 - s - dy)
    bftl = (x0 + dx, y0 - s - dy)
    out = ""
    # front face
    out += s_line(fbl, fbr) + s_line(fbr, ftr) + s_line(ftr, ftl) + s_line(ftl, fbl)
    # connectors (top-left, top-right, bottom-right)
    out += s_line(ftl, bftl) + s_line(ftr, bftr) + s_line(fbr, bfbr)
    # back visible edges
    out += s_line(bftl, bftr) + s_line(bftr, bfbr)
    return out


def fig36_sim_volume():
    """two similar cubes: side 2 and 4"""
    b = _cube(62, 186, 62, 26, 22)
    b += _cube(212, 186, 124, 48, 40)
    b += s_label((62 + 31, 196), "2", cls="lbl2")
    b += s_label((212 + 62, 196), "4", cls="lbl2")
    return svg("40 6 350 204", b)


# registry used by generate.py (index 1..36)
FIGS = [
    fig01_adj, fig02_vert, fig03_corr_eq, fig04_alt_eq, fig05_int_supp,
    fig06_corr_con, fig07_alt_con, fig08_int_con,
    fig09_tri_sum, fig10_tri_ext, fig11_isos_fwd, fig12_isos_conv,
    fig13_sss, fig14_sas, fig15_asa, fig16_aas, fig17_rhs,
    fig18_corr_sides_cong, fig19_corr_angles_cong,
    fig20_aaa, fig21_ratio2, fig22_ratio3, fig23_corr_sides_sim, fig24_corr_angles_sim,
    fig25_poly_sum, fig26_poly_ext, fig27_reg_int, fig28_reg_ext,
    fig29_pgram_sides, fig30_pgram_angles, fig31_pgram_diags, fig32_pgram_prove,
    fig33_midpt, fig34_intercept, fig35_sim_area, fig36_sim_volume,
]
