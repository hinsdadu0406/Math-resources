# -*- coding: utf-8 -*-
"""Math Gym BRAND STANDARD edition — Mensuration revision cards.

10 keyword -> formula cards on 5 A4 pages (2 / 3 / 1 / 2 / 2), bilingual EN / ZH,
brand masthead with gold logo + deck title, DSE-style italic formulas,
viewer with one-click language toggle and one-click PDF download (PDFs embedded).
Based on the Math Gym F3 Mensuration notes and Oxford Junior Form 3B Chapter 10
(Mensuration III), with the hemisphere total surface area corrected to 3*pi*r^2.
"""
import math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # 溫習卡/
BUILD = os.path.join(HERE, "build")
os.makedirs(BUILD, exist_ok=True)

sys.path.insert(0, HERE)
import figures as FG

FIG = {i + 1: fn() for i, fn in enumerate(FG.FIGS)}

# ---------- content ----------
def C(n, kw_en, kw_zh, r_en, r_zh, hz=False, solo=False, narrow=False):
    return dict(n=n, fig=FIG[n], hz=hz, solo=solo, narrow=narrow,
                en=dict(kw=kw_en, reasons=r_en),
                zh=dict(kw=kw_zh, reasons=r_zh))


# length symbols use the script ell (U+2113) so l can never be read as 1
CARDS = [
    # ===== P1 · PRISM · CYLINDER =====
    C(1, "prism", "角柱體",
      [("volume = Ah", "A = base area"),
       ("total surface area = 2A + Ph", "P = perimeter of base")],
      [("體積 = Ah", "A = 底面積"),
       ("總表面面積 = 2A + Ph", "P = 底面周界")], hz=True),
    C(2, "cylinder", "圓柱",
      [("curved surface area = 2πrh", None),
       ("total surface area = 2πr² + 2πrh", None),
       ("volume = πr²h", None)],
      [("曲面面積 = 2πrh", None),
       ("總表面面積 = 2πr² + 2πrh", None),
       ("體積 = πr²h", None)], hz=True),
    # ===== P2 · PYRAMID · CONE (03, 04 side by side + 05 full width) =====
    C(3, "pyramid", "角錐體",
      [("volume = {1/3}Ah", "A = base area"),
       ("total surface area = A + lateral area", None)],
      [("體積 = {1/3}Ah", "A = 底面積"),
       ("總表面面積 = A + 側面面積總和", None)], hz=True),
    C(4, "cone", "圓錐體",
      [("curved surface area = πrℓ", None),
       ("total surface area = πr² + πrℓ", None),
       ("volume = {1/3}πr²h", None)],
      [("曲面面積 = πrℓ", None),
       ("總表面面積 = πr² + πrℓ", None),
       ("體積 = {1/3}πr²h", None)], hz=True),
    C(5, "square pyramid", "正四角錐體",
      [("volume = {1/3}a²h", None),
       ("total surface area = a² + 2aℓ", None),
       ('ℓ = <math displaystyle="true"><msqrt><msup><mi mathvariant="normal">h</mi><mn>2</mn></msup><mo>+</mo><msup><mrow><mo>(</mo><mfrac><mi mathvariant="normal">a</mi><mn>2</mn></mfrac><mo>)</mo></mrow><mn>2</mn></msup></msqrt></math>', "ℓ = slant height")],
      [("體積 = {1/3}a²h", None),
       ("總表面面積 = a² + 2aℓ", None),
       ('ℓ = <math displaystyle="true"><msqrt><msup><mi mathvariant="normal">h</mi><mn>2</mn></msup><mo>+</mo><msup><mrow><mo>(</mo><mfrac><mi mathvariant="normal">a</mi><mn>2</mn></mfrac><mo>)</mo></mrow><mn>2</mn></msup></msqrt></math>', "ℓ = 斜高")], hz=True),
    # ===== P3 · REGULAR TETRAHEDRON (one full page) =====
    C(6, "regular tetrahedron", "正四面體",
      [('base area = <math displaystyle="true"><mfrac><msqrt><mn>3</mn></msqrt><mn>4</mn></mfrac><mspace width="0.16em"/><msup><mi mathvariant="normal">a</mi><mn>2</mn></msup></math>', None),
       ('height = <math displaystyle="true"><msqrt><mfrac><mn>2</mn><mn>3</mn></mfrac></msqrt><mspace width="0.18em"/><mi mathvariant="normal">a</mi></math>', None),
       ('total surface area = <math displaystyle="true"><msqrt><mn>3</mn></msqrt><mspace width="0.2em"/><msup><mi mathvariant="normal">a</mi><mn>2</mn></msup></math>', None),
       ('volume = <math displaystyle="true"><mfrac><msqrt><mn>2</mn></msqrt><mn>12</mn></mfrac><mspace width="0.16em"/><msup><mi mathvariant="normal">a</mi><mn>3</mn></msup></math>', None)],
      [('底面積 = <math displaystyle="true"><mfrac><msqrt><mn>3</mn></msqrt><mn>4</mn></mfrac><mspace width="0.16em"/><msup><mi mathvariant="normal">a</mi><mn>2</mn></msup></math>', None),
       ('高 = <math displaystyle="true"><msqrt><mfrac><mn>2</mn><mn>3</mn></mfrac></msqrt><mspace width="0.18em"/><mi mathvariant="normal">a</mi></math>', None),
       ('總表面面積 = <math displaystyle="true"><msqrt><mn>3</mn></msqrt><mspace width="0.2em"/><msup><mi mathvariant="normal">a</mi><mn>2</mn></msup></math>', None),
       ('體積 = <math displaystyle="true"><mfrac><msqrt><mn>2</mn></msqrt><mn>12</mn></mfrac><mspace width="0.16em"/><msup><mi mathvariant="normal">a</mi><mn>3</mn></msup></math>', None)], solo=True),
    # ===== P4 · SPHERE · HEMISPHERE =====
    C(7, "sphere", "球體",
      [("total surface area = 4πr²", None),
       ("volume = {4/3}πr³", None)],
      [("總表面面積 = 4πr²", None),
       ("體積 = {4/3}πr³", None)], hz=True),
    C(8, "hemisphere", "半球體",
      [("curved surface area = 2πr²", None),
       ("total surface area = 3πr²", None),
       ("volume = {2/3}πr³", None)],
      [("曲面面積 = 2πr²", None),
       ("總表面面積 = 3πr²", None),
       ("體積 = {2/3}πr³", None)], hz=True),
    # ===== P5 · FRUSTUM · SIMILAR SOLIDS =====
    C(9, "frustum", "平截頭體",
      [("curved surface area = π(r + R)ℓ", None),
       ("total surface area = π(r + R)ℓ + πr² + πR²", None),
       ("volume = {1/3}πh(r² + rR + R²)", None)],
      [("曲面面積 = π(r + R)ℓ", None),
       ("總表面面積 = π(r + R)ℓ + πr² + πR²", None),
       ("體積 = {1/3}πh(r² + rR + R²)", None)], hz=True, narrow=True),
    C(10, "similar solids", "相似立體",
      [('{A<sub>1</sub>/A<sub>2</sub>} = <span class="bp">(</span>{ℓ<sub>1</sub>/ℓ<sub>2</sub>}<span class="bp">)</span>²', "A = total surface area"),
       ('{V<sub>1</sub>/V<sub>2</sub>} = <span class="bp">(</span>{ℓ<sub>1</sub>/ℓ<sub>2</sub>}<span class="bp">)</span>³', "V = volume")],
      [('{A<sub>1</sub>/A<sub>2</sub>} = <span class="bp">(</span>{ℓ<sub>1</sub>/ℓ<sub>2</sub>}<span class="bp">)</span>²', "A = 總表面面積"),
       ('{V<sub>1</sub>/V<sub>2</sub>} = <span class="bp">(</span>{ℓ<sub>1</sub>/ℓ<sub>2</sub>}<span class="bp">)</span>³', "V = 體積")], hz=True),
]

