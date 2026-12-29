# -*- coding: utf-8 -*-
"""Fetch the two self-hosted display fonts used by the Properties of Circles deck
(the same pair as the Junior Geometry deck):

1. League Gothic (latin subset)  -> fonts/league-gothic-latin.woff2
   used for: page titles (EN), card numbers, page numbers, viewer topbar title
2. Noto Serif TC weight 900, subset to only the Chinese display strings
   -> fonts/noto-serif-tc-900-subset.woff2
   used for: Chinese page titles and Chinese keywords

Every other string uses the system stack: Segoe UI (Latin / UI), Microsoft
JhengHei (CJK body), Cambria / Cambria Math (math italics & symbols).

Run again whenever Chinese titles / keywords change:

    python fetch_font.py
"""
import os, re, sys, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import generate as G

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def get(url, timeout=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}),
                                  timeout=timeout).read()


def zh_display_text():
    chars = set(G.DECK_TITLE[1])
    for en, zh in G.FAMILIES:
        chars |= set(zh)
    for c in G.CARDS:
        chars |= set(c["zh"]["kw"])
    return "".join(sorted(chars - {" ", "\n", "\r", "\t"}))


def main():
    out_dir = os.path.join(HERE, "fonts")
    os.makedirs(out_dir, exist_ok=True)

    # 1) League Gothic latin
    css = get("https://fonts.googleapis.com/css2?family=League+Gothic&display=swap").decode("utf-8")
    blocks = re.findall(r"/\*\s*([^*]+?)\s*\*/\s*@font-face\s*\{([^}]*)\}", css)
    url = None
    for name, body in blocks:
        if name.strip() == "latin":
            url = re.search(r"url\((https://[^)]+)\)", body).group(1)
            break
    if not url:
        raise SystemExit("League Gothic latin subset not found")
    data = get(url)
    p = os.path.join(out_dir, "league-gothic-latin.woff2")
    open(p, "wb").write(data)
    print("wrote", p, len(data), "bytes")

    # 2) Noto Serif TC 900, subset to the Chinese display strings
    text = zh_display_text()
    url = ("https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@900&text="
           + urllib.parse.quote(text))
    css = get(url).decode("utf-8")
    m = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", css)
    if not m:
        raise SystemExit("Noto Serif TC subset url not found")
    data = get(m.group(1))
    p = os.path.join(out_dir, "noto-serif-tc-900-subset.woff2")
    open(p, "wb").write(data)
    print("wrote", p, len(data), "bytes;", len(text), "chars")


if __name__ == "__main__":
    main()
