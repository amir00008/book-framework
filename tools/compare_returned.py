#!/usr/bin/env python3
"""
compare_returned.py: check what an editor or proofreader did to the
book's systems when they send back a CLEAN file (no tracked changes).

Why this exists. A returned file without tracked changes cannot go through
extract_review.py, and reading it against the manuscript by eye misses exactly
the quiet changes that matter: a protected word standardized, the dialogue
mark swapped for quotes, digits introduced, a heading renamed, new prose that
has no counterpart in the book. A brief to the editor is not protection; a
scan is. Generalized from a tool built during a real lektura.

    python3 book-framework/tools/compare_returned.py books/<slug> returned.docx
    python3 book-framework/tools/compare_returned.py books/<slug> returned.md
    python3 book-framework/tools/compare_returned.py books/<slug>        # audit chapters/ only

Partial returns are fine: the script works out which chapter files the
returned text covers and compares against that span only.

Settings: the "returned" section of book.config.json (all optional):
    dialogue_mark       "—"            paragraphs that open dialogue
    quote_marks         ["\"", "“", "„", "”"]   dialogue must NOT open with these
    separators          ["***"]        scene-break lines to count
    protected_terms     ["word", ...]  words that must survive ("do not touch" list;
                                       send the same list WITH the manuscript)
    substitutes         {"word": "standardized form", ...}
    digits_banned       false          true if numbers are written in words
    watch_punctuation   [";", ":"]     report if the editor introduced more of these
    watch_patterns      {"name": ["regex", ...]}   read-only hit lists (e.g. a register's tests)

Nothing is applied. Exit code is non-zero when something the book has ruled
on has moved. Standard library only.
"""
import sys, os, re, glob, json, zipfile, difflib
import xml.etree.ElementTree as ET
from collections import Counter

if len(sys.argv) < 2:
    sys.exit(__doc__)
BOOK = os.path.abspath(sys.argv[1])
CFG_PATH = os.path.join(BOOK, "book.config.json")
if not os.path.exists(CFG_PATH):
    sys.exit(f"ERROR: no book.config.json in {BOOK}")
cfg = json.load(open(CFG_PATH, encoding="utf-8")).get("returned", {})

DIALOGUE_MARK = cfg.get("dialogue_mark", "—")
QUOTE_MARKS = cfg.get("quote_marks", ['"', "“", "„", "”"])
SEPARATORS = cfg.get("separators", ["***"])
PROTECTED = cfg.get("protected_terms", [])
SUBSTITUTES = cfg.get("substitutes", {})
DIGITS_BANNED = cfg.get("digits_banned", False)
WATCH_PUNCT = cfg.get("watch_punctuation", [";", ":"])
WATCH_PATTERNS = {k: v for k, v in cfg.get("watch_patterns", {}).items() if not k.startswith("_")}

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

def strip_md(t):
    t = "\n".join(l for l in t.split("\n") if not l.startswith("[^"))
    return re.sub(r"\[\^\d+\]", "", t)

def source_files():
    """[(path, paragraphs, headings, footnote_defs)] in book order."""
    out = []
    for p in sorted(glob.glob(os.path.join(BOOK, "chapters", "[0-9][0-9]-*.md"))):
        raw = open(p, encoding="utf-8").read()
        heads = [re.sub(r"\[\^\d+\]", "", l[2:]).strip()
                 for l in raw.split("\n") if l.startswith("# ")]
        paras = [x.strip() for x in strip_md(raw).split("\n")
                 if x.strip() and not x.startswith("#")]
        out.append((p, paras, heads, len(re.findall(r"\[\^\d+\]:", raw))))
    return out

def load_docx(path):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("word/document.xml"))
    paras, heads = [], []
    for p in root.iter(W + "p"):
        # skip deleted text if any tracked changes remain
        text = "".join(t.text or "" for t in p.iter(W + "t")).strip()
        if not text:
            continue
        style = p.find(f"{W}pPr/{W}pStyle")
        sname = style.get(W + "val", "") if style is not None else ""
        paras.append(text)
        if sname.lower().startswith("heading") or sname.lower().startswith("naslov"):
            heads.append(text)
    fn = len(list(root.iter(W + "footnoteReference")))
    if not heads:   # no heading styles: fall back to short all-caps lines
        heads = [t for t in paras if len(t) < 60 and t.upper() == t and any(c.isalpha() for c in t)]
    has_tracked = any(True for _ in root.iter(W + "ins")) or any(True for _ in root.iter(W + "del"))
    return paras, heads, fn, has_tracked