FAMILIES = [
    ("PRISM · CYLINDER", "柱體"),
    ("PYRAMID · CONE", "錐體"),
    ("REGULAR TETRAHEDRON", "正四面體"),
    ("SPHERE · HEMISPHERE", "球體"),
    ("FRUSTUM · SIMILAR SOLIDS", "平截頭體・相似立體"),
]
PAGE_COUNTS = [2, 3, 1, 2, 2]
NPAGES = len(FAMILIES)
assert len(CARDS) == sum(PAGE_COUNTS) == 10


# ---------- DSE-style italic math ----------
_BRACE = re.compile(r"\{((?:[^{}]|<[^>]*>)+)\}")
_RAD = re.compile(r"√\[([^\]]*)\]")


def _split_frac(body):
    """Split 'a/b' at the top-level slash (slashes inside HTML tags do not count)."""
    depth = 0
    intag = False
    idx = -1
    for k, ch in enumerate(body):
        if ch == "<":
            intag = True
        elif ch == ">":
            intag = False
        elif not intag:
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            elif ch == "/" and depth == 0:
                if idx != -1:
                    return None
                idx = k
    if idx <= 0 or idx == len(body) - 1:
        return None
    return body[:idx], body[idx + 1:]


def frac(s):
    """{a/b} -> full-size stacked fraction (numerals at 1em, bar on the math axis)."""
    def rep(m):
        sp = _split_frac(m.group(1))
        if not sp:
            return m.group(0)
        return '<span class="frac"><span>%s</span><span>%s</span></span>' % sp
    return _BRACE.sub(rep, s)


