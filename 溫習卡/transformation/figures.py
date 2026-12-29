# -*- coding: utf-8 -*-
"""Graph figures for the Transformations of Graphs revision cards (Math Gym brand).

Every graph is plotted from explicit functions on a shared coordinate frame so
the same curve y = f(x) appears on every card (only the transformation changes).
Every card is a single panel on viewBox 0 0 340 224; the four scaling cards
(k f(x) and f(kx), each for k > 1 and 0 < k < 1) share the same frame so the
fixed / moving intercepts are easy to compare.
"""
import math

W, H = 340, 224
OX, OY, U = 170, 112, 20
DOM = (-4.4, 4.4)


def f0(x):
    """The shared base curve: a gentle cubic with one local max and one min."""
    return 0.07 * x ** 3 - 0.75 * x + 0.2


def fmax():
    return f0(-1.8898)


def fmin():
    return f0(1.8898)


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


def f1(v):
    return "%.1f" % v


def px(x, y, ox=OX, oy=OY, u=U):
    return (ox + x * u, oy - y * u)


# ---------- svg primitives ----------
def s_line(p, q, cls="ax"):
    return (f'<line x1="{f1(p[0])}" y1="{f1(p[1])}" x2="{f1(q[0])}" y2="{f1(q[1])}" '
            f'class="{cls}"/>')


def arrow(p, q, cls="arr", hcls="arrh", size=7.4, half=3.2, both=False):
    d = norm(sub(q, p))

    def head(tip, dv):
        base = sub(tip, mul(dv, size))
        n = (-dv[1], dv[0])
        pts = [tip, add(base, mul(n, half)), sub(base, mul(n, half))]
        return ('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) +
                f'" class="{hcls}"/>')

    a = add(p, mul(d, size * 0.8))
    b = sub(q, mul(d, size * 0.8))
    out = s_line(a, b, cls) + head(q, d)
    if both:
        out += head(p, (-d[0], -d[1]))
    return out


def qarrow(P, C, Q, cls="arr", hcls="arrh", size=8.0, half=3.3):
    """Quadratic Bezier arrow P -> Q with control C; head at Q along tangent C->Q."""
    d = norm(sub(Q, C))
    tip = Q
    base = sub(tip, mul(d, size))
    n = (-d[1], d[0])
    pts = [tip, add(base, mul(n, half)), sub(base, mul(n, half))]
    path = (f'<path d="M{P[0]:.1f},{P[1]:.1f} Q{C[0]:.1f},{C[1]:.1f} '
            f'{Q[0]:.1f},{Q[1]:.1f}" class="{cls}" style="fill:none"/>')
    head = '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" class="{hcls}"/>'
    return path + head


def orbit(cx, cy, rx, ry, gap0=28, gap1=-22, size=7.2, half=2.9, cls="arr", hcls="arrh", n=72):
    """Loop arrow circling an axis: an ellipse around (cx, cy) with an open gap on the
    right where the arrowhead sits (drawn clockwise on screen)."""
    a0, a1 = math.radians(gap0), math.radians(360 + gap1)
    pts = [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n))
           for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    path = f'<path d="{d}" class="{cls}" style="fill:none"/>'
    t = a1
    tx, ty = -rx * math.sin(t), ry * math.cos(t)
    L = math.hypot(tx, ty) or 1.0
    ux, uy = tx / L, ty / L
    tip = pts[-1]
    base = (tip[0] - ux * size, tip[1] - uy * size)
    nx, ny = -uy, ux
    p1 = (base[0] + nx * half, base[1] + ny * half)
    p2 = (base[0] - nx * half, base[1] - ny * half)
    head = ('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in (tip, p1, p2)) +
            f'" class="{hcls}"/>')
    return path + head


def curve(fn, a, b, cls, ox=OX, oy=OY, u=U, n=160):
    pts = []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        pts.append(px(x, fn(x), ox, oy, u))
    d = "M" + " L".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)
    return f'<path d="{d}" class="{cls}"/>'


