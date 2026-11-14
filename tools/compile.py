#!/usr/bin/env python3
"""
compile.py: build MANUSCRIPT.md from a book's chapters/ and run sanity scans.

Part of the Book Framework. One copy serves every book in the writer-space;
each book's settings live in its own book.config.json.

    python3 book-framework/tools/compile.py books/<slug>     # from writer-space
    python3 ../../book-framework/tools/compile.py            # from inside a book

Rules this script enforces:
  * chapters/ holds ONE file per chapter, NN-slug.md. Versioned copies
    (-v2, -final, -new, -old, -revised, -copy) and two files sharing a number
    stop the build: a chapter is edited in place, history lives in git or in
    MANUSCRIPT.prev.md, never in a second file.
  * MANUSCRIPT.md is a build output. When the new build differs from the last
    one, the last one is kept as MANUSCRIPT.prev.md and a diff summary is
    printed, so "only the intended lines changed" can be checked without git.
  * A book frozen at Lock carries its own tools/ folder; this script then
    refuses to build it and points at the book's own copy.

Standard library only.
"""

import re, os, sys, glob, json, difflib, shutil
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMEWORK = os.path.dirname(HERE)

# ------------------------------ locate the book -------------------------------

BOOK = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
CONFIG_PATH = os.path.join(BOOK, "book.config.json")
if not os.path.exists(CONFIG_PATH):
    sys.exit(f"ERROR: no book.config.json in {BOOK}\n"
             f"Run from a book folder, or pass the book path: "
             f"python3 book-framework/tools/compile.py books/<slug>")

frozen = os.path.join(BOOK, "tools", "compile.py")
if os.path.exists(frozen) and os.path.abspath(frozen) != os.path.abspath(__file__):
    sys.exit(f"This book is frozen (locked) and carries its own tools.\n"
             f"Build it with: python3 {os.path.relpath(frozen)} {os.path.relpath(BOOK)}")

# ------------------------------ configuration ---------------------------------

DEFAULTS = {
    "framework_version": None,
    "world": "",                      # a shared canon in _writer/worlds/<world>.md
    "title": "WORKING TITLE",
    "subtitle": "",
    "author": "Author Name",
    "language": "en",
    "parts": [],                       # [{"title": "...", "chapters": [1, 2]}]; title may be null
    "chapter_heading": "Chapter {num_word}: {title}",
    "number_words": "en",              # a key in tools/languages.json ({num_word} {num_ordinal}, and _lc lowercase forms)
    "strip_heading_prefixes": ["Chapter"],   # "# Chapter Four: Title" in a source file -> "Title"
    "unnumbered_chapters": [],
    "front_matter": [],                # [[file in front-matter/, heading]]: headed sections after the dedication, before part one
    "meta_prefixes": [],               # extra working-note prefixes stripped from the top of a chapter file
    "back_matter": [["authors-note.md", "Author's Note"],
                    ["acknowledgments.md", "Acknowledgments"]],
    "scans": {},
}
SCAN_DEFAULTS = {
    "banned_strings": ["TODO", "Draft:", "FIXME", "XXX", "[...]", "[\u2026]", "[ ]", "<<", ">>"],
    "simile_scan": False,
    "emdash_policy": "off",            # off | dialogue-only
    "dialogue_mark": "\u2014",
    "allowed_names": [],
    "ngram_scan": True,
    "device_patterns": {},             # name -> [regex, budget or null]
    "ai_tells": [],                    # language codes from tools/ai_tells.json, e.g. ["en"]
}

with open(CONFIG_PATH, encoding="utf-8") as f:
    cfg = json.load(f)
C = {**DEFAULTS, **{k: v for k, v in cfg.items() if not k.startswith("_")}}
S = {**SCAN_DEFAULTS, **{k: v for k, v in C.get("scans", {}).items() if not k.startswith("_")}}

TITLE, SUBTITLE, AUTHOR = C["title"], C["subtitle"], C["author"]
PARTS = [(p.get("title"), p["chapters"]) for p in C["parts"]]
UNNUMBERED_CHAPTERS = set(C["unnumbered_chapters"])
BACK_MATTER = [tuple(x) for x in C["back_matter"]]
FRONT_MATTER = [tuple(x) for x in C["front_matter"]]

CHAPTERS_DIR = os.path.join(BOOK, "chapters")
OUT = os.path.join(BOOK, "MANUSCRIPT.md")
PREV = os.path.join(BOOK, "MANUSCRIPT.prev.md")