def rad(s):
    """√[...] -> radical hook with an overline covering the radicand.
    Radicands that contain a stacked fraction get a taller hook (class t2)."""
    def rep(m):
        inner = m.group(1)
        cls = "rad t2" if 'class="frac"' in inner else "rad"
        return '<span class="%s"><span class="rx">%s</span></span>' % (cls, inner)
    return _RAD.sub(rep, s)


def fmath(s):
    """Italicise variables in formulas (Cambria italic) but keep English words upright.
    Variables: any single Latin letter (or the script ell ℓ), or Latin letters inside a
    formula token (e.g. 2πrh, πrℓ, (ℓ1/ℓ2)²). Words of 2+ letters stay upright. HTML tags pass through."""
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for part in parts:
        if part.startswith("<") and part.endswith(">"):
            out.append(part)
            continue
        toks = re.split(r"(\s+)", part)
        for i, t in enumerate(toks):
            if not t or t.isspace():
                continue
            if re.fullmatch(r"[A-Za-zℓ]+", t):
                if len(t) == 1:
                    toks[i] = "<i>%s</i>" % t
            else:
                toks[i] = re.sub(r"[A-Za-zℓ]+", lambda m: "<i>%s</i>" % m.group(0), t)
        out.append("".join(toks))
    return "".join(out)


# math symbols rendered in Cambria Math (upright, crisp outlines)
_SYM = re.compile(r"([π√∠△⊥≅°²³½×→−])")


def syms(s):
    return _SYM.sub(r'<span class="sym">\1</span>', s)


_MATH = re.compile(r"<math\b[^>]*>.*?</math>", re.S)


def render(s):
    """Normal HTML formulas go through frac/fmath/syms; <math>…</math> blocks are
    native MathML (real radicals, stretchy fences) and are left untouched."""
    if not s:
        return ""
    store = []

    def keep(m):
        store.append(m.group(0))
        return "§%d§" % (len(store) - 1)

    t = _MATH.sub(keep, s)
    t = syms(fmath(rad(frac(t))))
    for i, m in enumerate(store):
        t = t.replace("§%d§" % i, m)
    return t