def load(path):
    if path.lower().endswith(".docx"):
        return load_docx(path)
    raw = open(path, encoding="utf-8").read()
    heads = [l.lstrip("#").strip() for l in raw.split("\n") if l.startswith("#")]
    fn = len(re.findall(r"\[\^\d+\](?!:)", raw))
    paras = [x.strip() for x in strip_md(raw).split("\n") if x.strip() and not x.startswith("#")]
    return paras, heads, fn, False

def norm(x):
    return re.sub(r"[^\w ]", "", x.lower())

def covered_files(returned_paras, files):
    """Which chapter files does a (possibly partial) return cover?"""
    long_r = [norm(x)[:180] for x in returned_paras if len(x) > 90][:70]
    hit = []
    for path, paras, heads, fn in files:
        cand = [norm(x)[:180] for x in paras if len(x) > 90]
        if not cand:
            continue
        n = sum(1 for r in long_r
                if any(difflib.SequenceMatcher(None, r, c).ratio() > 0.5 for c in cand))
        if n >= 2:
            hit.append((path, paras, heads, fn))
    return hit

def audit(paras, heads, footnotes):
    t = " ".join(paras)
    r = {"words": len(t.split()), "footnotes": footnotes, "headings": heads}
    r["dialogue"] = sum(1 for p in paras if DIALOGUE_MARK and p.startswith(DIALOGUE_MARK))
    r["quoted"] = sum(1 for p in paras if any(p.lstrip().startswith(q) for q in QUOTE_MARKS))
    r["digits"] = re.findall(r"\b\d[\d.]*\b", t)
    r["punct"] = {c: t.count(c) for c in WATCH_PUNCT}
    r["separators"] = {s: sum(1 for p in paras if p.strip() == s) for s in SEPARATORS}
    r["protected"] = {w: len(re.findall(r"\b" + re.escape(w), t, re.I)) for w in PROTECTED}
    r["substitutes"] = {v: len(re.findall(r"\b" + re.escape(v), t, re.I)) for v in SUBSTITUTES.values()}
    r["watch"] = {}
    for name, pats in WATCH_PATTERNS.items():
        hits = []
        for pat in pats:
            for m in re.finditer(pat, t, re.I):
                hits.append(" ".join(t[max(0, m.start() - 90):m.end() + 60].split()))
        r["watch"][name] = hits
    return r

FILES = source_files()
if not FILES:
    sys.exit("ERROR: no chapter files in chapters/")
problems = []

