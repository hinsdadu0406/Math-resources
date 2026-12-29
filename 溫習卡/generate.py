# -*- coding: utf-8 -*-
"""Math Gym BRAND STANDARD edition v2: A4 revision cards, Properties of Circles - keyword -> reason (EN + ZH).
Logo image (gold on red masthead / grey footer), wide bold keywords, compact reasons, mobile-responsive viewer.
Brand tokens: #66101F wine, #E3BF53 gold, #F4F0E7 paper, #FFFFFF card, #1C1A17 ink, #5E584F muted, #DDD6C8 line, #737373 grey."""
import math, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(ROOT, "build")
os.makedirs(BUILD, exist_ok=True)

# ---------- palette ----------
INK = "#1b2a24"      # geometry lines / dark text
GREEN = "#2d6a4f"    # brand accent
RED = "#b23a2a"      # angle / equality marks
GREY = "#6b6b63"
CARD = "#fbfaf5"
LINE = "#ddd8c8"

# ---------- geometry helpers (unit circle in math coords -> svg px) ----------
def P(cx, cy, r, deg, rad=1.0):
    a = math.radians(deg)
    return (cx + rad * r * math.cos(a), cy - rad * r * math.sin(a))

def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def norm(a):
    l = math.hypot(a[0], a[1]) or 1.0
    return (a[0] / l, a[1] / l)
def mid(a, b): return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

def f(v): return "%0.1f" % v

def s_circle(cx, cy, r):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" class="outline"/>'

def s_line(p, q, cls="seg"):
    return f'<line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}" class="{cls}"/>'

def s_dot(p, cls="dot"):
    return f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="2.9" class="{cls}"/>'

def s_label(p, text, dx=0, dy=0, cls="lbl", anchor="middle"):
    return f'<text x="{f(p[0]+dx)}" y="{f(p[1]+dy)}" class="{cls}" text-anchor="{anchor}" dominant-baseline="central">{text}</text>'

def s_out(p, text, cx, cy, dist=15, cls="lbl"):
    """label placed outward from (cx,cy) along direction of p"""
    u = norm(sub(p, (cx, cy)))
    return s_label((p[0] + u[0] * dist, p[1] + u[1] * dist), text, cls=cls)

def s_right(V, A, B, k=10):
    u = norm(sub(A, V)); v = norm(sub(B, V))
    a = add(V, mul(u, k)); b = add(a, mul(v, k)); c = add(V, mul(v, k))
    return f'<path d="M{f(a[0])},{f(a[1])} L{f(b[0])},{f(b[1])} L{f(c[0])},{f(c[1])}" class="ra"/>'

