# -*- coding: utf-8 -*-
"""Vector (SVG) typesetting for the formulas that contain a square root.

Why: browsers' native MathML and CSS border tricks both draw the vinculum as a
separate hairline rule that does not match the radical glyph's own arm
(thickness 1px vs 0.065 em) and sits a hair too high/low - at card sizes this
reads as a "line glued on top of a tick".  Real math typesetters (Word / OMML)
use the Cambria Math radical variants and continue the glyph's own 0.065 em
top arm as the vinculum, with the OpenType MATH gaps.

This module does the same thing explicitly: it takes the real Cambria Math
radical variant outlines (glyph names 'radical', 'glyph03493' ...) plus the
real Segoe UI / Cambria glyph outlines from the installed fonts, lays the
expression out with the OpenType MATH constants (AxisHeight, fraction shifts,
RadicalDisplayStyleVerticalGap ...) and returns one inline SVG sized in em, so
the result is identical in every browser, scales with font-size, prints as
pure vector paths (no Type3, no webfont), and the radical is a single
continuous silhouette (glyph arm + same-thickness continuation).
"""
import os

from fontTools.ttLib import TTFont, TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen

WIN_FONTS = r"C:\Windows\Fonts"
UP = 2048

# OpenType MATH constants of Cambria Math (font units) -> em
_AXIS = 585 / UP                 # AxisHeight
_FT = 133 / UP                   # FractionRuleThickness == RadicalRuleThickness
_SHIFT_UP = 1550 / UP            # FractionNumeratorDisplayStyleShiftUp
_SHIFT_DOWN = 1370 / UP          # FractionDenominatorDisplayStyleShiftDown
_RAD_GAP = 345 / UP              # RadicalDisplayStyleVerticalGap
_GAP = 133 / UP                  # FractionNumeratorGapMin / DenominatorGapMin
_F_PAD = 0.10                    # fraction bar overhang each side
_R_PAD = 0.10                    # rule overhang right of radicand


class Face:
    def __init__(self, font):
        self.f = font
        self.gs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.hmtx = font["hmtx"]
        self.upem = font["head"].unitsPerEm

    def gname(self, ch):
        return self.cmap[ord(ch)]

    def glyph(self, gname, size=1.0, x=0.0, y=0.0):
        """Outline of glyph at (x, y=baseline), y-down page coordinates, em units.
        Returns (path_d, advance, left, top, right, bottom)."""
        s = size / self.upem
        pen = SVGPathPen(self.gs, ntos=lambda v: ("%.3f" % v).rstrip("0").rstrip("."))
        self.gs[gname].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        adv = self.hmtx[gname][0] * s
        bp = BoundsPen(self.gs)
        self.gs[gname].draw(bp)
        if bp.bounds is None:
            bb = (x, y, x, y)
        else:
            x0, y0, x1, y1 = bp.bounds
            bb = (x + x0 * s, y - y1 * s, x + x1 * s, y - y0 * s)
        return pen.getCommands(), adv, bb

    def points(self, gname):
        pen = RecordingPen()
        self.gs[gname].draw(pen)
        pts = []
        for op, args in pen.value:
            for p in args:
                if isinstance(p, tuple):
                    pts.append(p)
        return pts


def _load():
    col = TTCollection(os.path.join(WIN_FONTS, "cambria.ttc"))
    cambria = Face(col.fonts[0])
    cambria_math = Face(col.fonts[1])
    cambria_bi = Face(TTFont(os.path.join(WIN_FONTS, "cambriaz.ttf")))
    segoe = Face(TTFont(os.path.join(WIN_FONTS, "segoeui.ttf")))
    return cambria, cambria_math, cambria_bi, segoe


CAMBRIA, CMATH, CBI, SEGOE = _load()

# interior geometry of the em box: Cambria has overshoot; x-height for the
# vertically centred big parentheses uses AxisHeight (see _AXIS).
_BIG_PH = 1.98                    # target ink height of big parentheses (em)