# ---------- HTML ----------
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

/* family title row */
.tblock { display: flex; justify-content: space-between; align-items: flex-end; padding: 2.7mm 0 2.2mm; border-bottom: 1px solid #DDD6C8; margin-bottom: 3.4mm; }
h1.en { font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-weight: 400; font-size: 26pt; letter-spacing: .055em;
  line-height: 1; color: #1C1A17; text-transform: uppercase; }
h1.zh { font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", "PMingLiU", serif; font-weight: 900; font-size: 19.5pt; letter-spacing: .1em;
  line-height: 1.12; color: #1C1A17; }
.pg { font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-size: 17pt; color: #737373; letter-spacing: .07em; line-height: 1; padding-bottom: .7mm; }
.pg b { color: #66101F; font-weight: 400; }

.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 1fr; gap: 4.4mm; }
.grid.hzgrid { grid-template-columns: 1fr; grid-auto-rows: 1fr; }
.grid.one { grid-template-columns: 1fr; grid-template-rows: 1fr; }

.card.hz { display: flex; flex-direction: row; align-items: center; gap: 5mm; padding: 3.4mm 4.6mm; }
.card.hz .fig { flex: 0 0 42%; margin: 0; align-self: stretch; min-height: 0; }
.card.hz.narrow .fig { flex: 0 0 33%; }
.card.hz .hcol { flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; justify-content: center; gap: 6mm; }
.card.hz .chead { padding-bottom: 2.6mm; }
.card.hz .rmain { font-size: 17pt; line-height: 1.5; }

.card.solo { padding: 5mm 6mm 5.5mm; }
.card.solo .chead { gap: 3.2mm; padding-bottom: 3mm; }
.card.solo .num { font-size: 32pt; min-width: 12mm; }
.card.solo .kw.enkw, .card.solo .kw.zhkw { font-size: 25pt; }
.card.solo .kw.zhkw { letter-spacing: .08em; }
.card.solo .fig { margin: 1.5mm 0; }
.card.solo .fig .lbl, .card.solo .fig .dimlbl { font-size: 13.5px; }
.card.solo .reasons { gap: 3.6mm; }
.card.solo .rmain { font-size: 19pt; line-height: 1.45; }

.card { position: relative; background: #FFFFFF; border: 1px solid #DDD6C8;
  padding: 3.4mm 4mm 3.2mm; display: flex; flex-direction: column; overflow: hidden;
  box-shadow: 0 8px 20px -14px rgba(28, 26, 23, .35); }

.chead { display: flex; align-items: center; gap: 2.6mm; padding-bottom: 2.1mm; border-bottom: 1px solid #DDD6C8; }
.num { flex: 0 0 auto; font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-size: 21pt; color: #66101F;
  letter-spacing: .03em; line-height: .9; min-width: 6.8mm; }
.vr { width: 1px; align-self: stretch; background: #DDD6C8; }
.kw { color: #1C1A17; line-height: 1.16; }
.kw.enkw { font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif; font-weight: 900; font-size: 18.5pt; letter-spacing: 0; line-height: 1.16; }
.kw.zhkw { font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", "PMingLiU", serif; font-weight: 900; font-size: 18.5pt; letter-spacing: .06em; line-height: 1.24; }
.tag { margin-left: auto; flex: 0 0 auto; align-self: center; font-family: "Segoe UI", Arial, sans-serif;
  font-size: 8pt; font-weight: 700; letter-spacing: .06em; color: #66101F; background: #FAF2DA;
  border: 1px solid #E3BF53; padding: .7mm 1.7mm; line-height: 1; white-space: nowrap; }

.fig { flex: 1 1 0%; min-height: 0; display: flex; flex-direction: column; align-items: center; justify-content: center;
  margin: 1mm 0 1.2mm; }
.fig svg { width: 100%; height: 100%; display: block; }
.fcap { text-align: center; font-size: 9pt; font-weight: 600; color: #5E584F; line-height: 1.25; margin: .9mm 0 0; }

.reasons { list-style: none; display: flex; flex-direction: column; gap: 2.6mm; }
.reasons li { border-left: 2.5px solid #66101F; padding-left: 2.8mm; }
.rmain { display: inline; font-size: 17pt; font-weight: 400; color: #1C1A17; line-height: 1.45; }
.sym { font-family: "Cambria Math", "Cambria", "Times New Roman", serif; font-weight: 400; }
.rmain i, .legend i, .fcap i { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 1.06em; }

/* small hints: bottom-right corner of the card, e.g. A = base area */
.legend { position: absolute; right: 4.6mm; bottom: 2.4mm; text-align: right;
  font-size: 11pt; font-weight: 400; color: #5E584F; line-height: 1.45; }
.legend span { display: block; white-space: nowrap; }

/* stacked fraction: full-size numerals (1em), bar on the math axis */
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; line-height: 1.0;
  font-size: 1em; margin: 0 .18em; text-align: center; }
.frac > span:first-child { border-bottom: 1.4px solid currentColor; padding: 0 .17em .07em; }
.frac > span:last-child { padding: .07em .17em 0; }
/* tall parentheses around a stacked fraction: (a/2)^2, (l1/l2)^2 */
.bp { font-size: 1.5em; font-weight: 400; line-height: 0; vertical-align: -.07em; }

.rmain sub { font-size: .66em; vertical-align: -.22em; line-height: 0; }

/* native MathML: real radical with integrated vinculum, stretchy fences.
   Cambria Math supplies radicals/fences/fraction bars; digits stay Segoe UI,
   variables stay Cambria bold italic (mathvariant normal + CSS italic). */
math { font-family: "Cambria Math", "Cambria", serif; font-size: 1em; }
math mi { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 1.06em; }
math mn { font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif; font-weight: 400; }
math mo { font-family: "Cambria Math", "Cambria", serif; }

/* solid figures */
.sol { fill: none; stroke: #1C1A17; stroke-width: 2.3; stroke-linejoin: round; stroke-linecap: round; }
.hid { fill: none; stroke: #8C877C; stroke-width: 1.8; stroke-dasharray: 4 4; stroke-linecap: round; }
.dim { fill: none; stroke: #66101F; stroke-width: 1.8; stroke-linecap: round; }
.mk { stroke: #66101F; stroke-width: 1.9; stroke-linecap: round; }
.pt { fill: #66101F; }
.lbl { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-size: 21px; fill: #1C1A17; }
.dimlbl { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 21px; fill: #66101F; }

.pfoot { display: flex; justify-content: space-between; align-items: center;
  margin-top: 2.8mm; padding-top: 1.8mm; border-top: 1px solid #DDD6C8; font-size: 7.4pt; color: #737373; letter-spacing: .08em; line-height: 1; }
.pfoot img { display: block; height: 8.4mm; width: auto; }
.pfoot .handle { font-family: "Segoe UI", Arial, sans-serif; letter-spacing: .1em; }
"""


def css_for(prefix):
    return CSS.replace("__FD__", prefix + "fonts")


def legend_html(card, lang):
    hints = [ex for _, ex in card[lang]["reasons"] if ex]
    if not hints:
        return ""
    return '<div class="legend">' + "".join(f"<span>{render(h)}</span>" for h in hints) + "</div>"


def card_html(card, lang, idx):
    d = card[lang]
    li = "".join(f'<li><span class="rmain">{render(main)}</span></li>' for main, _ in d["reasons"])
    cap = card.get("cap_" + lang)
    cap_html = f'<div class="fcap">{render(cap)}</div>' if cap else ""
    kw = d["kw"]
    cls = "enkw" if lang == "en" else "zhkw"
    tag_html = f'<span class="tag">{card["tag"].replace("<", "&lt;")}</span>' if card.get("tag") else ""
    leg = legend_html(card, lang)
    extra = (" narrow" if card.get("narrow") else "") + (" hasleg" if leg else "")
    if card.get("hz"):
        return f'''<section class="card hz{extra}">
  <div class="fig">{card["fig"]}{cap_html}</div>
  <div class="hcol">
    <div class="chead"><div class="num">{idx:02d}</div><div class="vr"></div>
      <div class="kw {cls}">{kw}</div>{tag_html}
    </div>
    <ul class="reasons">{li}</ul>
  </div>
  {leg}
</section>'''
    return f'''<section class="card{extra}">
  <div class="chead"><div class="num">{idx:02d}</div><div class="vr"></div>
    <div class="kw {cls}">{kw}</div>{tag_html}
  </div>
  <div class="fig">{card["fig"]}{cap_html}</div>
  <ul class="reasons">{li}</ul>
  {leg}
</section>'''


def card_solo_html(card, lang, idx):
    d = card[lang]
    li = "".join(f'<li><span class="rmain">{render(main)}</span></li>' for main, _ in d["reasons"])
    cls = "enkw" if lang == "en" else "zhkw"
    return f'''<section class="card solo">
  <div class="chead"><div class="num">{idx:02d}</div><div class="vr"></div>
    <div class="kw {cls}">{d["kw"]}</div>
  </div>
  <div class="fig">{card["fig"]}</div>
  <ul class="reasons">{li}</ul>
</section>'''


DECK_TITLE = ("Mensuration", "求積法")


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
    start = 0
    for p in range(NPAGES):
        cnt = PAGE_COUNTS[p]
        cards = CARDS[start:start + cnt]
        body = ""
        for k, c in enumerate(cards):
            idx = start + k + 1
            body += card_solo_html(c, lang, idx) if c.get("solo") else card_html(c, lang, idx)
        head = head_html(lang, p + 1).replace("__A__", asset_prefix + "assets/")
        foot = foot_html(lang, p + 1).replace("__A__", asset_prefix + "assets/")
        grid_cls = "grid one" if len(cards) == 1 else "grid hzgrid"
        chunks.append(f'<div class="page">{head}<div class="{grid_cls}">{body}</div>{foot}</div>')
        start += cnt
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
    """Viewer HTML: one-click EN/ZH toggle + one-click PDF downloads (PDFs embedded)."""
    import base64
    pdfs = {}
    for lang, fn in [("en", "mensuration-reasons-en.pdf"), ("zh", "mensuration-reasons-zh.pdf")]:
        with open(os.path.join(HERE, fn), "rb") as fp:
            pdfs[lang] = (fn, base64.b64encode(fp.read()).decode("ascii"))
    dl_icon = ('<svg viewBox="0 0 16 16" width="12" height="13" aria-hidden="true">'
               '<path d="M8 1.6v8.1M4.7 6.6 8 9.9l3.3-3.3M2.7 13.6h10.6" fill="none" stroke="currentColor" '
               'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    links = (
        f'<a class="dl" href="data:application/pdf;base64,{pdfs["en"][1]}" download="{pdfs["en"][0]}" '
        f'data-file="{pdfs["en"][0]}" aria-label="Download English PDF (5 pages A4)">{dl_icon}English PDF</a>'
        f'<a class="dl" href="data:application/pdf;base64,{pdfs["zh"][1]}" download="{pdfs["zh"][0]}" '
        f'data-file="{pdfs["zh"][0]}" aria-label="下載中文 PDF（5 頁 A4）">{dl_icon}中文 PDF</a>'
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

/* ---------- mobile / narrow screens: reflow to one column ---------- */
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
  .grid.hzgrid, .grid.one { display: flex; flex-direction: column; }
  .card.hz { flex-direction: column; align-items: stretch; gap: 0; }
  .card.hz .hcol { display: contents; }
  .card.hz .chead { order: 1; }
  .card.hz .fig, .card.hz.narrow .fig { order: 2; flex: none; margin: 8px 0 4px; }
  .card.hz .reasons { order: 3; margin-top: 2px; }
  .card.hz .rmain { font-size: 13pt; line-height: 1.4; }
  .card.hz.narrow .rmain { font-size: 12.3pt; }
  .card { padding: 14px 14px 13px; box-shadow: 0 6px 16px -12px rgba(28, 26, 23, .30); }
  .card.hasleg { padding-bottom: 60px; }
  .legend { right: 14px; bottom: 11px; font-size: 10.2pt; }
  .chead { gap: 10px; padding-bottom: 9px; }
  .num { font-size: 20pt; min-width: 28px; }
  .kw.enkw { font-size: 15pt; }
  .kw.zhkw { font-size: 15.5pt; }
  .fig { flex: none; height: auto; margin: 8px 0 4px; }
  .fig svg { width: 100%; height: auto; max-height: none; }
  .fcap { font-size: 9.6pt; margin: 2px 0 10px; }
  .reasons { gap: 9px; }
  .reasons li { padding-left: 10px; }
  .rmain { font-size: 13pt; line-height: 1.4; }
  .card.solo { padding: 14px 14px 13px; }
  .card.solo .chead { gap: 10px; padding-bottom: 9px; }
  .card.solo .num { font-size: 26pt; min-width: 34px; }
  .card.solo .kw.enkw, .card.solo .kw.zhkw { font-size: 19pt; }
  .card.solo .fig { margin: 8px 0 4px; }
  .card.solo .fig svg { width: 100%; height: auto; max-height: none; }
  .card.solo .fig .lbl, .card.solo .fig .dimlbl { font-size: 18px; }
  .card.solo .reasons { gap: 9px; }
  .card.solo .rmain { font-size: 15pt; line-height: 1.4; }
  .pfoot { margin: 0; padding: 12px 14px 22px; border-top: 0; }
  .pfoot img { height: 26px; }
}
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
  .rmain { font-size: 12.6pt; }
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
        '<title>求積法 · 關鍵字 → Formula｜數尖 Math Gym</title>'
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
    with open(os.path.join(HERE, "mensuration-reasons.html"), "w", encoding="utf-8") as fp:
        fp.write(html)


CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def to_pdf(src_html, out_pdf):
    url = "file:///" + src_html.replace("\\", "/")
    profile = os.path.join(BUILD, "chrome-profile")
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
           f"--user-data-dir={profile}", "--no-pdf-header-footer",
           "--print-to-pdf-no-header",
           f"--print-to-pdf={out_pdf}", url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(out_pdf):
        print("PDF FAILED", r.returncode, r.stderr[-800:])
        sys.exit(1)


if __name__ == "__main__":
    build_standalone("en", "Mensuration - Keyword to Formula (Brand edition)")
    build_standalone("zh", "求積法 - 關鍵字 → 公式（品牌版）")

    for lang, name in [("en", "mensuration-reasons-en.pdf"), ("zh", "mensuration-reasons-zh.pdf")]:
        to_pdf(os.path.join(BUILD, f"{lang}.html"), os.path.join(HERE, name))

    # viewer embeds both freshly printed PDFs as base64 download buttons -> build after to_pdf
    build_viewer()

    import pymupdf
    for lang, stem in [("en", "mensuration-reasons-en"), ("zh", "mensuration-reasons-zh")]:
        doc = pymupdf.open(os.path.join(HERE, stem + ".pdf"))
        t3 = sorted({f[3] for pg in doc for f in pg.get_fonts(full=True) if f[2] == "Type3"})
        print(stem, "pages:", len(doc), "type3 fonts:", t3)
        for i, pg in enumerate(doc):
            pg.get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0)).save(os.path.join(HERE, f"{stem}-{i+1}.png"))
            pg.get_pixmap(matrix=pymupdf.Matrix(4.0, 4.0)).save(os.path.join(BUILD, f"{stem}-p{i+1}-4x.png"))