# ------------------------------ number words ----------------------------------

# Per-language data (number words, working-note prefixes) lives in
# tools/languages.json. A language is added there, never here.
_EN_FALLBACK = {
    "ones": ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
             "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
             "Seventeen", "Eighteen", "Nineteen"],
    "tens": ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"],
    "ord_ones": ["", "First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh",
                 "Eighth", "Ninth", "Tenth", "Eleventh", "Twelfth", "Thirteenth",
                 "Fourteenth", "Fifteenth", "Sixteenth", "Seventeenth", "Eighteenth",
                 "Nineteenth"],
    "ord_tens": ["", "", "Twentieth", "Thirtieth", "Fortieth", "Fiftieth", "Sixtieth",
                 "Seventieth", "Eightieth", "Ninetieth"],
    "join": "-",
}
try:
    with open(os.path.join(HERE, "languages.json"), encoding="utf-8") as f:
        LANGUAGES = {k: v for k, v in json.load(f).items() if not k.startswith("_")}
except (OSError, ValueError):
    LANGUAGES = {"en": {"number_words": _EN_FALLBACK, "meta_prefixes": ["Draft:", "Note:", "NOTE", "Working note", "TODO"]}}
NUMBER_WORDS = {code: d["number_words"] for code, d in LANGUAGES.items() if "number_words" in d}
NUMBER_WORDS.setdefault("en", _EN_FALLBACK)

# Working meta-paragraphs stripped from the top of a chapter file: every
# language's prefixes from languages.json, plus the book's own meta_prefixes.
META_PREFIXES = [p for d in LANGUAGES.values() for p in d.get("meta_prefixes", [])]
META_START = re.compile("^(" + "|".join(map(re.escape, META_PREFIXES + list(C["meta_prefixes"]))) + ")", re.I)

def num_word(n, ordinal=False):
    """Number as words, from tools/languages.json. Optional keys there:
    ones/ord_ones may run past 19 (Spanish words up to 29 are single words),
    ord_join is the separator in ordinal compounds (default: join), and
    ordinal_tens "ordinal" builds ordinal compounds from ord_tens
    ("trigésimo primero") instead of tens ("Twenty-First", "Dvadeset prvo")."""
    W = NUMBER_WORDS.get(C["number_words"], NUMBER_WORDS["en"])
    ones = W["ord_ones"] if ordinal else W["ones"]
    if n < len(ones):
        return ones[n]
    if n < 100:
        t, o = divmod(n, 10)
        if not o:
            return (W["ord_tens"] if ordinal else W["tens"])[t]
        join = W.get("ord_join", W["join"]) if ordinal else W["join"]
        unit = ones[o]
        if " " in join:                # spaced compounds: lowercase second word
            unit = unit[:1].lower() + unit[1:]
        tens = W["ord_tens"] if ordinal and W.get("ordinal_tens") == "ordinal" else W["tens"]
        return tens[t] + join + unit
    return str(n)

# ------------------------------ chapter files ---------------------------------

VERSIONED = re.compile(r"(-v\d+|[-_ ](final|new|old|revised|copy|backup|bak)\d*)\.md$", re.I)

def check_chapter_files():
    """One file per chapter number, no versioned copies. Stops the build."""
    files = sorted(glob.glob(os.path.join(CHAPTERS_DIR, "*.md")))
    errors = []
    by_num = {}
    for p in files:
        name = os.path.basename(p)
        if name == "CONTEXT.md":
            continue
        if VERSIONED.search(name):
            errors.append(f"versioned copy: chapters/{name}")
        m = re.match(r"^(\d{2})-", name)
        if m:
            by_num.setdefault(int(m.group(1)), []).append(name)
    for n, names in sorted(by_num.items()):
        if len(names) > 1:
            errors.append(f"chapter {n:02d} has {len(names)} files: {', '.join(names)}")
    if errors:
        print("ERROR: chapters/ must hold exactly one file per chapter, edited in place.")
        for e in errors:
            print("  " + e)
        print("Merge each into its single NN-slug.md (with the author's approval) and "
              "move the extra file to archive/. History lives in git, not in copies.")
        sys.exit(2)
    return by_num

def chapter_file(n, by_num):
    names = by_num.get(n)
    if not names:
        sys.exit(f"ERROR: no file for chapter {n:02d} in chapters/")
    return os.path.join(CHAPTERS_DIR, names[0])