if len(sys.argv) > 2:
    rp, rh, rf, tracked = load(sys.argv[2])
    if tracked:
        print("NOTE: this file still contains tracked changes. Use extract_review.py for those;\n"
              "      this comparison reads the visible text including insertions.\n")
    ret = audit(rp, rh, rf)
    cov = covered_files(rp, FILES)
    if not cov:
        sys.exit("ERROR: cannot tell which chapters this file covers.")
    sp, sh, sf = [], [], 0
    for path, paras, heads, fn in cov:
        sp += paras; sh += heads; sf += fn
    src = audit(sp, sh, sf)
    print(f"COMPARING  {os.path.basename(sys.argv[2])}  ({ret['words']:,} words)")
    print("AGAINST    " + ", ".join(os.path.basename(c[0]) for c in cov) + f"  ({src['words']:,} words)\n")
    print(f"{'system':<36}{'source':>12}{'returned':>12}")
    print("-" * 60)
    def row(name, a, b):
        print(f"{name:<36}{str(a):>12}{str(b):>12}")
    row(f"paragraphs opening with {DIALOGUE_MARK}", src["dialogue"], ret["dialogue"])
    row("paragraphs opening with a quote", src["quoted"], ret["quoted"])
    if ret["quoted"] > src["quoted"]:
        problems.append("dialogue marker replaced by quotation marks")
    row("digits in the text", len(src["digits"]), len(ret["digits"]))
    if DIGITS_BANNED and ret["digits"]:
        problems.append(f"digits introduced: {sorted(set(ret['digits']))[:12]}")
    for c in WATCH_PUNCT:
        row(f"'{c}' count", src["punct"][c], ret["punct"][c])
        if ret["punct"][c] > src["punct"][c]:
            problems.append(f"'{c}' introduced ({src['punct'][c]} -> {ret['punct'][c]})")
    for s in SEPARATORS:
        row(f"separator {s}", src["separators"][s], ret["separators"][s])
    row("footnote references", src["footnotes"], ret["footnotes"])
    if src["footnotes"] and ret["footnotes"] < src["footnotes"]:
        problems.append(f"footnotes lost ({src['footnotes']} -> {ret['footnotes']})")

    if PROTECTED:
        print("\nPROTECTED TERMS")
        lost = []
        for w in PROTECTED:
            a, b = src["protected"][w], ret["protected"][w]
            if a and b == 0:
                sub = SUBSTITUTES.get(w)
                extra = f"   [{sub} present {ret['substitutes'].get(sub, 0)}x]" if sub else ""
                print(f"  GONE    {w:<16}{a:>4} -> {b}{extra}")
                lost.append(w)
            elif a and b < a:
                print(f"  thinned {w:<16}{a:>4} -> {b}")
        if lost:
            problems.append("protected terms removed: " + ", ".join(lost))
        else:
            print("  none removed outright")

    print("\nHEADINGS")
    def hn(x): return re.sub(r"[^\w]", "", x.lower())
    unchanged = 0
    for h in src["headings"]:
        if any(hn(h) == hn(x) for x in ret["headings"]):
            unchanged += 1; continue
        best, br = None, 0.0
        for x in ret["headings"]:
            r = difflib.SequenceMatcher(None, hn(h), hn(x)).ratio()
            if r > br: br, best = r, x
        if best and br >= 0.55:
            print(f"  changed  {h!r} -> {best!r}   ({br:.2f})")
            problems.append(f"heading changed: {h}")
        else:
            print(f"  missing  {h!r}  (no counterpart in the returned file)")
    if unchanged:
        print(f"  unchanged: {unchanged}")

    # Prose with no counterpart in the manuscript is another writer's voice
    # entering the book. Heavy rewrites have a counterpart; new writing does not.
    print("\nNEW PROSE vs REWRITE  (returned sentences against chapters/)")
    def toks(x): return re.findall(r"[\w']+", x.lower())
    def sents(paras):
        out = []
        for para in paras:
            for x in re.split(r"(?<=[.!?])\s+", para):
                if len(toks(x)) >= 8: out.append(x.strip())
        return out
    K = 3
    src_s = sents(sp)
    index = {}
    for i, x in enumerate(src_s):
        w = toks(x)
        for j in range(len(w) - K + 1):
            index.setdefault(" ".join(w[j:j + K]), set()).add(i)
    brand_new, rewritten = [], []
    for sent in sents(rp):
        w = toks(sent)
        sh_ = [" ".join(w[j:j + K]) for j in range(len(w) - K + 1)]
        cand = Counter()
        for x in sh_: cand.update(index.get(x, ()))
        pool = [i for i, _ in cand.most_common(25)] or range(min(len(src_s), 60))
        n = " ".join(w)
        best = max((difflib.SequenceMatcher(None, n, " ".join(toks(src_s[i]))).ratio()
                    for i in pool), default=0.0)
        if best < 0.30: brand_new.append((best, sent))
        elif best < 0.72: rewritten.append((best, sent))
    print(f"  likely NEW writing   : {len(brand_new)}")
    for r, t in sorted(brand_new)[:10]: print(f"    [{r:.2f}] {t[:160]}")
    print(f"  heavily rewritten    : {len(rewritten)}   (counterpart exists, much changed)")
    for r, t in sorted(rewritten)[:5]: print(f"    [{r:.2f}] {t[:160]}")
    if brand_new:
        problems.append(f"prose with no counterpart in the manuscript: {len(brand_new)} sentence(s)")
    tgt = ret
else:
    sp, sh, sf = [], [], 0
    for path, paras, heads, fn in FILES:
        sp += paras; sh += heads; sf += fn
    src = audit(sp, sh, sf)
    print(f"AUDIT  chapters/  ({src['words']:,} words)\n")
    print(f"  paragraphs opening with {DIALOGUE_MARK}       {src['dialogue']}")
    print(f"  paragraphs opening with a quote  {src['quoted']}")
    print(f"  digits in the text               {len(src['digits'])}  {sorted(set(src['digits']))[:10]}")
    for c in WATCH_PUNCT:
        print(f"  '{c}' count                        {src['punct'][c]}")
    print(f"  separators                       {src['separators']}")
    print(f"  footnote definitions             {src['footnotes']}")
    if PROTECTED:
        absent = [w for w in PROTECTED if not src["protected"][w]]
        print(f"  protected terms present          {len(PROTECTED) - len(absent)} of {len(PROTECTED)}"
              + (f"  (absent: {', '.join(absent)})" if absent else ""))
    if DIGITS_BANNED and src["digits"]:
        problems.append("digits in source")
    tgt = src

if WATCH_PATTERNS:
    print("\nWATCH PATTERNS  (read each; do not obey blindly)")
    for name, hits in tgt["watch"].items():
        print(f"\n  {name}: {len(hits)}")
        for h in hits[:8]:
            print(f"    ...{h[:150]}...")

print("\n" + "=" * 60)
print("PROBLEMS:", "none" if not problems else "")
for p in problems: print("  " + p)
if problems: sys.exit(1)