def angle_between(V, A, B):
    a1 = math.atan2(A[1] - V[1], A[0] - V[0])
    a2 = math.atan2(B[1] - V[1], B[0] - V[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    return a1, d

def s_arc(V, A, B, rad=15, cls="ang", label=None, ldist=15, double=False):
    a1, d = angle_between(V, A, B)
    xs, ys = V[0] + rad * math.cos(a1), V[1] + rad * math.sin(a1)
    xe, ye = V[0] + rad * math.cos(a1 + d), V[1] + rad * math.sin(a1 + d)
    sweep = 1 if d > 0 else 0
    out = f'<path d="M{f(xs)},{f(ys)} A {rad},{rad} 0 0 {sweep} {f(xe)},{f(ye)}" class="{cls}"/>'
    if double:
        r2 = rad + 4
        xs2, ys2 = V[0] + r2 * math.cos(a1), V[1] + r2 * math.sin(a1)
        xe2, ye2 = V[0] + r2 * math.cos(a1 + d), V[1] + r2 * math.sin(a1 + d)
        out += f'<path d="M{f(xs2)},{f(ys2)} A {r2},{r2} 0 0 {sweep} {f(xe2)},{f(ye2)}" class="{cls}"/>'
    mid_ang = a1 + d / 2
    lp = (V[0] + ldist * math.cos(mid_ang), V[1] + ldist * math.sin(mid_ang))
    if label:
        out += s_label(lp, label, cls="angtxt")
    return out, lp

def s_ticks(p, q, n=1, half=5.2, gap=4.2, cls="tick", pos=0.5, slant=0.0):
    m = (p[0] + (q[0] - p[0]) * pos, p[1] + (q[1] - p[1]) * pos)
    d = norm(sub(q, p)); nn = (-d[1], d[0])
    td = norm((nn[0] + slant * d[0], nn[1] + slant * d[1]))   # default: perpendicular, crossing the segment
    out = []
    for i in range(n):
        off = (i - (n - 1) / 2) * gap
        c = add(m, mul(d, off))
        a = add(c, mul(td, half)); b = sub(c, mul(td, half))
        out.append(s_line(a, b, cls))
    return "".join(out)

def s_hiarc(cx, cy, r, a1, a2):
    """highlight arc CCW (math deg) from a1 to a2"""
    d = (a2 - a1) % 360
    large = 1 if d > 180 else 0
    S = P(cx, cy, r, a1); E = P(cx, cy, r, a2)
    return f'<path d="M{f(S[0])},{f(S[1])} A {f(r)},{f(r)} 0 {large} 0 {f(E[0])},{f(E[1])}" class="hiarc"/>'

def svg(vb, body):
    return (f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img" preserveAspectRatio="xMidYMid meet">'
            f'<g>{body}</g></svg>')

# ---------- individual figures ----------
W, H = 360, 236

def fig_centre():
    cx, cy, r = 180, 120, 86
    O = (cx, cy)
    A = P(cx, cy, r, 210); B = P(cx, cy, r, 330); C = P(cx, cy, r, 90)
    b = s_circle(cx, cy, r)
    for p, q in [(O, A), (O, B), (C, A), (C, B)]:
        b += s_line(p, q, "seg")
    b += s_arc(O, A, B, 17, label="2x", ldist=30, double=True)[0]
    b += s_arc(C, A, B, 16, label="x", ldist=24)[0]
    b += s_dot(O) + s_dot(A) + s_dot(B) + s_dot(C)
    b += s_out(A, "A", cx, cy, 16) + s_out(B, "B", cx, cy, 16) + s_out(C, "C", cx, cy, 16)
    b += s_label(O, "O", dx=0, dy=-14)
    return svg("82 6 196 204", b)

def fig_tangent():
    cx, cy, r = 172, 126, 82
    O = (cx, cy)
    T = P(cx, cy, r, 58)
    t = norm((sub(T, O)[1], -sub(T, O)[0]))      # tangent dir
    T1 = add(T, mul(t, -92)); T2 = add(T, mul(t, 92))
    b = s_circle(cx, cy, r)
    b += s_line(O, T, "seg")
    b += s_line(T1, T2, "tangent")
    b += s_right(T, O, add(T, mul(t, -1)), k=12)
    b += s_dot(O) + s_dot(T)
    b += s_out(T, "T", cx, cy, 17) + s_label(O, "O", dx=-14, dy=3)
    b += s_label((T1[0] + 21, T1[1] + 11), "tangent", cls="smalllbl", anchor="end")
    return svg("84 0 234 214", b)

def fig_two_tangents():
    cx, cy, r = 138, 122, 57
    O = (cx, cy)
    d = 2.35 * r
    Pm = (cx + d, cy)
    alpha = math.degrees(math.acos(r / d))
    A = P(cx, cy, r, alpha); B = P(cx, cy, r, -alpha)
    b = s_circle(cx, cy, r)
    for s, e in [(Pm, A), (Pm, B), (O, A), (O, B), (O, Pm)]:
        b += s_line(s, e, "seg")
    b += s_right(A, O, Pm, 10) + s_right(B, O, Pm, 10)
    b += s_ticks(A, Pm, 1) + s_ticks(B, Pm, 1)
    b += s_arc(O, A, Pm, 14, cls="ang")[0] + s_arc(O, B, Pm, 14, cls="ang")[0]
    b += s_arc(Pm, A, O, 15, cls="ang")[0] + s_arc(Pm, B, O, 15, cls="ang")[0]
    b += s_dot(O) + s_dot(A) + s_dot(B) + s_dot(Pm)
    b += s_out(A, "A", cx, cy, 16) + s_out(B, "B", cx, cy, 16)
    b += s_label(Pm, "P", dx=16, dy=2) + s_label(O, "O", dx=-13, dy=3)
    return svg("72 42 232 160", b)

def fig_alt_segment():
    cx, cy, r = 168, 110, 82
    O = (cx, cy)
    T = P(cx, cy, r, 270)              # bottom
    A = P(cx, cy, r, 140)
    B = P(cx, cy, r, 48)
    TL = (T[0] - 102, T[1]); TR = (T[0] + 102, T[1])
    b = s_circle(cx, cy, r)
    b += s_line(TL, TR, "tangent")
    b += s_line(T, A, "chord")
    b += s_line(T, B, "seg") + s_line(B, A, "seg")
    b += s_arc(T, TL, A, 18, label="x", ldist=28)[0]
    b += s_arc(B, T, A, 17, label="x", ldist=27)[0]
    b += s_dot(T) + s_dot(A) + s_dot(B)
    b += s_out(A, "A", cx, cy, 16) + s_out(B, "B", cx, cy, 16)
    b += s_label(T, "T", dx=0, dy=18)
    b += s_label((TR[0], TR[1] - 12), "tangent", cls="smalllbl", anchor="end")
    return svg("60 20 220 200", b)

def fig_semicircle():
    cx, cy, r = 180, 122, 88
    O = (cx, cy)
    A = (cx - r, cy); Bp = (cx + r, cy); C = P(cx, cy, r, 90)
    b = s_circle(cx, cy, r)
    b += s_line(A, Bp, "chord") + s_line(A, C, "seg") + s_line(C, Bp, "seg")
    b += s_right(C, A, Bp, 12)
    b += s_dot(O) + s_dot(A) + s_dot(Bp) + s_dot(C)
    b += s_out(A, "A", cx, cy, 16) + s_out(Bp, "B", cx, cy, 16) + s_out(C, "C", cx, cy, 16)
    b += s_label(O, "O", dx=0, dy=17)
    return svg("66 8 228 206", b)

def fig_cyclic_quad():
    R = 62
    b = ""
    # left: opposite angles
    cx, cy = 92, 112
    A = P(cx, cy, R, 203); Bp = P(cx, cy, R, 308); C = P(cx, cy, R, 42); D = P(cx, cy, R, 118)
    b += s_circle(cx, cy, R)
    for p, q in [(A, Bp), (Bp, C), (C, D), (D, A)]:
        b += s_line(p, q, "seg")
    b += s_arc(Bp, A, C, 16, label="y", ldist=25)[0]
    b += s_arc(D, A, C, 16, label="y", ldist=26)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 15)
    b += s_label((cx, 222), '∠<tspan class="it">B</tspan> + ∠<tspan class="it">D</tspan> = 180°', cls="figcap")
    # right: exterior angle
    cx, cy = 268, 112
    A = P(cx, cy, R, 203); Bp = P(cx, cy, R, 308); C = P(cx, cy, R, 42); D = P(cx, cy, R, 118)
    E = add(C, mul(norm(sub(C, Bp)), 38))
    b += s_circle(cx, cy, R)
    for p, q in [(A, Bp), (Bp, C), (C, D), (D, A), (C, E)]:
        b += s_line(p, q, "seg")
    b += s_arc(C, D, E, 15, label="y", ldist=31)[0]
    b += s_arc(A, Bp, D, 16, label="y", ldist=25)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D"), (E, "E")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 15)
    b += s_label((cx, 222), 'ext. ∠ at <tspan class="it">C</tspan> = ∠<tspan class="it">A</tspan>', cls="figcap")
    return svg("10 8 328 226", b)

def fig_same_segment():
    cx, cy, r = 180, 118, 86
    A = P(cx, cy, r, 218); Bp = P(cx, cy, r, 322)
    C = P(cx, cy, r, 112); D = P(cx, cy, r, 64)
    b = s_circle(cx, cy, r)
    b += s_hiarc(cx, cy, r, 218, 322)
    for p, q in [(C, A), (C, Bp), (D, A), (D, Bp)]:
        b += s_line(p, q, "seg")
    b += s_arc(C, A, Bp, 16, label="x", ldist=25)[0]
    b += s_arc(D, A, Bp, 16, label="x", ldist=25)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 16)
    return svg("88 10 186 200", b)

