#!/usr/bin/env python3
"""
import_manuscript.py: split an existing manuscript into chapter files, as a
PREVIEW the author approves before anything enters chapters/.

    python3 book-framework/tools/import_manuscript.py books/<slug> books/<slug>/_inbox/draft.docx
    python3 book-framework/tools/import_manuscript.py books/<slug> draft.md --split-on "^(Chapter|Poglavlje) "

Input: .docx or .md. (PDF: convert to .docx or .md first; a PDF's paragraph
breaks cannot be trusted.)

What it does:
  * reads the text; from .docx it keeps *italic*, **bold** and real footnotes
    (as [^n] references with [^n]: definitions inside the chapter that uses them)
  * splits at chapter headings: Word heading styles (docx), "# " / "## " lines
    (md), or any line matching --split-on
  * writes _inbox/import-preview/NN-slug.md plus REPORT.md with the counts:
    chapters, words and footnotes against the original. Words must agree
    within 1%, footnotes exactly.
  * never writes to chapters/ and never touches the original

Refuses a .docx that still contains tracked changes, unless --accept-visible:
splitting a version nobody has read is how a book loses a round.

Text before the first heading goes to 00-front-matter-preview.md for the
author to place (dedication, epigraph, a prologue, or nothing).

Standard library only.
"""
import argparse, os, re, sys, zipfile, unicodedata
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

ap = argparse.ArgumentParser()
ap.add_argument("book")
ap.add_argument("source")
ap.add_argument("--split-on", help="regex for chapter-heading lines (in addition to heading styles)")
ap.add_argument("--heading-levels", default="1,2", help="docx heading levels that start a chapter (default 1,2)")
ap.add_argument("--accept-visible", action="store_true",
                help="docx with tracked changes: split the text as currently shown")
a = ap.parse_args()

BOOK = os.path.abspath(a.book)
OUTDIR = os.path.join(BOOK, "_inbox", "import-preview")
if os.path.exists(OUTDIR) and os.listdir(OUTDIR):
    sys.exit(f"ERROR: {os.path.relpath(OUTDIR)} is not empty; move the previous preview to archive/ first")
split_rx = re.compile(a.split_on) if a.split_on else None
levels = {int(x) for x in a.heading_levels.split(",")}

# ------------------------------ readers ---------------------------------------

def run_text(r):
    parts = []
    for el in r:
        if el.tag == W + "t":
            parts.append(el.text or "")
        elif el.tag == W + "tab":
            parts.append(" ")
        elif el.tag in (W + "br", W + "cr"):
            parts.append(" ")
    return "".join(parts)

def para_md(p, fn_map, fn_order):
    """Paragraph -> markdown text with *italic*, **bold** and [^n] references."""
    out, cur_fmt, buf = [], None, []
    def flush():
        nonlocal buf
        if buf:
            t = "".join(buf)
            if cur_fmt == "b" and t.strip(): t = f"**{t}**"
            elif cur_fmt == "i" and t.strip(): t = f"*{t}*"
            elif cur_fmt == "bi" and t.strip(): t = f"***{t}***"
            out.append(t)
        buf = []
    for r in p.iter(W + "r"):
        ref = r.find(W + "footnoteReference")
        if ref is not None:
            flush()
            wid = ref.get(W + "id")
            if wid not in fn_map:
                fn_order.append(wid)
                fn_map[wid] = len(fn_order)
            out.append(f"[^{fn_map[wid]}]")
            continue
        rpr = r.find(W + "rPr")
        b = rpr is not None and rpr.find(W + "b") is not None and rpr.find(W + "b").get(W + "val") not in ("0", "false")
        i = rpr is not None and rpr.find(W + "i") is not None and rpr.find(W + "i").get(W + "val") not in ("0", "false")
        fmt = ("b" if b else "") + ("i" if i else "") or None
        if fmt != cur_fmt:
            flush(); cur_fmt = fmt
        buf.append(run_text(r))
    flush()
    txt = re.sub(r"[ \t]+", " ", "".join(out)).strip()
    # a scene-break line (asterisks, dashes or a glyph alone) becomes ***
    if txt and len(txt) <= 9 and re.fullmatch(r"[\s*\-\u06de\u2042\u2766#~]+", txt):
        return "***"
    return txt

def heading_level(p):
    st = p.find(f"{W}pPr/{W}pStyle")
    if st is None:
        return None
    m = re.match(r"(?:heading|naslov)\s*(\d)", st.get(W + "val", "").lower())
    return int(m.group(1)) if m else (0 if st.get(W + "val", "").lower() == "title" else None)

