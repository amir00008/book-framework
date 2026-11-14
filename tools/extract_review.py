#!/usr/bin/env python3
"""
extract_review.py: pull tracked changes and comments out of a reviewed .docx.

Part of the Book Framework. Phase 7 of process/BOOK-WORKFLOW.md: the author reviews
MANUSCRIPT.docx in Word with Track Changes on, the file is archived under a new
round number, and this script turns it into a list of edits to apply to the
chapter sources.

    python3 book-framework/tools/extract_review.py books/<slug>/archive/author-reviews/author-review-4.docx
    python3 book-framework/tools/extract_review.py review.docx --since 2026-08-01 -o round-4-edits.md
    python3 book-framework/tools/extract_review.py review.docx --author "Your Name" --context 300

Output is markdown on stdout (or to -o), grouped by paragraph, in document
order: insertions, deletions, and comments with the exact text they are
anchored to.

No dependencies: standard library only (a .docx is a zip of XML).

WHAT THIS SCRIPT DOES NOT DO: it does not touch your chapter files. Applying an
edit is a separate, deliberate act. Locate the target string in the chapter
file, assert it occurs exactly once, assert every target in the batch BEFORE
writing any of them, then edit. See book-framework/process/AI-COLLABORATION.md.
"""

import argparse, io, os, re, sys, zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def tag(elem_tag):
    return elem_tag[len(W):] if elem_tag.startswith(W) else elem_tag


def squeeze(s, limit=None):
    s = re.sub(r"\s+", " ", s).strip()
    if limit and len(s) > limit:
        half = limit // 2
        s = s[:half].rstrip() + " […] " + s[-half:].lstrip()
    return s


def parse_comments(zf):
    """id -> {author, date, initials, text}"""
    out = {}
    if "word/comments.xml" not in zf.namelist():
        return out
    root = ET.fromstring(zf.read("word/comments.xml"))
    for c in root.iter(W + "comment"):
        cid = c.get(W + "id")
        text = "".join(t.text or "" for t in c.iter(W + "t"))
        out[cid] = {
            "author": c.get(W + "author", ""),
            "date": (c.get(W + "date") or "")[:10],
            "text": squeeze(text),
        }
    return out


def parse_document(zf):
    """Walk document.xml in order. Returns (paragraphs, comment_anchors)."""
    paragraphs, anchors = [], {}
    para_no = 0
    text_buf, ins, dels = [], [], []
    ins_stack, del_stack = [], []
    open_comments = {}

    def emit_text(s):
        if not s:
            return
        # context is rendered in diff notation: [-deleted-] {+inserted+}
        if del_stack:
            text_buf.append("[-" + s + "-]")
        elif ins_stack:
            text_buf.append("{+" + s + "+}")
        else:
            text_buf.append(s)
        if ins_stack:
            ins_stack[-1]["buf"].append(s)
        if del_stack:
            del_stack[-1]["buf"].append(s)
        for buf in open_comments.values():
            buf.append(s)

    stream = io.BytesIO(zf.read("word/document.xml"))
    for event, elem in ET.iterparse(stream, events=("start", "end")):
        t = tag(elem.tag)

        if event == "start":
            if t == "ins":
                ins_stack.append({"author": elem.get(W + "author", ""),
                                  "date": (elem.get(W + "date") or "")[:10],
                                  "buf": []})
            elif t == "del":
                del_stack.append({"author": elem.get(W + "author", ""),
                                  "date": (elem.get(W + "date") or "")[:10],
                                  "buf": []})
            elif t == "commentRangeStart":
                open_comments[elem.get(W + "id")] = []
            continue

        # end events
        if t in ("t", "delText"):
            emit_text(elem.text or "")
        elif t == "tab":
            emit_text(" ")
        elif t in ("br", "cr"):
            emit_text(" ")
        elif t == "ins" and ins_stack:
            rec = ins_stack.pop()
            s = "".join(rec["buf"])
            if s.strip():
                ins.append((rec["author"], rec["date"], s))
        elif t == "del" and del_stack:
            rec = del_stack.pop()
            s = "".join(rec["buf"])
            if s.strip():
                dels.append((rec["author"], rec["date"], s))
        elif t == "commentRangeEnd":
            cid = elem.get(W + "id")
            if cid in open_comments:
                anchors[cid] = (para_no + 1, squeeze("".join(open_comments.pop(cid))))
        elif t == "p":
            para_no += 1
            body = "".join(text_buf)
            if ins or dels:
                paragraphs.append({"n": para_no, "text": body,
                                   "ins": ins, "del": dels})
            text_buf, ins, dels = [], [], []
            elem.clear()

    return paragraphs, anchors