def txt(x, y, s, cls="glbl", anchor="start"):
    return f'<text x="{f1(x)}" y="{f1(y)}" class="{cls}" text-anchor="{anchor}">{s}</text>'


def axes(ox=OX, oy=OY, xl=12, xr=334, yt=8, yb=216, show_o=True, o_bg=False):
    out = arrow((xl, oy), (xr, oy), "ax", "axh", 8, 3.4)
    out += arrow((ox, yb), (ox, yt), "ax", "axh", 8, 3.4)
    out += f'<text x="{xr - 1}" y="{oy + 17}" class="axt" text-anchor="end">x</text>'
    out += f'<text x="{ox + 10}" y="{yt + 9}" class="axt">y</text>'
    if show_o:
        if o_bg:
            # small white knockout under the O so a passing curve never covers it
            out += (f'<ellipse cx="{ox - 12.5:.1f}" cy="{oy + 10.5:.1f}" rx="7.6" ry="7.2" '
                    f'fill="#FFFFFF"/>')
        out += f'<text x="{ox - 7}" y="{oy + 15}" class="axto" text-anchor="end">O</text>'
    return out


def o_mark(ox=OX, oy=OY):
    """Origin label drawn ON TOP of curves with a small white knockout so it is never covered."""
    return (f'<ellipse cx="{ox - 12.5:.1f}" cy="{oy + 9.5:.1f}" rx="9.2" ry="8.6" fill="#FFFFFF"/>'
            f'<text x="{ox - 7}" y="{oy + 15}" class="axto" text-anchor="end">O</text>')


def legend(x, y, items, gap=16.5):
    """items: list of (style_cls, label). style_cls in gd / gi / gc / dashline."""
    out = ""
    for i, (cls, label) in enumerate(items):
        yy = y + i * gap
        if cls == "dashline":
            out += f'<line x1="{x}" y1="{yy - 4}" x2="{x + 17}" y2="{yy - 4}" class="gd"/>'
        else:
            out += f'<line x1="{x}" y1="{yy - 4}" x2="{x + 17}" y2="{yy - 4}" class="{cls}" style="stroke-dasharray:none"/>'
        out += txt(x + 23, yy, label, "glbl")
    return out


def svg(body, vb="0 0 340 224"):
    return (f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'preserveAspectRatio="xMidYMid meet"><g>{body}</g></svg>')


def dot(p, cls="gdot"):
    return f'<circle cx="{f1(p[0])}" cy="{f1(p[1])}" r="3.1" class="{cls}"/>'


# =====================================================================
# 01  f(x) + k : translated upwards by k units
# =====================================================================
def fig01_up():
    k = 1.45
    b = axes(show_o=False)
    b += curve(f0, *DOM, "gd")
    b += curve(lambda x: f0(x) + k, *DOM, "gc")
    for x in (-2.85, 1.15):
        p, q = px(x, f0(x)), px(x, f0(x) + k)
        b += arrow(p, q, "arr", "arrh", 8, 3.3)
    p = px(-2.85, f0(-2.85) + k / 2)
    b += txt(p[0] + 9, p[1] + 1, "k", "glbl w")
    # curve labels sit right beside each curve's right-hand end
    ex = px(DOM[1], 0)[0]
    b += txt(ex + 6, px(0, f0(DOM[1]))[1] + 4, "y = f(x)", "glbl")
    b += txt(ex + 6, px(0, f0(DOM[1]) + k)[1] + 4, "y = g(x)", "glbl w")
    b += o_mark()
    return svg(b)


# =====================================================================
# 02  f(x) - k : translated downwards by k units
# =====================================================================
def fig02_down():
    k = 1.45
    b = axes(show_o=False)
    b += curve(f0, *DOM, "gd")
    b += curve(lambda x: f0(x) - k, *DOM, "gc")
    for x in (-2.55, 1.45):
        p, q = px(x, f0(x)), px(x, f0(x) - k)
        b += arrow(p, q, "arr", "arrh", 8, 3.3)
    p = px(-2.55, f0(-2.55) - k / 2)
    b += txt(p[0] + 9, p[1] + 1, "k", "glbl w")
    ex = px(DOM[1], 0)[0]
    b += txt(ex + 6, px(0, f0(DOM[1]))[1] + 4, "y = f(x)", "glbl")
    b += txt(ex + 6, px(0, f0(DOM[1]) - k)[1] + 4, "y = g(x)", "glbl w")
    b += o_mark()
    return svg(b)