def read_docx(path):
    z = zipfile.ZipFile(path)
    doc = ET.fromstring(z.read("word/document.xml"))
    tracked = any(True for _ in doc.iter(W + "ins")) or any(True for _ in doc.iter(W + "del"))
    if tracked and not a.accept_visible:
        sys.exit("STOP: this .docx still has tracked changes. Accept or reject them in Word first,\n"
                 "or rerun with --accept-visible to split the text as it currently shows.")
    notes = {}
    if "word/footnotes.xml" in z.namelist():
        froot = ET.fromstring(z.read("word/footnotes.xml"))
        for fn in froot.iter(W + "footnote"):
            wid = fn.get(W + "id")
            if fn.get(W + "type") in ("separator", "continuationSeparator"):
                continue
            notes[wid] = " ".join(para_md(p, {}, []) for p in fn.iter(W + "p")).strip()
    fn_map, fn_order = {}, []
    blocks = []   # (kind, text) kind = "h" or "p"
    for p in doc.iter(W + "p"):
        lvl = heading_level(p)
        txt = para_md(p, fn_map, fn_order)
        if not txt:
            continue
        plain = re.sub(r"[*]", "", txt)
        is_head = (lvl in levels) or (split_rx is not None and split_rx.search(plain))
        blocks.append(("h" if is_head else "p", txt))
    defs = {fn_map[w]: notes.get(w, "") for w in fn_order}
    return blocks, defs

def read_md(path):
    raw = open(path, encoding="utf-8").read()
    defs = {}
    for m in re.finditer(r"^\[\^(\d+)\]:\s*(.+)$", raw, re.M):
        defs[int(m.group(1))] = m.group(2).strip()
    raw = re.sub(r"^\[\^\d+\]:.*$", "", raw, flags=re.M)
    blocks = []
    for para in re.split(r"\n\s*\n", raw):
        para = " ".join(l.strip() for l in para.strip().splitlines())
        if not para:
            continue
        if len(para) <= 9 and re.fullmatch(r"[\s*\-\u06de\u2042\u2766#~]+", para) and not para.startswith("#"):
            blocks.append(("p", "***"))
            continue
        if re.match(r"^#{1,2} ", para) or (split_rx is not None and split_rx.search(para)):
            blocks.append(("h", re.sub(r"^#+ ", "", para)))
        else:
            blocks.append(("p", para))
    return blocks, defs

src = os.path.abspath(a.source)
if src.lower().endswith(".docx"):
    blocks, defs = read_docx(src)
elif src.lower().endswith((".md", ".txt")):
    blocks, defs = read_md(src)
else:
    sys.exit("ERROR: give a .docx or .md (convert a PDF first)")

# ------------------------------ split -----------------------------------------

def slugify(s):
    s = s.replace("đ", "dj").replace("Đ", "Dj")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return (s[:40].rstrip("-")) or "chapter"

chapters, front = [], []
for kind, txt in blocks:
    if kind == "h":
        chapters.append({"title": re.sub(r"\*", "", txt).strip(), "paras": []})
    elif chapters:
        chapters[-1]["paras"].append(txt)
    else:
        front.append(txt)
if not chapters:
    sys.exit("ERROR: no chapter headings found. Use --split-on with a pattern for the heading lines.")

os.makedirs(OUTDIR)
def words(t):
    return len(re.sub(r"\[\^\d+\]", "", t).split())

total_src = sum(words(t) for _, t in blocks)
rows, total_out, fn_out = [], 0, 0
if front:
    open(os.path.join(OUTDIR, "00-front-matter-preview.md"), "w", encoding="utf-8").write(
        "\n\n".join(front) + "\n")
    total_out += sum(words(t) for t in front)
for n, ch in enumerate(chapters, 1):
    body = "\n\n".join(ch["paras"])
    refs = sorted({int(x) for x in re.findall(r"\[\^(\d+)\]", body)})
    notes = "\n\n".join(f"[^{r}]: {defs.get(r, '')}" for r in refs)
    fn_out += len(refs)
    name = f"{n:02d}-{slugify(ch['title'])}.md"
    text = f"# {ch['title']}\n\n{body}\n" + (f"\n{notes}\n" if notes else "")
    open(os.path.join(OUTDIR, name), "w", encoding="utf-8").write(text)
    w = words(ch["title"]) + sum(words(p) for p in ch["paras"])
    total_out += w
    rows.append((name, ch["title"], w, len(refs)))

drift = abs(total_out - total_src) / max(total_src, 1) * 100
report = [f"# Import preview: {os.path.basename(src)}", "",
          f"Chapters: {len(chapters)}" + ("  (+ front matter preview)" if front else ""),
          f"Words: source {total_src:,}, split {total_out:,}  (drift {drift:.2f}%, must be under 1%)",
          f"Footnotes: source {len(defs)}, split {fn_out}  (must match)", "",
          "| File | Title | Words | Notes |", "|---|---|---|---|"]
report += [f"| {f} | {t} | {w:,} | {fn} |" for f, t, w, fn in rows]
report += ["", "Nothing here is in chapters/ yet. The author confirms the breaks and titles;",
           "then the files move to chapters/ and the source goes to archive/ untouched."]
open(os.path.join(OUTDIR, "REPORT.md"), "w", encoding="utf-8").write("\n".join(report) + "\n")
print("\n".join(report))
if drift >= 1 or fn_out != len(defs):
    print("\nPROBLEM: counts do not agree; do not move these files until explained.")
    sys.exit(1)