def fig_perp_chord():
    cx, cy, r = 180, 110, 88
    O = (cx, cy)
    dy = 0.54 * r
    half = math.sqrt(r * r - dy * dy)
    A = (cx - half, cy + dy); Bp = (cx + half, cy + dy)
    M = (cx, cy + dy)
    b = s_circle(cx, cy, r)
    b += s_line(A, Bp, "chord")
    b += s_line(O, M, "seg")
    b += s_right(M, O, Bp, 12)
    b += s_ticks(A, M, 1) + s_ticks(M, Bp, 1)
    b += s_dot(O) + s_dot(A) + s_dot(Bp)
    b += s_out(A, "A", cx, cy, 16) + s_out(Bp, "B", cx, cy, 16)
    b += s_label(O, "O", dx=-14, dy=-2)
    b += s_label(M, "M", dx=0, dy=18)
    return svg("82 18 196 186", b)

def fig_equal_chords():
    cx, cy, r = 180, 118, 90
    O = (cx, cy)
    off = 0.45 * r
    half = math.sqrt(r * r - off * off)
    A = (cx - half, cy - off); Bp = (cx + half, cy - off)
    C = (cx - half, cy + off); D = (cx + half, cy + off)
    F1 = (cx, cy - off); F2 = (cx, cy + off)
    b = s_circle(cx, cy, r)
    b += s_line(A, Bp, "chord") + s_line(C, D, "chord")
    b += s_line(O, F1, "seg") + s_line(O, F2, "seg")
    b += s_right(F1, O, Bp, 10) + s_right(F2, O, D, 10)
    b += s_ticks(A, Bp, 1, slant=1.0, pos=0.26) + s_ticks(C, D, 1, slant=1.0, pos=0.26)
    b += s_ticks(O, F1, 2, pos=0.42) + s_ticks(O, F2, 2, pos=0.42)
    b += s_dot(O) + s_dot(A) + s_dot(Bp) + s_dot(C) + s_dot(D)
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_out(p, t, cx, cy, 16)
    b += s_label(O, "O", dx=-15, dy=1)
    return svg("76 24 208 188", b)

def fig_equal_arcs():
    cx, cy, r = 180, 120, 86
    O = (cx, cy)
    A = P(cx, cy, r, 192); Bp = P(cx, cy, r, 228)
    C = P(cx, cy, r, 12); D = P(cx, cy, r, 48)
    b = s_circle(cx, cy, r)
    b += s_hiarc(cx, cy, r, 192, 228)
    b += s_hiarc(cx, cy, r, 12, 48)
    for p in [A, Bp, C, D]:
        b += s_line(O, p, "seg")
    b += s_line(A, Bp, "chord") + s_line(C, D, "chord")
    b += s_arc(O, A, Bp, 16, cls="ang")[0] + s_arc(O, C, D, 16, cls="ang")[0]
    b += s_dot(O) + s_dot(A) + s_dot(Bp) + s_dot(C) + s_dot(D)
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_out(p, t, cx, cy, 16)
    b += s_label(O, "O", dx=-15, dy=-12)
    return svg("70 30 220 178", b)

def fig_arc_prop():
    cx, cy, r = 180, 120, 86
    O = (cx, cy)
    A = P(cx, cy, r, 230); Bp = P(cx, cy, r, 150)
    C = P(cx, cy, r, 62); D = P(cx, cy, r, 322)
    b = s_circle(cx, cy, r)
    b += s_hiarc(cx, cy, r, 150, 230)
    b += s_hiarc(cx, cy, r, 322, 62)
    for p in [A, Bp, C, D]:
        b += s_line(O, p, "seg")
    b += s_arc(O, A, Bp, 16, cls="ang")[0] + s_arc(O, C, D, 16, cls="ang")[0]
    b += s_dot(O) + s_dot(A) + s_dot(Bp) + s_dot(C) + s_dot(D)
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_out(p, t, cx, cy, 16)
    b += s_label(O, "O", dx=0, dy=19)
    return svg("82 18 192 192", b)

def seg_intersect(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    return (px, py)

def fig_intersect():
    cx, cy, r = 180, 118, 86
    A = P(cx, cy, r, 140); Bp = P(cx, cy, r, 340)
    C = P(cx, cy, r, 68); D = P(cx, cy, r, 232)
    Pm = seg_intersect(A, Bp, C, D)
    b = s_circle(cx, cy, r)
    b += s_line(A, Bp, "chord") + s_line(C, D, "chord")
    b += s_dot(A) + s_dot(Bp) + s_dot(C) + s_dot(D) + s_dot(Pm, "dotr")
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_out(p, t, cx, cy, 16)
    b += s_label(Pm, "P", dx=0, dy=24)
    return svg("90 8 198 202", b)

# ---------- new figures (concyclic / split cyclic-quad) ----------
def fig_cyclic_opp():
    cx, cy, R = 180, 114, 68
    A = P(cx, cy, R, 203); Bp = P(cx, cy, R, 308); C = P(cx, cy, R, 42); D = P(cx, cy, R, 118)
    b = s_circle(cx, cy, R)
    for p, q in [(A, Bp), (Bp, C), (C, D), (D, A)]:
        b += s_line(p, q, "seg")
    b += s_arc(Bp, A, C, 16, label="y", ldist=25)[0]
    b += s_arc(D, A, C, 16, label="y", ldist=26)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 15)
    return svg("92 28 164 166", b)

def fig_cyclic_ext():
    cx, cy, R = 176, 118, 66
    A = P(cx, cy, R, 203); Bp = P(cx, cy, R, 308); C = P(cx, cy, R, 42); D = P(cx, cy, R, 118)
    E = add(C, mul(norm(sub(C, Bp)), 36))
    b = s_circle(cx, cy, R)
    for p, q in [(A, Bp), (Bp, C), (C, D), (D, A), (C, E)]:
        b += s_line(p, q, "seg")
    b += s_arc(C, D, E, 15, label="y", ldist=30)[0]
    b += s_arc(A, Bp, D, 16, label="y", ldist=25)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D"), (E, "E")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 15)
    return svg("86 12 176 188", b)

def fig_concyclic_supp():
    """no circle drawn: quad with opposite angles marked (converse: prove concyclic)"""
    cx, cy, R = 180, 116, 70
    A = P(cx, cy, R, 203); Bp = P(cx, cy, R, 308); C = P(cx, cy, R, 42); D = P(cx, cy, R, 118)
    b = ""
    for p, q in [(A, Bp), (Bp, C), (C, D), (D, A)]:
        b += s_line(p, q, "seg")
    b += s_arc(Bp, A, C, 16, label="y", ldist=25)[0]
    b += s_arc(D, A, C, 16, label="y", ldist=26)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 15)
    return svg("90 28 172 164", b)

