# -*- coding: utf-8 -*-
"""Math Gym BRAND STANDARD edition — Junior Secondary Geometry revision cards.

36 keyword -> reason cards on 9 A4 pages (4 cards per page), bilingual EN / ZH,
brand masthead with gold logo, DSE-style italic math, viewer with one-click
language toggle and one-click PDF download (PDFs embedded as base64).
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
# tag: F1 / F2 / F3 (form where the result is introduced in Oxford Junior)
# kw : the cue students see in the question;  reasons: what they write in brackets
def C(n, tag, kw_en, kw_zh, r_en, r_zh, cap_en=None, cap_zh=None):
    return dict(n=n, tag=tag, fig=FIG[n],
                en=dict(kw=kw_en, reasons=r_en),
                zh=dict(kw=kw_zh, reasons=r_zh),
                cap_en=cap_en, cap_zh=cap_zh)


CARDS = [
    # ===== P1 · LINES & ANGLES (1) =====  (F1 1B Ch9)
    C(1, "F1", "straight line", "直線上的角",
      [("adj. ∠s on st. line", "x + y = 180°")],
      [("直線上的鄰角", "x + y = 180°")]),
    C(2, "F1", "vertically opposite", "對頂角",
      [("vert. opp. ∠s", "∠AOC = ∠BOD")],
      [("對頂角", "∠AOC = ∠BOD")]),
    C(3, "F1", "parallel · corr. ∠s", "平行：同位角",
      [("corr. ∠s, AB // CD", "∠EPB = ∠PQD")],
      [("同位角，AB // CD", "∠EPB = ∠PQD")]),
    C(4, "F1", "parallel · alt. ∠s", "平行：內錯角",
      [("alt. ∠s, AB // CD", "∠BPQ = ∠CQP")],
      [("內錯角，AB // CD", "∠BPQ = ∠CQP")]),
    # ===== P2 · LINES & ANGLES (2) =====
    C(5, "F1", "parallel · int. ∠s", "平行：同旁內角",
      [("int. ∠s, AB // CD", "x + y = 180°")],
      [("同旁內角，AB // CD", "x + y = 180°")]),
    C(6, "F1", "prove // · corr. ∠s", "證平行：同位角",
      [("corr. ∠s equal", None)],
      [("同位角相等", None)],
      "AB // CD", "AB // CD"),
    C(7, "F1", "prove // · alt. ∠s", "證平行：內錯角",
      [("alt. ∠s equal", None)],
      [("內錯角相等", None)],
      "AB // CD", "AB // CD"),
    C(8, "F1", "prove // · int. ∠s", "證平行：同旁內角",
      [("int. ∠s supp.", None)],
      [("同旁內角互補", None)],
      "x + y = 180° → AB // CD", "x + y = 180° → AB // CD"),
    # ===== P3 · TRIANGLE ANGLES =====
    C(9, "F1", "△ angle sum", "三角形內角和",
      [("∠ sum of △", "x + y + z = 180°")],
      [("△內角和", "x + y + z = 180°")]),
    C(10, "F1", "△ exterior ∠", "三角形外角",
      [("ext. ∠ of △", "z = x + y")],
      [("△外角", "z = x + y")]),
    C(11, "F2", "isosceles △", "等腰三角形",
      [("base ∠s, isos. △", "AB = AC → ∠ABC = ∠ACB")],
      [("等腰△底角", "AB = AC → ∠ABC = ∠ACB")]),
    C(12, "F2", "2 equal base ∠s", "兩底角相等",
      [("sides opp. eq. ∠s", "∠ABC = ∠ACB → AB = AC")],
      [("等角對等邊", "∠ABC = ∠ACB → AB = AC")]),
    # ===== P4 · CONGRUENT TRIANGLES =====
    C(13, "F1", "3 sides equal", "三邊相等",
      [("SSS", "△ABC ≅ △PQR")],
      [("SSS", "△ABC ≅ △PQR")]),
    C(14, "F1", "2 sides + included ∠", "兩邊及夾角",
      [("SAS", "△ABC ≅ △PQR")],
      [("SAS", "△ABC ≅ △PQR")]),
    C(15, "F1", "2 ∠s + included side", "兩角及夾邊",
      [("ASA", "△ABC ≅ △PQR")],
      [("ASA", "△ABC ≅ △PQR")]),
    C(16, "F1", "2 ∠s + non-included side", "兩角及非夾邊",
      [("AAS", "△ABC ≅ △PQR")],
      [("AAS", "△ABC ≅ △PQR")]),
    # ===== P5 · CONGRUENT · SIMILAR =====
    C(17, "F1", "right ∠ + hyp. + side", "直角＋斜邊＋一邊",
      [("RHS", "△ABC ≅ △PQR")],
      [("RHS", "△ABC ≅ △PQR")]),
    C(18, "F1", "congruent → sides", "全等 → 對應邊",
      [("corr. sides, ≅ △s", "AB = PQ, BC = QR, CA = RP")],
      [("全等△的對應邊", "AB = PQ, BC = QR, CA = RP")],
      "△ABC ≅ △PQR", "△ABC ≅ △PQR"),
    C(19, "F1", "congruent → angles", "全等 → 對應角",
      [("corr. ∠s, ≅ △s", "∠A = ∠P, ∠B = ∠Q, ∠C = ∠R")],
      [("全等△的對應角", "∠A = ∠P, ∠B = ∠Q, ∠C = ∠R")],
      "△ABC ≅ △PQR", "△ABC ≅ △PQR"),
    C(20, "F1", "3 ∠s equal", "三角相等",
      [("AAA", "△ABC ~ △PQR")],
      [("AAA", "△ABC ~ △PQR")]),
    # ===== P6 · SIMILAR TRIANGLES =====
    C(21, "F1", "2 sides in ratio + inc. ∠", "兩邊成比例＋夾角",
      [("ratio of 2 sides, inc. ∠", "AB/PQ = AC/PR and ∠A = ∠P")],
      [("兩邊成比例且夾角相等", "AB/PQ = AC/PR 且 ∠A = ∠P")],
      "△ABC ~ △PQR", "△ABC ~ △PQR"),
    C(22, "F1", "3 pairs of sides in ratio", "三對邊成比例",
      [("3 sides proportional", "AB/PQ = BC/QR = CA/RP")],
      [("三邊成比例", "AB/PQ = BC/QR = CA/RP")],
      "△ABC ~ △PQR", "△ABC ~ △PQR"),
    C(23, "F1", "similar → sides", "相似 → 對應邊",
      [("corr. sides, ~ △s", "AB/PQ = BC/QR = CA/RP")],
      [("相似△的對應邊", "AB/PQ = BC/QR = CA/RP")],
      "△ABC ~ △PQR", "△ABC ~ △PQR"),
    C(24, "F1", "similar → angles", "相似 → 對應角",
      [("corr. ∠s, ~ △s", "∠A = ∠P, ∠B = ∠Q, ∠C = ∠R")],
      [("相似△的對應角", "∠A = ∠P, ∠B = ∠Q, ∠C = ∠R")],
      "△ABC ~ △PQR", "△ABC ~ △PQR"),
    # ===== P7 · POLYGONS =====
    C(25, "F2", "n-sided polygon", "n 邊形",
      [("∠ sum of polygon", "(n − 2) × 180°")],
      [("多邊形內角和", "(n − 2) × 180°")],
      "(5 − 2) × 180° = 540°", "(5 − 2) × 180° = 540°"),
    C(26, "F2", "exterior ∠s of polygon", "多邊形外角",
      [("sum of ext. ∠s of polygon", "= 360°")],
      [("多邊形外角和", "= 360°")]),
    C(27, "F2", "regular polygon: int. ∠", "正多邊形：內角",
      [("∠ sum of polygon", "each int. ∠ = (n − 2) × 180° / n")],
      [("多邊形內角和", "每個內角 = (n − 2) × 180° / n")],
      "n = 6: x = 120°", "n = 6: x = 120°"),
    C(28, "F2", "regular polygon: ext. ∠", "正多邊形：外角",
      [("sum of ext. ∠s of polygon", "each ext. ∠ = 360° / n")],
      [("多邊形外角和", "每個外角 = 360° / n")],
      "n = 6: y = 60°", "n = 6: y = 60°"),
    # ===== P8 · PARALLELOGRAMS =====
    C(29, "F3", "//gram: opposite sides", "平行四邊形：對邊",
      [("opp. sides of //gram", "AB = DC, AD = BC")],
      [("平行四邊形對邊相等", "AB = DC, AD = BC")]),
    C(30, "F3", "//gram: opposite ∠s", "平行四邊形：對角",
      [("opp. ∠s of //gram", "∠A = ∠C, ∠B = ∠D")],
      [("平行四邊形對角相等", "∠A = ∠C, ∠B = ∠D")]),
    C(31, "F3", "//gram: diagonals", "平行四邊形：對角線",
      [("diagonals of //gram bisect each other", "OA = OC, OB = OD")],
      [("平行四邊形對角線互相平分", "OA = OC, OB = OD")]),
    C(32, "F3", "prove //gram", "證平行四邊形",
      [("opp. sides equal", "AB = DC, AD = BC"),
       ("opp. ∠s equal", None),
       ("diagonals bisect each other", None),
       ("one pair opp. sides equal & //", "AB = DC and AB // DC")],
      [("對邊相等", "AB = DC, AD = BC"),
       ("對角相等", None),
       ("對角線互相平分", None),
       ("一對對邊相等且平行", "AB = DC 且 AB // DC")],
      "ABCD is a parallelogram", "ABCD 是平行四邊形"),
    # ===== P9 · MID-POINT · INTERCEPT · RATIO =====
    C(33, "F3", "mid-point of 2 sides", "兩邊的中點",
      [("mid-pt. theorem", "AD = DB, AE = EC → DE // BC, DE = ½ BC")],
      [("中點定理", "AD = DB, AE = EC → DE // BC, DE = ½ BC")]),
    C(34, "F3", "line // to a side", "平行於一邊的直線",
      [("intercept theorem", "DE // BC → AD/DB = AE/EC")],
      [("截線定理", "DE // BC → AD/DB = AE/EC")]),
    C(35, "F3", "similar figures: area", "相似圖形：面積",
      [("ratio of areas = k²", "k = ratio of corresponding lengths")],
      [("面積比 = k²", "k = 對應邊之比")],
      "k = 6/2 = 3 → area ratio = 3² = 9 : 1", "k = 6/2 = 3 → 面積比 = 3² = 9 : 1"),
    C(36, "F3", "similar solids: volume", "相似立體：體積",
      [("ratio of volumes = k³", "k = ratio of corresponding lengths")],
      [("體積比 = k³", "k = 對應邊之比")],
      "k = 4/2 = 2 → volume ratio = 2³ = 8 : 1", "k = 4/2 = 2 → 體積比 = 2³ = 8 : 1"),
]

FAMILIES = [
    ("LINES & ANGLES (1)", "線與角（一）"),
    ("LINES & ANGLES (2)", "線與角（二）"),
    ("TRIANGLE ANGLES", "三角形角"),
    ("CONGRUENT TRIANGLES", "全等三角形"),
    ("CONGRUENT · SIMILAR", "全等與相似"),
    ("SIMILAR TRIANGLES", "相似三角形"),
    ("POLYGONS", "多邊形"),
    ("PARALLELOGRAMS", "平行四邊形"),
    ("MID-POINT · INTERCEPT · RATIO", "中點、截線與比例"),
]
NPAGES = len(FAMILIES)
DECK_TITLE = ("Junior Geometry", "初中幾何")
assert len(CARDS) == NPAGES * 4 == 36

# ---------- DSE-style italic math ----------
_SKIP = {"MC", "LQ", "RHS", "AAA", "SAS", "SSS", "ASA", "AAS", "DSE", "NOT", "OK", "PDF", "EN"}
_TOKEN = re.compile(r"(?<![A-Za-z0-9])([A-Z]{1,4}|[nkbxyzθ])(?![A-Za-z])")


def mathify(s):
    def rep(m):
        t = m.group(1)
        return t if t in _SKIP else f"<i>{t}</i>"
    return _TOKEN.sub(rep, s)


# geometry / math symbols: rendered in Cambria Math (clearer outlines than the
# CJK fallback font, and it is the same family as the Cambria italic letters)
_SYM = re.compile(r"([∠△⊥≅°²³½×→])")


def syms(s):
    return _SYM.sub(r'<span class="sym">\1</span>', s)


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

.card { background: #FFFFFF; border: 1px solid #DDD6C8;
  padding: 3.4mm 4mm 3.2mm; display: flex; flex-direction: column; overflow: hidden;
  box-shadow: 0 8px 20px -14px rgba(28, 26, 23, .35); }

.chead { display: flex; align-items: center; gap: 2.6mm; padding-bottom: 2.1mm; border-bottom: 1px solid #DDD6C8; }
.num { flex: 0 0 auto; font-family: "League Gothic", "Arial Narrow", Impact, sans-serif; font-size: 20pt; color: #66101F;
  letter-spacing: .03em; line-height: .9; min-width: 6.4mm; }
.vr { width: 1px; align-self: stretch; background: #DDD6C8; }
.kw { color: #1C1A17; line-height: 1.16; }
.kw.enkw { font-family: "Segoe UI", "Microsoft JhengHei", Arial, sans-serif; font-weight: 900; font-size: 14.5pt; letter-spacing: 0; }
.kw.zhkw { font-family: "Noto Serif TC Display", "Noto Serif TC", "Songti TC", "PMingLiU", serif; font-weight: 900; font-size: 16pt; letter-spacing: .06em; line-height: 1.24; }
.tag { margin-left: auto; flex: 0 0 auto; align-self: center; font-family: "Segoe UI", Arial, sans-serif;
  font-size: 8pt; font-weight: 700; letter-spacing: .06em; color: #66101F; background: #FAF2DA;
  border: 1px solid #E3BF53; padding: .7mm 1.7mm; line-height: 1; }

.fig { flex: 1 1 0%; min-height: 0; display: flex; flex-direction: column; align-items: center; justify-content: center;
  margin: 1mm 0 1.2mm; }
.fig svg { width: 100%; height: auto; max-height: 62mm; display: block; }
.fcap { text-align: center; font-size: 9pt; font-weight: 600; color: #5E584F; line-height: 1.25; margin: .9mm 0 0; }

.reasons { list-style: none; display: flex; flex-direction: column; gap: 2.1mm; }
.reasons li { border-left: 2.5px solid #66101F; padding-left: 2.8mm; }
.rmain { display: inline; font-size: 12pt; font-weight: 400; color: #1C1A17; line-height: 1.38;
  text-decoration: underline; text-decoration-color: #E3BF53; text-decoration-thickness: .16em; text-underline-offset: .12em; }
.rform { display: block; font-size: 9.2pt; font-weight: 400; color: #1C1A17; line-height: 1.35; margin-top: .45mm; }
.sym { font-family: "Cambria Math", "Cambria", "Times New Roman", serif; font-weight: 400; }
.rform i, .fcap i { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 1.06em; }

.pfoot { display: flex; justify-content: space-between; align-items: center;
  margin-top: 2.8mm; padding-top: 1.8mm; border-top: 1px solid #DDD6C8; font-size: 7.4pt; color: #737373; letter-spacing: .08em; line-height: 1; }
.pfoot img { display: block; height: 8.4mm; width: auto; }
.pfoot .handle { font-family: "Segoe UI", Arial, sans-serif; letter-spacing: .1em; }

/* svg primitives — brand standard palette */
.seg { stroke: #1C1A17; stroke-width: 1.7; fill: none; stroke-linecap: round; }
.dash { stroke: #1C1A17; stroke-width: 1.4; fill: none; stroke-dasharray: 5 4; stroke-linecap: round; }
.par { stroke: #1C1A17; stroke-width: 1.7; fill: none; stroke-linecap: round; stroke-linejoin: round; }
.dot { fill: #1C1A17; }
.ra { fill: none; stroke: #66101F; stroke-width: 1.8; stroke-linejoin: miter; }
.ang { fill: none; stroke: #66101F; stroke-width: 2.2; stroke-linecap: round; }
.tick { stroke: #66101F; stroke-width: 2.0; stroke-linecap: round; }
.lbl { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-size: 17px; fill: #1C1A17; }
.lbl2 { font-family: "Cambria", "Times New Roman", serif; font-size: 15px; fill: #1C1A17; }
.angtxt { font-family: "Cambria", "Times New Roman", serif; font-style: italic; font-weight: 700; font-size: 16px; fill: #66101F; }
"""