FRONTMATTER_LINE = re.compile(r"^[A-Za-z][\w-]*:\s*.*$")

def split_frontmatter(txt):
    """Optional header (--- / key: value / ---) at the very top of a chapter
    file. Returns (dict, rest). Only simple key: value lines count."""
    lines = txt.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, txt
    for i in range(1, min(len(lines), 20)):
        if lines[i].strip() == "---":
            body = lines[1:i]
            if body and all(FRONTMATTER_LINE.match(l) for l in body):
                meta = {}
                for l in body:
                    k, v = l.split(":", 1)
                    meta[k.strip()] = v.strip()
                return meta, "\n".join(lines[i + 1:])
            return {}, txt
    return {}, txt

HEADING_PREFIX = None
if C["strip_heading_prefixes"]:
    HEADING_PREFIX = re.compile(
        r"^# (?:" + "|".join(map(re.escape, C["strip_heading_prefixes"])) + r") [\w-]+: (.*)$")

def body_and_title(path):
    """Return (meta, title, text): strips the header block, the H1, top
    meta-paragraphs and a '---' separator after them."""
    txt = open(path, encoding="utf-8").read().strip()
    meta, txt = split_frontmatter(txt)
    lines = txt.strip().splitlines()
    title = None
    if lines and lines[0].startswith("# "):
        m = HEADING_PREFIX.match(lines[0]) if HEADING_PREFIX else None
        title = m.group(1).strip() if m else lines[0][2:].strip()
        lines = lines[1:]
    paras, cur = [], []
    for ln in lines:
        if ln.strip() == "":
            if cur: paras.append("\n".join(cur)); cur = []
        else:
            cur.append(ln)
    if cur: paras.append("\n".join(cur))
    removed = 0
    while paras and META_START.match(paras[0].strip()):
        paras.pop(0); removed += 1
    if removed and paras and paras[0].strip() == "---":
        paras.pop(0)
    return meta, title, "\n\n".join(paras).strip()

# ------------------------------ build ----------------------------------------

by_num = check_chapter_files()
parts_out = []

# Title page
title_block = f"# {TITLE}\n"
if SUBTITLE: title_block += f"\n*{SUBTITLE}*\n"
title_block += f"\n{AUTHOR}\n"
parts_out.append(title_block)

# Front matter: dedication (own page, after the title page)
FRONT = os.path.join(BOOK, "front-matter")
ded_path = os.path.join(FRONT, "dedication.md")
if os.path.exists(ded_path):
    ded = open(ded_path, encoding="utf-8").read().strip()
    if ded.startswith("# "):                      # a heading like "# Dedication" is a label, not printed
        ded = ded.split("\n", 1)[1].strip() if "\n" in ded else ""
    parts_out.append("\\newpage\n\n" + ded + "\n")

# Front matter: headed sections before part one (a foreword, a preface, an author's word)
for fname, heading in FRONT_MATTER:
    p = os.path.join(FRONT, fname)
    if os.path.exists(p):
        _, _, body = body_and_title(p)
        parts_out.append(f"# {heading}\n\n{body}\n")

structure = PARTS if PARTS else [(None, sorted(by_num))]
if not PARTS and not structure[0][1]:
    print("No chapters yet: chapters/ has no NN-*.md files and parts is empty. Nothing to build.\n"
          "Add the first chapter as chapters/01-<slug>.md, then compile again.")
    sys.exit(0)

listed = {n for _, nums in structure for n in nums}
unlisted = sorted(set(by_num) - listed)

used_files = []
counts = []          # (part_title, chapter number, title, words, status)
for part_title, chap_nums in structure:
    if part_title:
        parts_out.append(f"# {part_title}\n")
    for n in chap_nums:
        path = chapter_file(n, by_num)
        used_files.append(os.path.basename(path))
        meta, title, body = body_and_title(path)
        if n in UNNUMBERED_CHAPTERS:
            heading = title or ""
        else:
            heading = C["chapter_heading"].format(
                num=n, num_word=num_word(n), num_ordinal=num_word(n, ordinal=True),
                num_word_lc=num_word(n).lower(), num_ordinal_lc=num_word(n, ordinal=True).lower(),
                title=title or "")
            heading = heading.rstrip(": ")  # tolerate untitled chapters
        counts.append((part_title, n, title or "", len(body.split()), meta.get("status", "")))
        parts_out.append(f"## {heading}\n\n{body}\n")