def fig_concyclic_same():
    """no circle drawn: equal angles on same side of AB (converse of same segment)"""
    cx, cy, r = 180, 118, 86
    A = P(cx, cy, r, 218); Bp = P(cx, cy, r, 322)
    C = P(cx, cy, r, 112); D = P(cx, cy, r, 64)
    b = ""
    for p, q in [(C, A), (C, Bp), (D, A), (D, Bp)]:
        b += s_line(p, q, "seg")
    b += s_arc(C, A, Bp, 16, label="x", ldist=25)[0]
    b += s_arc(D, A, Bp, 16, label="x", ldist=25)[0]
    for p, t in [(A, "A"), (Bp, "B"), (C, "C"), (D, "D")]:
        b += s_dot(p) + s_out(p, t, cx, cy, 16)
    return svg("88 10 186 200", b)

# ---------- content: 4 keyword families x 4 cards ----------
# each card: keyword -> reasons (what you write in brackets) + EXAM CONCEPT (not a reason, often tested)
CARDS = [
    # ===== P1 · CENTRE & RADIUS =====
    dict(
        fig=fig_centre(),
        en=dict(kw="centre",
                reasons=[("∠ at centre twice ∠ at circumference", None),
                         ("radii", "OA = OB → isosceles △OAB")]),
        zh=dict(kw="圓心",
                reasons=[("圓心角兩倍於圓周角", None),
                         ("半徑", "OA = OB → 等腰 △OAB")]),
    ),
    dict(
        fig=fig_semicircle(),
        en=dict(kw="diameter / semicircle",
                reasons=[("∠ in semi-circle", "AB is a diameter → ∠ACB = 90°"),
                         ("converse of ∠ in semi-circle", "∠ACB = 90° → AB is a diameter")]),
        zh=dict(kw="直徑／半圓",
                reasons=[("半圓上的圓周角", "AB 是直徑 → ∠ACB = 90°"),
                         ("半圓上的圓周角的逆定理", "∠ACB = 90° → AB 是直徑")]),
    ),
    dict(
        fig=fig_perp_chord(),
        en=dict(kw="centre ⊥ chord",
                reasons=[("line from centre ⊥ chord bisects chord", "OM ⊥ AB → AM = MB"),
                         ("line joining centre and mid-pt. of chord ⊥ chord", "AM = MB → OM ⊥ AB"),
                         ("⊥ bisector of chord passes through centre", None)]),
        zh=dict(kw="圓心⊥弦",
                reasons=[("圓心至弦的垂線平分弦", "OM ⊥ AB → AM = MB"),
                         ("圓心至弦中點的連線⊥弦", "AM = MB → OM ⊥ AB"),
                         ("弦的垂直平分線通過圓心", None)]),
    ),
    dict(
        fig=fig_equal_chords(),
        en=dict(kw="equal chords",
                reasons=[("equal chords, equidistant from centre", "AB = CD → equal distances from O"),
                         ("chords equidistant from centre are equal", "equal distances → AB = CD")]),
        zh=dict(kw="等弦",
                reasons=[("等弦至圓心等距", "AB = CD → 與 O 等距"),
                         ("與圓心等距的弦相等", "與 O 等距 → AB = CD")]),
    ),
    # ===== P2 · CHORD · ARC · ANGLE =====
    dict(
        fig=fig_equal_arcs(),
        en=dict(kw="equal arcs / chords / ∠s",
                reasons=[("equal arcs, equal chords", "arc AB = arc CD → AB = CD"),
                         ("equal chords, equal ∠s", "AB = CD → ∠AOB = ∠COD"),
                         ("equal ∠s, equal arcs", "∠AOB = ∠COD → arc AB = arc CD")]),
        zh=dict(kw="等弧／等弦／等角",
                reasons=[("等弧對等弦", "弧 AB = 弧 CD → AB = CD"),
                         ("等弦對等角", "AB = CD → ∠AOB = ∠COD"),
                         ("等角對等弧", "∠AOB = ∠COD → 弧 AB = 弧 CD")]),
    ),
    dict(
        fig=fig_arc_prop(),
        en=dict(kw="arc ratio",
                reasons=[("arcs prop. to ∠s at centre", "arc AB : arc CD = ∠AOB : ∠COD"),
                         ("arcs prop. to ∠s at circumference", "arc AB : arc CD = ∠AEB : ∠CFD")]),
        zh=dict(kw="弧的比例",
                reasons=[("弧與圓心角成比例", "弧 AB : 弧 CD = ∠AOB : ∠COD"),
                         ("弧與圓周角成比例", "弧 AB : 弧 CD = ∠AEB : ∠CFD")]),
    ),
    dict(
        fig=fig_same_segment(),
        en=dict(kw="same segment",
                reasons=[("∠s in the same segment", "∠ACB = ∠ADB")]),
        zh=dict(kw="同弓形",
                reasons=[("同弓形內的圓周角", "∠ACB = ∠ADB")]),
    ),
    dict(
        fig=fig_intersect(),
        en=dict(kw="intersecting chords",
                reasons=[("intersecting chords", "PA × PB = PC × PD")]),
        zh=dict(kw="相交弦",
                reasons=[("相交弦", "PA × PB = PC × PD")]),
    ),
    # ===== P3 · TANGENT =====
    dict(
        fig=fig_tangent(),
        en=dict(kw="tangent",
                reasons=[("tangent ⊥ radius", "join O to point of contact → 90°")]),
        zh=dict(kw="切線",
                reasons=[("切線⊥半徑", "連接 O 與切點 → 90°")]),
    ),
    dict(
        fig=fig_two_tangents(),
        en=dict(kw="two tangents from P",
                reasons=[("tangent properties", "PA = PB · ∠AOP = ∠BOP · ∠APO = ∠BPO")]),
        zh=dict(kw="外點 P 的兩條切線",
                reasons=[("切線性質", "PA = PB · ∠AOP = ∠BOP · ∠APO = ∠BPO")]),
    ),
    dict(
        fig=fig_alt_segment(),
        en=dict(kw="tangent + chord",
                reasons=[("∠ in alt. segment", "∠ between tangent and chord TA = ∠TBA")]),
        zh=dict(kw="切線與弦",
                reasons=[("交錯弓形上的圓周角", "切線與弦 TA 的夾角 = ∠TBA")]),
    ),
    dict(
        fig=fig_alt_segment(),
        en=dict(kw="prove tangent",
                reasons=[("converse of ∠ in alt. segment", "∠ between line and chord TA = ∠TBA")]),
        zh=dict(kw="證切線",
                reasons=[("交錯弓形上的圓周角的逆定理", "直線與弦 TA 的夾角 = ∠TBA")]),
    ),
    # ===== P4 · CYCLIC QUAD · CONCYCLIC =====
    dict(
        fig=fig_cyclic_opp(),
        cap_en="∠B + ∠D = 180°",
        cap_zh="∠B + ∠D = 180°",
        en=dict(kw="cyclic quadrilateral",
                reasons=[("opp. ∠s, cyclic quad.", "∠B + ∠D = 180°")]),
        zh=dict(kw="圓內接四邊形",
                reasons=[("圓內接四邊形的對角", "∠B + ∠D = 180°")]),
    ),
    dict(
        fig=fig_cyclic_ext(),
        cap_en="ext. ∠ at C = ∠A",
        cap_zh="C 的外角 = 內對角 ∠A",
        en=dict(kw="cyclic quad: ext. ∠",
                reasons=[("ext. ∠, cyclic quad.", "ext. ∠ at C = int. opp. ∠A")]),
        zh=dict(kw="圓內接四邊形外角",
                reasons=[("圓內接四邊形外角", "C 的外角 = 內對角 ∠A")]),
    ),
    dict(
        fig=fig_concyclic_supp(),
        cap_en="∠B + ∠D = 180° → concyclic",
        cap_zh="∠B + ∠D = 180° → A、B、C、D 共圓",
        en=dict(kw="prove concyclic (1)",
                reasons=[("opp. ∠s supp.", None),
                         ("ext. ∠ = int. opp. ∠", None)]),
        zh=dict(kw="證共圓（對角）",
                reasons=[("對角互補", None),
                         ("外角＝內對角", None)]),
    ),
    dict(
        fig=fig_concyclic_same(),
        cap_en="∠ACB = ∠ADB (C, D same side of AB)",
        cap_zh="∠ACB = ∠ADB（C、D 在 AB 同側）",
        en=dict(kw="prove concyclic (2)",
                reasons=[("converse of ∠s in the same segment", "∠ACB = ∠ADB, C and D on the same side of AB")]),
        zh=dict(kw="證共圓（同側等角）",
                reasons=[("同弓形內的圓周角的逆定理", "∠ACB = ∠ADB，且 C、D 在 AB 同側")]),
    ),
]