# =====================================================================
# 03  f(x + k) : translated to the left by k units
# =====================================================================
def fig03_left():
    k = 1.7
    b = axes(show_o=False)
    b += curve(f0, *DOM, "gd")
    b += curve(lambda x: f0(x + k), DOM[0] - k, DOM[1] - k, "gc")
    for y in (1.15, 0.35):
        xs = [DOM[0] + i * 0.005 for i in range(1761)]
        xb = min(xs, key=lambda x: abs(f0(x) - y))
        p, q = px(xb, f0(xb)), px(xb - k, y)
        b += arrow(p, q, "arr", "arrh", 8, 3.3)
        if y > 1:
            mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            b += txt(mid[0], mid[1] - 10, "k", "glbl w")
    b += txt(224, 40, "y = g(x)", "glbl w", "end")
    b += txt(px(DOM[1], 0)[0] + 6, px(0, f0(DOM[1]))[1] + 4, "y = f(x)", "glbl")
    b += o_mark()
    return svg(b)


# =====================================================================
# 04  f(x - k) : translated to the right by k units
# =====================================================================
def fig04_right():
    k = 1.7
    b = axes(show_o=False)
    b += curve(f0, *DOM, "gd")
    b += curve(lambda x: f0(x - k), DOM[0] + k, DOM[1] + k, "gc")
    for y in (1.15, 0.35):
        xs = [DOM[0] + i * 0.005 for i in range(1761)]
        xb = min(xs, key=lambda x: abs(f0(x) - y))
        p, q = px(xb, y), px(xb + k, y)
        b += arrow(p, q, "arr", "arrh", 8, 3.3)
        if y > 1:
            mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            b += txt(mid[0], mid[1] - 10, "k", "glbl w")
    b += txt(80, 176, "y = f(x)", "glbl", "middle")
    b += txt(286, 42, "y = g(x)", "glbl w", "end")
    b += o_mark()
    return svg(b)