# Back matter: epigraph (own page, no heading), then the configured list
BACK = os.path.join(BOOK, "back-matter")
epi_path = os.path.join(BACK, "epigraph.md")
if os.path.exists(epi_path):
    epi = open(epi_path, encoding="utf-8").read().strip()
    parts_out.append("\\newpage\n\n" + epi + "\n")
for fname, heading in BACK_MATTER:
    p = os.path.join(BACK, fname)
    if os.path.exists(p):
        _, _, body = body_and_title(p)
        parts_out.append(f"# {heading}\n\n{body}\n")

out = "\n\n".join(parts_out).rstrip() + "\n"

previous = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None
changed_lines = None
if previous is not None and previous != out:
    shutil.copyfile(OUT, PREV)
    diff = list(difflib.unified_diff(previous.splitlines(), out.splitlines(), lineterm="", n=0))
    changed_lines = (sum(1 for l in diff if l.startswith("-") and not l.startswith("---")),
                     sum(1 for l in diff if l.startswith("+") and not l.startswith("+++")))
open(OUT, "w", encoding="utf-8").write(out)

# ------------------------------ sanity scans ---------------------------------

problems = []

broken_paras = [p.strip()[:60] for p in out.split("\n\n")
                if "\n" in p.strip() and not p.strip().startswith("#")]
if broken_paras:
    problems.append(f"MISSING-BLANK-LINES ({len(broken_paras)} paragraphs with internal newlines)")

for bad in S["banned_strings"]:
    if bad in out:
        problems.append(f"banned string present: {bad!r}")

if unlisted:
    problems.append("chapter files not in parts (not compiled): "
                    + ", ".join(f"{n:02d}" for n in unlisted))

simile_hits = []
if S["simile_scan"]:
    for i, ln in enumerate(out.splitlines(), 1):
        if re.search(r"\b(like a|like the|as if|as though|the way [a-z])\b", ln):
            simile_hits.append(f"  L{i}: {ln.strip()[:90]}")

emdash_hits = []
if S["emdash_policy"] == "dialogue-only":
    dm = S["dialogue_mark"]
    for i, ln in enumerate(out.splitlines(), 1):
        if "—" in ln and not ln.lstrip().startswith(dm):
            emdash_hits.append(f"  L{i}: {ln.strip()[:90]}")

name_hits = []
if S["allowed_names"]:
    pat = re.compile(r"\b(" + "|".join(map(re.escape, S["allowed_names"])) + r")\b")
    for i, ln in enumerate(out.splitlines(), 1):
        if pat.search(ln):
            name_hits.append(f"  L{i}: {ln.strip()[:90]}")

device_report = []
for dev_name, spec in S["device_patterns"].items():
    if dev_name.startswith("_"):
        continue
    pattern, budget = spec if isinstance(spec, (tuple, list)) else (spec, None)
    n = len(re.findall(pattern, out, flags=re.I))
    over = budget is not None and n > budget
    device_report.append((dev_name, n, budget, over))

ai_report = []
if S["ai_tells"]:
    tells = json.load(open(os.path.join(HERE, "ai_tells.json"), encoding="utf-8"))
    body_lines = out.splitlines()
    for lang in S["ai_tells"]:
        for t in tells.get(lang, []):
            rx = re.compile(t["pattern"], re.I)
            hits = [i for i, ln in enumerate(body_lines, 1)
                    if not ln.startswith("#") and rx.search(ln)]
            if hits:
                ai_report.append((lang, t["id"], t["name"], t.get("strength", "weak"), hits))

ngram_report = []
if S["ngram_scan"]:
    words = re.findall(r"[A-Za-z\u00C0-\u017F']+", out.lower())
    def shingle_hits(k, min_count):
        c = Counter(" ".join(words[i:i+k]) for i in range(len(words) - k + 1))
        return [(s, n) for s, n in c.items() if n >= min_count]
    hits8 = shingle_hits(8, 2)
    covered = set()
    for s, n in sorted(hits8, key=lambda x: -x[1]):
        ngram_report.append(f"  8-gram x{n}: \"{s}\"")
        covered.add(s)
    for s, n in sorted(shingle_hits(6, 3), key=lambda x: -x[1]):
        if not any(s in c for c in covered):
            ngram_report.append(f"  6-gram x{n}: \"{s}\"")

# ------------------------------ report ---------------------------------------

def framework_version():
    try:
        return open(os.path.join(FRAMEWORK, "VERSION")).read().strip()
    except OSError:
        return None