FAMILIES = [
    ("CENTRE & RADIUS", "圓心與半徑"),
    ("CHORD · ARC · ANGLE", "弦・弧・角"),
    ("TANGENT", "切線"),
    ("CYCLIC QUAD · CONCYCLIC", "圓內接四邊形・共圓"),
]
NPAGES = len(FAMILIES)
DECK_TITLE = ("Properties of Circles", "圓的基本性質")

import re
_SKIP = {"MC", "LQ", "RHS", "AAA", "SAS", "SSS", "ASA", "AAS", "DSE", "NOT", "OK"}
_TOKEN = re.compile(r"(?<![A-Za-z0-9])([A-Z]{1,4}|[rdcxyθ])(?![A-Za-z])")
def mathify(s):
    """DSE-style italic variables / point & segment names (Cambria italic), skipping abbreviations."""
    def rep(m):
        t = m.group(1)
        if t in _SKIP:
            return t
        return f"<i>{t}</i>"
    return _TOKEN.sub(rep, s)

# ---------- HTML (Math Gym Brand Standard edition v3) ----------
CSS = r"""
@font-face { font-family: "League Gothic"; font-style: normal; font-weight: 400;
  src: url("__FD__/league-gothic-latin.woff2") format("woff2"); font-display: swap; }
@font-face { font-family: "Noto Serif TC Display"; font-style: normal; font-weight: 900;
  src: url("__FD__/noto-serif-tc-900-subset.woff2") format("woff2"); font-display: swap; }

@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #F4F0E7; }
body {
  font-family: "Segoe UI", "PingFang TC", "Microsoft JhengHei", "Noto Sans TC", Arial, sans-serif;
  color: #1C1A17; -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.page {
  width: 210mm; height: 297mm; background: #F4F0E7;
  margin: 0 auto 8mm; padding: 8.2mm 9mm 5.4mm;
  display: flex; flex-direction: column; overflow: hidden; position: relative;
}
.page + .page { break-before: page; }
@media print {
  html, body { background: #F4F0E7; }
  .page { margin: 0; box-shadow: none !important; }
  .card { box-shadow: none !important; }
}

/* masthead: brand red band + gold logo (left) + deck title (right) */
.mast { display: flex; align-items: center; justify-content: space-between; background: #66101F; padding: 3mm 4.4mm; }
.mast img { display: block; height: 14.5mm; width: auto; }
.masttitle { color: #E3BF53; line-height: 1; white-space: nowrap; }
.masttitle.en { font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-weight: 400; font-size: 17pt; letter-spacing: .085em; text-transform: uppercase; }
.masttitle.zh { font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", "PMingLiU", serif; font-weight: 900; font-size: 15.5pt; letter-spacing: .14em; padding-right: .14em; }

/* family title row: keyword family name replaces the generic title */
.tblock { display: flex; justify-content: space-between; align-items: flex-end; padding: 2.7mm 0 2.2mm; border-bottom: 1px solid #DDD6C8; margin-bottom: 3.4mm; }
h1.en { font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-weight: 400; font-size: 26pt; letter-spacing: .055em;
  line-height: 1; color: #1C1A17; text-transform: uppercase; }
h1.zh { font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", "PMingLiU", serif; font-weight: 900; font-size: 19.5pt; letter-spacing: .1em;
  line-height: 1.12; color: #1C1A17; }
.pg { font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-size: 17pt; color: #737373; letter-spacing: .07em; line-height: 1; padding-bottom: .7mm; }
.pg b { color: #66101F; font-weight: 400; }

.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 1fr; gap: 4.4mm; }

.card { background: #FFFFFF; border: 1px solid #DDD6C8;
  padding: 3.4mm 4mm 3.2mm; display: flex; flex-direction: column; overflow: hidden;
  box-shadow: 0 8px 20px -14px rgba(28, 26, 23, .35); }

.chead { display: flex; align-items: center; gap: 2.6mm; padding-bottom: 2.1mm; border-bottom: 1px solid #DDD6C8; }
.num { flex: 0 0 auto; font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-size: 20pt; color: #66101F;
  letter-spacing: .03em; line-height: .9; min-width: 6.4mm; }
.vr { width: 1px; align-self: stretch; background: #DDD6C8; }
.kw { color: #1C1A17; line-height: 1.16; }
.kw.enkw { font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif; font-weight: 900; font-size: 16.5pt; letter-spacing: 0; }
.kw.zhkw { font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", "PMingLiU", serif; font-weight: 900; font-size: 16pt; letter-spacing: .06em; line-height: 1.24; }

.fig { flex: 1 1 0%; min-height: 0; display: flex; align-items: center; justify-content: center;
  margin: 1mm 0 1.2mm; }
.fig svg { width: 100%; height: 100%; max-height: 68mm; display: block; }
.fcap { text-align: center; font-size: 9pt; font-weight: 600; color: #5E584F; line-height: 1.25; margin: 0 0 1.4mm; }

.reasons { list-style: none; display: flex; flex-direction: column; gap: 2.1mm; }
.reasons li { border-left: 2.5px solid #66101F; padding-left: 2.8mm; }
.rmain { display: inline; font-size: 10.6pt; font-weight: 700; color: #1C1A17; line-height: 1.38;
  text-decoration: underline; text-decoration-color: #E3BF53; text-decoration-thickness: .16em; text-underline-offset: .12em; }
.rform { display: block; font-size: 9.2pt; font-weight: 600; color: #1C1A17; line-height: 1.35; margin-top: .45mm; }


.rform i, .fcap i, .fcap .it { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 1.06em; }

.pfoot { display: flex; justify-content: space-between; align-items: center;
  margin-top: 2.8mm; padding-top: 1.8mm; border-top: 1px solid #DDD6C8; font-size: 7.4pt; color: #737373; letter-spacing: .08em; line-height: 1; }
.pfoot img { display: block; height: 8.4mm; width: auto; }
.pfoot .handle { font-family: "Segoe UI", Arial, sans-serif; letter-spacing: .1em; }

/* svg primitives — brand standard palette */
.outline { fill: #FFFFFF; stroke: #1C1A17; stroke-width: 1.9; }
.seg { stroke: #1C1A17; stroke-width: 1.7; fill: none; stroke-linecap: round; }
.chord { stroke: #1C1A17; stroke-width: 2.6; fill: none; stroke-linecap: round; }
.tangent { stroke: #1C1A17; stroke-width: 1.9; fill: none; stroke-linecap: round; }
.dot { fill: #1C1A17; }
.dotr { fill: #66101F; }
.ra { fill: none; stroke: #66101F; stroke-width: 1.8; stroke-linejoin: miter; }
.ang { fill: none; stroke: #66101F; stroke-width: 2.2; stroke-linecap: round; }
.hiarc { fill: none; stroke: #E3BF53; stroke-width: 5; stroke-linecap: round; }
.tick { stroke: #66101F; stroke-width: 2.0; stroke-linecap: round; }
.lbl { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-size: 17px; fill: #1C1A17; }
.angtxt { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 16px; fill: #66101F; }
.smalllbl { font-family: "Segoe UI", Arial, sans-serif; font-size: 11.5px; fill: #737373; letter-spacing: .02em; }
.figcap { font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif; font-size: 13.5px; font-weight: 600; fill: #5E584F; }
.figcap .it { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 1.08em; }
"""