# =====================================================================
# 05  -f(x) : reflected with respect to the x-axis   (f(x) = x^2 + 2)
# =====================================================================
def fig05_refx():
    ux, uy = 22, 10

    def f(x):
        return x * x + 2

    def P(x, y):
        return (OX + ux * x, OY - uy * y)

    b = axes(show_o=False)
    for fn, cls in ((f, "gd"), (lambda x: -f(x), "gc")):
        pts = [P(-2.0 + 4.0 * i / 120, fn(-2.0 + 4.0 * i / 120)) for i in range(121)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        b += f'<path d="{d}" class="{cls}"/>'
    # loop arrow circling the x-axis (flip about the x-axis)
    b += orbit(303, OY, 8.5, 20.0, size=7.6, half=3.0)
    er = P(2.0, f(2.0)); eb = P(2.0, -f(2.0))
    b += txt(er[0] + 6, er[1] + 4, "y = f(x)", "glbl")
    b += txt(eb[0] + 6, eb[1] + 4, "y = g(x)", "glbl w")
    b += o_mark()
    return svg(b)


# =====================================================================
# 06  f(-x) : reflected with respect to the y-axis   (f(x) = 2^x)
# =====================================================================
def fig06_refy():
    ux, uy, oy = 24, 17, 158

    def f(x):
        return 2.0 ** x

    def P(x, y):
        return (OX + ux * x, oy - uy * y)

    b = axes(ox=OX, oy=oy, xl=12, xr=334, yt=8, yb=214, show_o=False)
    for fn, cls in ((f, "gd"), (lambda x: f(-x), "gc")):
        pts = [P(-2.0 + 4.0 * i / 120, fn(-2.0 + 4.0 * i / 120)) for i in range(121)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        b += f'<path d="{d}" class="{cls}"/>'
    # small loop arrow around the y-axis (flip about the y-axis)
    b += orbit(OX, 96, 23.0, 8.0, size=7.2, half=2.9)
    er, el = P(2.0, f(2.0)), P(-2.0, f(2.0))
    b += txt(er[0] + 6, er[1] + 4, "y = f(x)", "glbl")
    b += txt(el[0] - 6, el[1] + 4, "y = g(x)", "glbl w", "end")
    b += o_mark(OX, oy)
    return svg(b)


# =====================================================================
# 07-10  scaling of f(x) = 4 - x^2, one panel per card
#        07 k f(x), k > 1    (k = 2)   x-intercepts fixed; y-intercept 4 -> 4k
#        08 k f(x), 0 < k < 1 (k = 0.5)
#        09 f(kx), k > 1     (k = 2)   y-intercept fixed; x-intercepts +-2 -> +-2/k
#        10 f(kx), 0 < k < 1 (k = 0.5)
# =====================================================================
SOX, SOY, SUX, SUY = 170, 158, 27, 11.5


def _ring(p, cls="gring", r=3.4):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" class="{cls}"/>'


def _dot(p, cls="gdot", r=3.2):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" class="{cls}"/>'


def _quad(x):
    return 4.0 - x * x


def _qp(x, y):
    return (SOX + SUX * x, SOY - SUY * y)


def _qpath(fn, x0, x1, cls, n=160):
    pts = [_qp(x0 + (x1 - x0) * i / n, fn(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<path d="{d}" class="{cls}"/>'


def _qpanel():
    return axes(SOX, SOY, 12, 334, 8, 216, show_o=False)


def _qend():
    b = legend(26, 34, [("gd", "y = f(x)"), ("gc", "y = g(x)")], gap=16.5)
    b += o_mark(SOX, SOY)
    return b


def _arc_arrow(p, C, q, gap=5.5, size=8.0, half=3.2):
    """Curved arrow p -> q around control C, pulled back from both markers."""
    P1 = add(p, mul(norm(sub(C, p)), gap))
    Q1 = add(q, mul(norm(sub(C, q)), gap))
    return qarrow(P1, C, Q1, "arr", "arrh", size, half)


def _scale_y(k):
    """k f(x): y-intercept moves 4 -> 4k, x-intercepts stay at +-2."""
    b = _qpanel()
    b += _qpath(_quad, -2.9, 2.9, "gd")
    xm = math.sqrt(4.0 + 5.0 / k)
    b += _qpath(lambda x: k * _quad(x), -xm, xm, "gc")
    p0, q0 = _qp(0.0, 4.0), _qp(0.0, 4.0 * k)
    # small curved arrow beside the y-axis (never on top of the axis)
    if k > 1:
        b += _arc_arrow(p0, (SOX + 13, 90), q0, gap=5.5)
    else:
        b += _arc_arrow(p0, (SOX + 13, 118), q0, gap=6.2)
    for xi in (-2.0, 2.0):
        b += _ring(_qp(xi, 0.0))
    b += _ring(_qp(0.0, 4.0), "gold", 3.2)
    b += _dot(_qp(0.0, 4.0 * k))
    b += _qend()
    return svg(b)


def fig07_scaley_big():
    return _scale_y(2.0)


def fig08_scaley_small():
    return _scale_y(0.5)


def _scale_x(k):
    """f(kx): x-intercepts move +-2 -> +-2/k, y-intercept stays at 4."""
    b = _qpanel()
    b += _qpath(_quad, -2.9, 2.9, "gd")
    xm = min(5.3, math.sqrt(9.0) / k)
    b += _qpath(lambda x: _quad(k * x), -xm, xm, "gc")
    # one curved arrow under the x-axis: old x-intercept (+2) -> new (+2/k)
    a0, a1 = _qp(2.0, 0.0), _qp(2.0 / k, 0.0)
    if k > 1:
        b += _arc_arrow(a0, ((a0[0] + a1[0]) / 2, a0[1] + 12), a1, gap=5.5)
    else:
        b += _arc_arrow(a0, ((a0[0] + a1[0]) / 2, a0[1] + 14), a1, gap=5.5)
    b += _ring(_qp(0.0, 4.0))
    for sgn in (-1.0, 1.0):
        b += _ring(_qp(sgn * 2.0, 0.0), "gold", 3.2)
        b += _dot(_qp(sgn * 2.0 / k, 0.0), "gdot", 3.0)
    b += _qend()
    return svg(b)


def fig09_scalex_big():
    return _scale_x(2.0)


def fig10_scalex_small():
    return _scale_x(0.5)


# =====================================================================
# 09  y = a sin bx : amplitude |a|, period 360°/b
# =====================================================================
SX = 0.70
SY = 19.0
TOX, TOY = 52, 116


def _trig_axes():
    b = axes(TOX, TOY, 30, 330, 10, 214, show_o=False)
    for deg in (90, 180, 270, 360):
        X = TOX + deg * SX
        b += s_line((X, TOY - 3), (X, TOY + 3), "tickm")
    return b


def _trig_path(fn, a=0.0, b=360.0, n=180, cls="gc"):
    pts = []
    for i in range(n + 1):
        deg = a + (b - a) * i / n
        pts.append((TOX + deg * SX, TOY - fn(deg) * SY))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="{d}" class="{cls}"/>'


def _period_bracket(deg0, deg1, yb=38, guide_right=True):
    x0, x1 = TOX + deg0 * SX, TOX + deg1 * SX
    out = ""
    if guide_right:
        out += s_line((x1, yb), (x1, TOY - 2), "guide")
    out += arrow((x0 + 1, yb), (x1 - 1, yb), "arr", "arrh", 6.8, 2.9, both=True)
    out += txt((x0 + x1) / 2, yb - 9, "%d°/b" % (deg1 - deg0), "glbl w", "middle")
    return out


def fig11_sin():
    b = _trig_axes()
    b += _trig_path(lambda d: 2.0 * math.sin(math.radians(d)))
    xa, ya = TOX + 90 * SX, TOY - 2.0 * SY
    b += arrow((xa, TOY - 1), (xa, ya + 1), "arr", "arrh", 6.8, 2.9, both=True)
    b += txt(xa, ya - 15, "|a|", "glbl w", "middle")
    b += _period_bracket(0, 360, yb=38)
    b += o_mark(TOX, TOY)
    return svg(b)


def fig12_cos():
    b = _trig_axes()
    b += _trig_path(lambda d: 2.0 * math.cos(math.radians(d)))
    xa, ya = TOX + 360 * SX, TOY - 2.0 * SY
    b += arrow((xa, TOY - 1), (xa, ya + 1), "arr", "arrh", 6.8, 2.9, both=True)
    b += txt(xa, ya - 15, "|a|", "glbl w", "middle")
    b += _period_bracket(0, 360, yb=38, guide_right=False)
    b += o_mark(TOX, TOY)
    return svg(b)


def fig13_tan():
    b = _trig_axes()
    clip = 3.3
    phi = math.degrees(math.atan(1.0 / clip))
    for d0, d1 in ((0.0, 90 - phi), (90 + phi, 270 - phi), (270 + phi, 360.0)):
        b += _trig_path(lambda d: math.tan(math.radians(d)), d0, d1, n=121)
    for deg in (90, 270):
        X = TOX + deg * SX
        b += s_line((X, 38), (X, 206), "guide")
    x0, x1 = TOX + 90 * SX, TOX + 270 * SX
    b += arrow((x0 + 1, 38), (x1 - 1, 38), "arr", "arrh", 6.8, 2.9, both=True)
    b += txt((x0 + x1) / 2, 29, "180°/b", "glbl w", "middle")
    b += o_mark(TOX, TOY)
    return svg(b)


FIGS = [fig01_up, fig02_down, fig03_left, fig04_right, fig05_refx, fig06_refy,
        fig07_scaley_big, fig08_scaley_small, fig09_scalex_big, fig10_scalex_small,
        fig11_sin, fig12_cos, fig13_tan]


if __name__ == "__main__":
    for i, fn in enumerate(FIGS, 1):
        print(i, fn.__name__, len(fn()))