fv, bv = framework_version(), C.get("framework_version")
wc = len(out.split())
print(f"OK {os.path.relpath(OUT)}: {len(out)} chars, ~{wc} words")
if fv and bv and fv != bv:
    print(f"NOTE: book configured for framework {bv}, framework is {fv} "
          f"(read book-framework/CHANGELOG.md, then update framework_version)")
if C.get("world"):
    wf = os.path.join(BOOK, "..", "..", "_writer", "worlds", C["world"] + ".md")
    wd = os.path.join(BOOK, "..", "..", "_writer", "worlds", C["world"], "README.md")
    if not (os.path.exists(wf) or os.path.exists(wd)):
        print(f"NOTE: world '{C['world']}' is named in book.config.json but _writer/worlds/{C['world']}.md does not exist")
# Root hygiene (rule 20 in process/AI-COLLABORATION.md): the writer-space root
# holds only these. Anything else is reported, never moved.
ROOT_KNOWN = {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONTEXT.md", "README.md", "_writer", "book-framework", "books"}
if os.path.basename(os.path.dirname(BOOK)) == "books":
    space = os.path.dirname(os.path.dirname(BOOK))
    if os.path.isdir(os.path.join(space, "book-framework")):
        stray = sorted(n for n in os.listdir(space) if not n.startswith(".") and n not in ROOT_KNOWN)
        if stray:
            print("NOTE: at the writer-space root, outside the known layout: " + ", ".join(stray) +
                  ". A book's files belong in its own folder, the writer's in _writer/ "
                  "(rule 20, book-framework/process/AI-COLLABORATION.md). Move them by hand.")
if previous is None:
    print("Previous build: none (first compile)")
elif changed_lines is None:
    print("Previous build: identical, nothing changed")
else:
    print(f"Previous build kept as MANUSCRIPT.prev.md: {changed_lines[0]} line(s) out, "
          f"{changed_lines[1]} line(s) in. Confirm only intended lines changed.")
print("Chapters:", len(used_files))
last_part, part_words = object(), 0
for part_title, n, title, words, status in counts:
    if part_title != last_part:
        if part_words:
            print(f"    part total: {part_words:,} words")
        if part_title:
            print(f"  {part_title.splitlines()[0]}")
        last_part, part_words = part_title, 0
    part_words += words
    st = f"  [{status}]" if status else ""
    print(f"    {n:>3}. {title[:48]:<48} {words:>6,} words{st}")
if part_words and len(counts) > 1:
    print(f"    part total: {part_words:,} words")
print("H1:", *[l for l in out.splitlines() if l.startswith("# ")], sep="\n  ")
print("PROBLEMS (markers):", problems if problems else "none")
if device_report:
    print("Device budgets (04-STYLE.md):")
    for dev_name, n, budget, over in device_report:
        flag = "  OVER BUDGET" if over else ""
        print(f"  {dev_name}: {n}" + (f" / {budget}" if budget is not None else "") + flag)
if S["ai_tells"]:
    print(f"AI-tell candidates (Test 7: judge each against 04-STYLE.md, never auto-fix): "
          f"{sum(len(r[4]) for r in ai_report)}")
    for lang, tid, name, strength, hits in sorted(ai_report, key=lambda r: (r[3] != "strong", -len(r[4]))):
        where = ", ".join(f"L{i}" for i in hits[:8]) + (" ..." if len(hits) > 8 else "")
        print(f"  [{lang} {tid}{' strong' if strength == 'strong' else ''}] {name}: {len(hits)}  {where}")
if S["simile_scan"]:
    print(f"Simile candidates (judge each manually): {len(simile_hits)}")
    for h in simile_hits[:20]: print(h)
if S["emdash_policy"] == "dialogue-only":
    print(f"Em-dash outside dialogue: {len(emdash_hits)}")
    for h in emdash_hits[:20]: print(h)
if S["allowed_names"]:
    print(f"Name-bearing lines (verify usage): {len(name_hits)}")
if S["ngram_scan"]:
    print(f"Repetition candidates (judge against home/echo + allow-list): {len(ngram_report)}")
    for h in ngram_report[:25]: print(h)

# ------------------------------ framework update check -----------------------
# At most once a week, silent offline, never changes anything
# (tools/check_update.py). A frozen book's own copy has no check_update.py
# beside it and skips this, as it should.
try:
    sys.path.insert(0, HERE)
    import check_update
    check_update.run(quiet=True)
except Exception:
    pass