def in_window(date, since, until):
    if since and (not date or date < since):
        return False
    if until and (not date or date > until):
        return False
    return True


def main():
    ap = argparse.ArgumentParser(description="Extract tracked changes and comments from a .docx")
    ap.add_argument("docx")
    ap.add_argument("-o", "--out", help="write markdown here instead of stdout")
    ap.add_argument("--since", help="only changes on or after this date (YYYY-MM-DD)")
    ap.add_argument("--until", help="only changes on or before this date (YYYY-MM-DD)")
    ap.add_argument("--author", help="only changes by this author (substring match)")
    ap.add_argument("--context", type=int, default=220,
                    help="characters of paragraph context to print (0 = whole paragraph)")
    args = ap.parse_args()

    if not os.path.exists(args.docx):
        sys.exit(f"not found: {args.docx}")

    with zipfile.ZipFile(args.docx) as zf:
        comments = parse_comments(zf)
        paragraphs, anchors = parse_document(zf)

    def keep(author, date):
        if args.author and args.author.lower() not in (author or "").lower():
            return False
        return in_window(date, args.since, args.until)

    lines = []
    lines.append(f"# Review extraction: {os.path.basename(args.docx)}")
    filters = [f for f in (
        f"since {args.since}" if args.since else None,
        f"until {args.until}" if args.until else None,
        f"author ~ {args.author}" if args.author else None) if f]
    if filters:
        lines.append(f"\n*Filtered: {', '.join(filters)}*")

    n_ins = n_del = 0
    body = []
    for p in paragraphs:
        ins = [x for x in p["ins"] if keep(x[0], x[1])]
        dels = [x for x in p["del"] if keep(x[0], x[1])]
        if not ins and not dels:
            continue
        n_ins += len(ins)
        n_del += len(dels)
        body.append(f"\n## Paragraph {p['n']}\n")
        body.append(f"> {squeeze(p['text'], args.context or None)}\n")
        for a, d, s in dels:
            body.append(f"- **DEL** ({a or 'unknown'}, {d or 'no date'}): `{squeeze(s)}`")
        for a, d, s in ins:
            body.append(f"- **INS** ({a or 'unknown'}, {d or 'no date'}): `{squeeze(s)}`")

    kept_comments = [(cid, c) for cid, c in sorted(comments.items(), key=lambda kv: int(kv[0]))
                     if keep(c["author"], c["date"])]

    lines.append(f"\n**{n_ins} insertions, {n_del} deletions, "
                 f"{len(kept_comments)} comments** "
                 "(paragraph context is shown in diff notation: [-deleted-] {+inserted+}).\n")
    lines.append("\n---\n")
    lines.extend(body)

    if kept_comments:
        lines.append("\n\n---\n\n# Comments\n")
        for cid, c in kept_comments:
            para, anchored = anchors.get(cid, ("?", ""))
            lines.append(f"\n### Comment {cid}, {c['author'] or 'unknown'}, {c['date'] or 'no date'} "
                         f"(paragraph {para})\n")
            if anchored:
                lines.append(f"> on: {squeeze(anchored, args.context or None)}\n")
            lines.append(f"**{c['text']}**")

    lines.append("\n\n---\n\n"
                 "*Next: apply each change to the chapter source with exact-match replacement. "
                 "Assert every target string exists exactly once BEFORE writing any of them. "
                 "After each deletion, re-read the surrounding paragraphs for duplicates and orphans. "
                 "Then recompile, diff against the last committed compile, and run the scans.*\n")

    text = "\n".join(lines)
    if args.out:
        open(args.out, "w", encoding="utf-8").write(text)
        print(f"wrote {args.out}: {n_ins} insertions, {n_del} deletions, {len(kept_comments)} comments")
    else:
        print(text)


if __name__ == "__main__":
    main()