def css_for(prefix):
    return CSS.replace("__FD__", prefix + "fonts")

def card_html(card, lang, idx):
    d = card[lang]
    li = ""
    for main, extra in d["reasons"]:
        ex = f'<span class="rform">{mathify(extra)}</span>' if extra else ""
        li += f'<li><span class="rmain">{main}</span>{ex}</li>'
    cap = card.get("cap_" + lang)
    cap_html = f'<div class="fcap">{mathify(cap)}</div>' if cap else ""
    kwcls = "enkw" if lang == "en" else "zhkw"
    return f'''<section class="card">
  <div class="chead"><div class="num">{idx:02d}</div><div class="vr"></div>
    <div class="kw {kwcls}">{d["kw"]}</div>
  </div>
  <div class="fig">{card["fig"]}</div>
  {cap_html}
  <ul class="reasons">{li}</ul>
</section>'''

def head_html(lang, page):
    pg = f'<div class="pg"><b>{page:02d}</b> / {NPAGES:02d}</div>'
    img = '<img src="__A__logo-gold.png" alt="數尖 Math Gym">'
    fam = FAMILIES[page - 1][0 if lang == "en" else 1]
    cls = "en" if lang == "en" else "zh"
    deck = DECK_TITLE[0 if lang == "en" else 1]
    return (f'<div class="mast">{img}<span class="masttitle {cls}">{deck}</span></div>'
            f'<div class="tblock"><h1 class="{cls}">{fam}</h1>{pg}</div>')

def foot_html(lang, page):
    return ('<div class="pfoot"><img src="__A__logo-grey.png" alt="">'
            '<span class="handle">@DSE.MATHGYM</span></div>')

def pages_html(lang, asset_prefix="../"):
    chunks = []
    for p in range(NPAGES):
        cards = CARDS[p * 4:(p + 1) * 4]
        body = "".join(card_html(c, lang, p * 4 + k + 1) for k, c in enumerate(cards))
        head = head_html(lang, p + 1).replace("__A__", asset_prefix + "assets/")
        foot = foot_html(lang, p + 1).replace("__A__", asset_prefix + "assets/")
        chunks.append(f'<div class="page">{head}<div class="grid">{body}</div>{foot}</div>')
    return "\n".join(chunks)

def build_standalone(lang, title):
    html = f'''<!doctype html>
<html lang="{'en' if lang == 'en' else 'zh-Hant'}">
<head><meta charset="utf-8"><title>{title}</title><style>{css_for("../")}</style></head>
<body>
{pages_html(lang, "../")}
</body></html>'''
    path = os.path.join(BUILD, f"{lang}.html")
    with open(path, "w", encoding="utf-8") as fp:
        fp.write(html)
    return path