def _radical_variants():
    """[(glyph, adv, yMax, desc, arm_start, arm_end, arm_thick)] in em."""
    out = []
    for gn in ("radical", "glyph03493", "glyph03495", "glyph03496", "glyph03497", "glyph03498"):
        pts = CMATH.points(gn)
        adv = CMATH.hmtx[gn][0] / UP
        ymax = max(y for _, y in pts)
        ymin = min(y for _, y in pts)
        top_pts = [p for p in pts if p[1] == ymax]
        arm_start = min(x for x, _ in top_pts) / UP
        arm_end = max(x for x, _ in top_pts) / UP
        # bottom edge of the horizontal arm = highest y below ymax on the far right
        right_x = max(x for x, _ in pts)
        col_ys = sorted({y for x, y in pts if x == right_x and y < ymax})
        arm_bottom = col_ys[-1] if col_ys else ymax - 133
        out.append(dict(gn=gn, adv=adv, ymax=ymax / UP, desc=-ymin / UP,
                        arm_start=arm_start, arm_end=arm_end,
                        thick=(ymax - arm_bottom) / UP))
    return out


_RADS = _radical_variants()


class Node:
    """Positioned drawing: svg fragment in local coordinates (baseline y=0, x from 0)
    plus ink extents (top negative, bottom positive)."""

    def __init__(self, frag, w, top, bot):
        self.frag, self.w, self.top, self.bot = frag, w, top, bot

    def at(self, dx, dy):
        return Node('<g transform="translate(%.4f,%.4f)">%s</g>' % (dx, dy, self.frag),
                    self.w, self.top + dy, self.bot + dy)


def glyph_node(face, ch, size=1.0):
    gn = face.gname(ch)
    d, adv, (l, t, r, b) = face.glyph(gn, size)
    return Node('<path d="%s"/>' % d, adv, min(t, 0.0), max(b, 0.0)) if d else Node("", adv, 0, 0)


def run(text, face, size=1.0):
    """Horizontal run of glyphs on the baseline."""
    frags, x, top, bot = [], 0.0, 0.0, 0.0
    for ch in text:
        gn = face.gname(ch)
        d, adv, (l, t, r, b) = face.glyph(gn, size, x, 0.0)
        if d:
            frags.append('<path d="%s"/>' % d)
        x += adv
        top, bot = min(top, t), max(bot, b)
    return Node("".join(frags), x, top, bot)


def hcat(nodes):
    frags, x, top, bot = [], 0.0, 0.0, 0.0
    for n in nodes:
        frags.append(n.at(x, 0).frag)
        x += n.w
        top, bot = min(top, n.top), max(bot, n.bot)
    return Node("".join(frags), x, top, bot)


def hspace(em):
    return Node("", em, 0.0, 0.0)


def frac(num, den, pad=_F_PAD):
    """Display-style fraction: bar on the math axis; numerator / denominator keep at
    least RadicalRuleThickness gap from the bar (shift defaults are lower bounds, so
    tall numerators / deep denominators push the bar clearance open, never into it)."""
    w = max(num.w, den.w) + 2 * pad
    y_bar = -_AXIS
    bar_top, bar_bot = y_bar - _FT / 2, y_bar + _FT / 2
    bar = '<rect x="0" y="%.4f" width="%.4f" height="%.4f"/>' % (bar_top, w, _FT)
    up = max(_SHIFT_UP, num.bot + _GAP + _FT / 2)
    dn = max(_SHIFT_DOWN, -den.top + _GAP + _FT / 2)
    y_num = -_AXIS - up
    y_den = -_AXIS + dn
    n1 = num.at((w - num.w) / 2, y_num)
    n2 = den.at((w - den.w) / 2, y_den)
    return Node(bar + n1.frag + n2.frag, w,
                min(bar_top, n1.top), max(bar_bot, n2.bot))


def paren(ch, height=_BIG_PH):
    """Scale a Segoe UI parenthesis so its ink is `height` em tall and centre it on
    the math axis."""
    gn = SEGOE.gname(ch)
    bp = BoundsPen(SEGOE.gs)
    SEGOE.gs[gn].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    ink_h = (y1 - y0) / UP
    s = height / ink_h
    # target ink centre = math axis (-_AXIS)
    y_base = -_AXIS + ((y0 + y1) / 2) / UP * s
    d, adv, (l, t, r, b) = SEGOE.glyph(gn, s, 0.0, y_base)
    return Node('<path d="%s"/>' % d, adv, t, b)