def css_for(prefix):
    return CSS.replace("__FD__", prefix + "fonts")


def card_html(card, lang, idx):
    d = card[lang]
    li = ""
    for main, extra in d["reasons"]:
        ex = f'<span class="rform">{syms(mathify(extra))}</span>' if extra else ""
        li += f'<li><span class="rmain">{syms(main)}</span>{ex}</li>'
    cap = card.get("cap_" + lang)
    cap_html = f'<div class="fcap">{syms(mathify(cap))}</div>' if cap else ""
    kw = syms(d["kw"])
    cls = "enkw" if lang == "en" else "zhkw"
    return f'''<section class="card">
  <div class="chead"><div class="num">{idx:02d}</div><div class="vr"></div>
    <div class="kw {cls}">{kw}</div><span class="tag">{card["tag"]}</span>
  </div>
  <div class="fig">{card["fig"]}{cap_html}</div>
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
    """Viewer HTML: one-click EN/ZH toggle + one-click PDF downloads (PDFs embedded)."""
    import base64
    pdfs = {}
    for lang, fn in [("en", "junior-reasons-en.pdf"), ("zh", "junior-reasons-zh.pdf")]:
        with open(os.path.join(HERE, fn), "rb") as fp:
            pdfs[lang] = (fn, base64.b64encode(fp.read()).decode("ascii"))
    dl_icon = ('<svg viewBox="0 0 16 16" width="12" height="13" aria-hidden="true">'
               '<path d="M8 1.6v8.1M4.7 6.6 8 9.9l3.3-3.3M2.7 13.6h10.6" fill="none" stroke="currentColor" '
               'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    links = (
        f'<a class="dl" href="data:application/pdf;base64,{pdfs["en"][1]}" download="{pdfs["en"][0]}" '
        f'data-file="{pdfs["en"][0]}" aria-label="Download English PDF (9 pages A4)">{dl_icon}English PDF</a>'
        f'<a class="dl" href="data:application/pdf;base64,{pdfs["zh"][1]}" download="{pdfs["zh"][0]}" '
        f'data-file="{pdfs["zh"][0]}" aria-label="下載中文 PDF（9 頁 A4）">{dl_icon}中文 PDF</a>'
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
  .card { padding: 14px 14px 13px; box-shadow: 0 6px 16px -12px rgba(28, 26, 23, .30); }
  .chead { gap: 10px; padding-bottom: 9px; }
  .num { font-size: 19pt; min-width: 26px; }
  .kw.enkw { font-size: 13pt; }
  .kw.zhkw { font-size: 14pt; }
  .fig { flex: none; height: auto; margin: 8px 0 4px; }
  .fig svg { width: 100%; height: auto; max-height: none; }
  .fcap { font-size: 9.6pt; margin: 2px 0 10px; }
  .reasons { gap: 9px; }
  .reasons li { padding-left: 10px; }
  .rmain { font-size: 12.4pt; line-height: 1.36; }
  .rform { font-size: 10pt; }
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
  .rmain { font-size: 12pt; }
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
        '<title>初中幾何 · 關鍵字 → Reason｜數尖 Math Gym</title>'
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
    with open(os.path.join(HERE, "junior-reasons.html"), "w", encoding="utf-8") as fp:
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
    build_standalone("en", "Junior Geometry - Keyword to Reason (Brand edition)")
    build_standalone("zh", "初中幾何 - 關鍵字 → Reason（品牌版）")

    for lang, name in [("en", "junior-reasons-en.pdf"), ("zh", "junior-reasons-zh.pdf")]:
        to_pdf(os.path.join(BUILD, f"{lang}.html"), os.path.join(HERE, name))

    # viewer embeds both freshly printed PDFs as base64 download buttons -> build after to_pdf
    build_viewer()

    import pymupdf
    for lang, stem in [("en", "junior-reasons-en"), ("zh", "junior-reasons-zh")]:
        doc = pymupdf.open(os.path.join(HERE, stem + ".pdf"))
        t3 = sorted({f[3] for pg in doc for f in pg.get_fonts(full=True) if f[2] == "Type3"})
        print(stem, "pages:", len(doc), "type3 fonts:", t3)
        for i, pg in enumerate(doc):
            pg.get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0)).save(os.path.join(HERE, f"{stem}-{i+1}.png"))
            pg.get_pixmap(matrix=pymupdf.Matrix(4.0, 4.0)).save(os.path.join(BUILD, f"{stem}-p{i+1}-4x.png"))