def build_viewer():
    """Viewer HTML with one-click language toggle AND one-click PDF downloads.

    Both PDFs are base64-embedded inside the HTML (self-contained single file).
    A click handler converts the base64 to a Blob at tap time, because data: URLs
    cannot be downloaded on iOS Safari / Android Chrome (download attribute ignored).
    Layers: iOS / in-app webview -> Web Share sheet (Save to Files); otherwise
    Blob URL + <a download> (desktop, Android Chrome, modern Safari); a small toast
    guides the user when the host webview blocks downloads.
    """
    import base64
    pdfs = {}
    for lang, fn in [("en", "circle-reasons-en.pdf"), ("zh", "circle-reasons-zh.pdf")]:
        with open(os.path.join(ROOT, fn), "rb") as fp:
            pdfs[lang] = (fn, base64.b64encode(fp.read()).decode("ascii"))
    dl_icon = ('<svg viewBox="0 0 16 16" width="12" height="13" aria-hidden="true">'
               '<path d="M8 1.6v8.1M4.7 6.6 8 9.9l3.3-3.3M2.7 13.6h10.6" fill="none" stroke="currentColor" '
               'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    links = (
        f'<a class="dl" href="data:application/pdf;base64,{pdfs["en"][1]}" download="{pdfs["en"][0]}" '
        f'data-file="{pdfs["en"][0]}" aria-label="Download English PDF (4 pages A4)">{dl_icon}English PDF</a>'
        f'<a class="dl" href="data:application/pdf;base64,{pdfs["zh"][1]}" download="{pdfs["zh"][0]}" '
        f'data-file="{pdfs["zh"][0]}" aria-label="下載中文 PDF（4 頁 A4）">{dl_icon}中文 PDF</a>'
    )
    css = css_for("") + """
/* ---------- screen viewer ---------- */
body { padding: 26px 0 46px; background: #E7E1D6; }
.page { box-shadow: 0 14px 40px -18px rgba(28, 26, 23, .32); }
.topbar { width: 210mm; margin: 0 auto 14px; display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.topbar .t { font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-size: 19pt; letter-spacing: .06em; color: #66101F;
  text-transform: uppercase; line-height: 1; white-space: nowrap; }
.topbar .t .tzh { display: none; font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", serif; font-weight: 900;
  font-size: .84em; letter-spacing: .12em; text-transform: none; }
body[data-lang="zh"] .topbar .t .ten { display: none; }
body[data-lang="zh"] .topbar .t .tzh { display: inline; }
.tools { display: flex; align-items: center; gap: 8px; }
.tabs { display: flex; gap: 6px; }
.tab { border: 1px solid #DDD6C8; background: #FFFFFF; color: #66101F; padding: 7px 16px; font-size: 10.5pt; cursor: pointer;
  font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif; font-weight: 600; line-height: 1; }
.tab.on { background: #66101F; border-color: #66101F; color: #FFFFFF; }
.tools .sep { width: 1px; height: 24px; background: #DDD6C8; margin: 0 2px; flex: 0 0 auto; }
.dl { display: inline-flex; align-items: center; gap: 6px; border: 1px solid #66101F; background: #FFFFFF; color: #66101F;
  padding: 7px 12px; font-size: 10pt; font-weight: 700; font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif;
  text-decoration: none; line-height: 1; white-space: nowrap; cursor: pointer; -webkit-tap-highlight-color: transparent; touch-action: manipulation; }
.dl svg { flex: 0 0 auto; }
.dl:hover, .dl:focus-visible, .dl:active { background: #66101F; color: #FFFFFF; outline: none; }
.dl:active { transform: translateY(1px); }
.toast { position: fixed; left: 50%; bottom: 24px; transform: translate(-50%, 10px); max-width: 86vw; background: #1C1A17; color: #F4F0E7;
  font-size: 9.6pt; line-height: 1.4; padding: 9px 14px; text-align: center; opacity: 0; pointer-events: none;
  transition: opacity .18s ease, transform .18s ease; z-index: 99; }
.toast.show { opacity: .95; transform: translate(-50%, 0); }
.wrap[data-lang="en"] .zh-wrap, .wrap[data-lang="zh"] .en-wrap { display: none; }
@media print { .topbar, .toast { display: none; } body { padding: 0; background: #F4F0E7; } .page { box-shadow: none; } }

/* ---------- mobile / narrow screens: reflow to one column, natural reading size ---------- */
@media screen and (max-width: 860px) {
  html, body { background: #F4F0E7; }
  body { padding: 0; -webkit-text-size-adjust: 100%; }
  .topbar { position: sticky; top: 0; z-index: 20; width: auto; margin: 0; padding: 10px 14px;
    background: #F4F0E7; border-bottom: 1px solid #DDD6C8; gap: 10px; }
  .topbar .t { flex: 1 1 auto; min-width: 0; font-size: 13.5pt; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .tab { padding: 8px 13px; font-size: 10pt; }
  .dl { padding: 8px 11px; font-size: 9.5pt; gap: 5px; }
  .page { width: 100%; height: auto; margin: 0; padding: 0; overflow: visible; box-shadow: none; background: transparent; display: block; }
  .mast { padding: 10px 14px; }
  .mast img { height: 46px; }
  .tblock { padding: 12px 14px 10px; margin-bottom: 0; align-items: center; }
  h1.en { font-size: 21pt; margin: 0; }
  h1.zh { font-size: 17pt; margin: 0; }
  .tblock .pg { font-size: 15pt; padding-bottom: 0; }
  .grid { display: flex; flex-direction: column; gap: 12px; padding: 12px 12px 6px; }
  .card { padding: 14px 14px 13px; box-shadow: 0 6px 16px -12px rgba(28, 26, 23, .30); }
  .chead { gap: 10px; padding-bottom: 9px; }
  .num { font-size: 19pt; min-width: 26px; }
  .kw.enkw { font-size: 15pt; }
  .kw.zhkw { font-size: 15pt; }
  .fig { flex: none; height: auto; margin: 8px 0 4px; }
  .fig svg { width: 100%; height: auto; max-height: none; }
  .fcap { font-size: 9.6pt; margin: 2px 0 10px; }
  .reasons { gap: 9px; }
  .reasons li { padding-left: 10px; }
  .rmain { font-size: 11.2pt; line-height: 1.36; }
  .rform { font-size: 10pt; }
  .pfoot { margin: 0; padding: 12px 14px 22px; border-top: 0; }
  .pfoot img { height: 26px; }
}
/* phones: drop the series title, keep controls in one tidy row (tabs left, PDF buttons right) */
@media screen and (max-width: 640px) {
  .topbar .t { display: none; }
  .tools { width: 100%; justify-content: space-between; gap: 6px; }
  .tools .sep { display: none; }
}
@media screen and (max-width: 400px) {
  .topbar { padding: 9px 12px; gap: 8px; }
  .tab { padding: 8px 11px; font-size: 9.5pt; }
  .dl { padding: 8px 9px; font-size: 9pt; gap: 4px; }
  .dl svg { width: 11px; height: 12px; }
  h1.en { font-size: 19pt; }
  .kw.enkw { font-size: 14pt; }
  .rmain { font-size: 10.8pt; }
}
"""
    script = """<script>
(function () {
  var w = document.querySelector('.wrap');
  document.querySelectorAll('.tab').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); w.dataset.lang = b.dataset.lang;
      document.body.dataset.lang = b.dataset.lang;
      window.scrollTo({ top: 0 });
    });
  });

  var toast = document.getElementById('toast');
  var toastTimer = null;
  function say(msg) {
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 4500);
  }

  var ua = navigator.userAgent || '';
  var isIOS = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var inApp = /MicroMessenger|WeChat|Instagram|FBAN|FBAV|Line\\/|WorkBuddy|WebView|; wv\\)/i.test(ua);

  function base64ToBlob(b64) {
    var bin = atob(b64), n = bin.length, bytes = new Uint8Array(n);
    for (var i = 0; i < n; i++) { bytes[i] = bin.charCodeAt(i); }
    return new Blob([bytes], { type: 'application/pdf' });
  }

  function blobDownload(blob, name, zh, isIOS) {
    var url = URL.createObjectURL(blob);
    var t = document.createElement('a');
    t.href = url; t.download = name; t.rel = 'noopener';
    t.style.display = 'none';
    document.body.appendChild(t);
    t.click();
    document.body.removeChild(t);
    setTimeout(function () { URL.revokeObjectURL(url); }, 180000);
    say(zh ? 'PDF 下載中… 如沒反應，請用 Safari／Chrome 開啟此頁再按'
           : 'Downloading PDF… if nothing happens, open this page in Safari / Chrome and tap again');
  }

  function savePdf(a, ev) {
    ev.preventDefault();
    var href = a.getAttribute('href') || '';
    var comma = href.indexOf(',');
    if (comma < 0) { window.location.href = href; return; }
    var name = a.getAttribute('data-file') || a.getAttribute('download') || 'document.pdf';
    var zh = (w.dataset.lang === 'zh');
    var blob;
    try {
      blob = base64ToBlob(href.slice(comma + 1));
    } catch (e) {
      say(zh ? '下載失敗，請用 Safari／Chrome 開啟此頁再試' : 'Download failed — open this page in Safari / Chrome and retry');
      return;
    }
    // iPhone / iPad / in-app webviews: native share sheet (Save to Files / Books) is the reliable route
    try {
      if ((isIOS || inApp) && typeof File === 'function' && navigator.canShare && typeof navigator.share === 'function') {
        var file = new File([blob], name, { type: 'application/pdf' });
        if (navigator.canShare({ files: [file] })) {
          navigator.share({ files: [file], title: name }).catch(function (err) {
            if (err && err.name === 'AbortError') { return; }
            blobDownload(blob, name, zh, isIOS);
          });
          return;
        }
      }
    } catch (e) { /* fall through to blob download */ }
    blobDownload(blob, name, zh, isIOS);
  }

  document.querySelectorAll('a.dl').forEach(function (a) {
    a.addEventListener('click', function (ev) { savePdf(a, ev); });
  });
})();
</script>"""
    html = (
        '<!doctype html>\n<html lang="zh-Hant">\n<head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>圓的基本性質 · 關鍵字 → Reason｜數尖 Math Gym</title>'
        f'<style>{css}</style></head>\n<body data-lang="en">\n'
        f'<div class="topbar">\n  <div class="t"><span class="ten">{DECK_TITLE[0]}</span><span class="tzh">{DECK_TITLE[1]}</span></div>\n'
        '  <div class="tools">\n'
        '    <div class="tabs">\n'
        '      <button class="tab on" data-lang="en">English</button>\n'
        '      <button class="tab" data-lang="zh">中文</button>\n'
        '    </div>\n    <span class="sep"></span>\n'
        f'    {links}\n'
        '  </div>\n</div>\n'
        '<div class="wrap" data-lang="en">\n'
        f'  <div class="en-wrap">{pages_html("en", "")}</div>\n'
        f'  <div class="zh-wrap">{pages_html("zh", "")}</div>\n'
        '</div>\n'
        '<div class="toast" id="toast" role="status" aria-live="polite"></div>\n'
        + script + '\n</body></html>'
    )
    with open(os.path.join(ROOT, "circle-reasons.html"), "w", encoding="utf-8") as fp:
        fp.write(html)

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def to_pdf(src_html, out_pdf):
    url = "file:///" + src_html.replace("\\", "/")
    profile = os.path.join(BUILD, "chrome-profile")
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
           f"--user-data-dir={profile}", "--no-pdf-header-footer",
           "--print-to-pdf-no-header",
           f"--print-to-pdf={out_pdf}", url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not os.path.exists(out_pdf):
        print("PDF FAILED", r.returncode, r.stderr[-800:])
        sys.exit(1)

if __name__ == "__main__":
    build_standalone("en", "Properties of Circles - Keyword to Reason (Brand edition)")
    build_standalone("zh", "圓的基本性質 - 關鍵字 → Reason（品牌版）")

    for lang, name in [("en", "circle-reasons-en.pdf"), ("zh", "circle-reasons-zh.pdf")]:
        to_pdf(os.path.join(BUILD, f"{lang}.html"), os.path.join(ROOT, name))

    # viewer embeds both freshly printed PDFs as base64 download buttons -> build after to_pdf
    build_viewer()

    import pymupdf
    for lang, stem in [("en", "circle-reasons-en"), ("zh", "circle-reasons-zh")]:
        doc = pymupdf.open(os.path.join(ROOT, stem + ".pdf"))
        print(stem, "pages:", len(doc), "fonts:", sorted({f[3] for f in doc[0].get_fonts(full=True)}))
        for i, pg in enumerate(doc):
            pg.get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0)).save(os.path.join(ROOT, f"{stem}-{i+1}.png"))
            pg.get_pixmap(matrix=pymupdf.Matrix(4.0, 4.0)).save(os.path.join(BUILD, f"{stem}-p{i+1}-4x.png"))