def radical(content):
    """Radical around a content Node: Cambria Math radical variant + vinculum that
    continues the glyph's own top arm with the same thickness."""
    y_rt = content.top - _RAD_GAP - _FT
    chosen = None
    for v in _RADS:
        y_g = y_rt + v["ymax"]
        if y_g + v["desc"] >= content.bot - 1e-6:
            chosen = (v, y_g)
            break
    if chosen is None:
        chosen = (_RADS[-1], y_rt + _RADS[-1]["ymax"])
    v, y_g = chosen
    d, adv, (l, t, r, b) = CMATH.glyph(v["gn"], 1.0, 0.0, y_g)
    x_end = adv + content.w + _R_PAD
    rule = '<rect x="%.4f" y="%.4f" width="%.4f" height="%.4f"/>' % (
        v["arm_start"], y_rt, x_end - v["arm_start"], v["thick"])
    body = content.at(adv, 0.0)
    return Node('<path d="%s"/>' % d + rule + body.frag, x_end,
                y_rt, max(y_g + v["desc"], content.bot))


def sup(ch, dy=0.0):
    """Superscript two / three from Cambria Math (already raised in its em box)."""
    n = glyph_node(CMATH, ch, 1.0)
    return n.at(0.0, dy) if dy else n


def letter(ch):
    """Italic variable letter, Cambria Bold Italic at 1.06 em (matches .rmain i)."""
    return glyph_node(CBI, ch, 1.06)


def num(s):
    return run(s, SEGOE, 1.0)


# --------------------------------------------------------------------------
# the five radical expressions
# --------------------------------------------------------------------------
def _a_sq(power="²"):
    return hcat([letter("a"), sup(power)])


def f_ell():
    # ℓ = √( h² + (a/2)² )
    a_over_2 = frac(letter("a"), num("2"))
    inner = hcat([
        letter("h"), sup("²"), hspace(0.05), run("+", SEGOE, 1.0), hspace(0.05),
        paren("("), a_over_2, paren(")"), sup("²", -0.34),
    ])
    return radical(inner)


def f_base_area():
    # √3 / 4 · a²
    return hcat([frac(radical(num("3")), num("4")), hspace(0.20), _a_sq("²")])


def f_height():
    # √(2/3) · a
    return hcat([radical(frac(num("2"), num("3"))), hspace(0.20), letter("a")])


def f_tsa():
    # √3 · a²
    return hcat([radical(num("3")), hspace(0.22), _a_sq("²")])


def f_volume():
    # √2 / 12 · a³
    return hcat([frac(radical(num("2")), num("12")), hspace(0.20), _a_sq("³")])


def svg_html(node, cls="eq"):
    w, top, bot = node.w, node.top, node.bot
    h = bot - top
    return ('<svg class="%s" viewBox="0 %.4f %.4f %.4f" style="width:%.4fem;height:%.4fem;'
            'vertical-align:-%.4fem" xmlns="http://www.w3.org/2000/svg" fill="currentColor" '
            'role="img" aria-hidden="true">%s</svg>'
            % (cls, top, w, h, w, h, bot, node.frag))


EQ = {
    "ell": svg_html(f_ell()),
    "base_area": svg_html(f_base_area()),
    "height": svg_html(f_height()),
    "tsa": svg_html(f_tsa()),
    "volume": svg_html(f_volume()),
}


if __name__ == "__main__":
    for k, n in [("ell", f_ell()), ("base_area", f_base_area()), ("height", f_height()),
                 ("tsa", f_tsa()), ("volume", f_volume())]:
        print(k, "w=%.3f top=%.3f bot=%.3f h=%.3f" % (n.w, n.top, n.bot, n.bot - n.top))
    print("radical variants:")
    for v in _RADS:
        print("  ", {k: (round(x, 4) if isinstance(x, float) else x) for k, x in v.items()})
