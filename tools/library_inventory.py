#!/usr/bin/env python3
"""library_inventory.py: keep track of the files in every book's library/.

A book's library/ holds other writers' books and large source files. It is
gitignored, so git does not back it up. This tool writes books/LIBRARY.md, an
inventory (book, file, size, SHA-256) that the writer-space repository does
version, and can mirror the files to a backup folder and bring them back.

Run from anywhere (it finds the writer-space from its own location):

    python3 book-framework/tools/library_inventory.py                  # write books/LIBRARY.md
    python3 book-framework/tools/library_inventory.py --check          # what is missing or changed here
    python3 book-framework/tools/library_inventory.py --backup DIR     # copy every library file into DIR/<book>/... (adds, never deletes)
    python3 book-framework/tools/library_inventory.py --restore DIR    # copy files listed in LIBRARY.md back from DIR (by hash)

DIR is any folder that is backed up (a cloud-synced folder is ideal). Restore
looks for each listed file by its hash anywhere under DIR, so the backup can be
reorganized freely.
"""
import argparse, hashlib, os, shutil, sys

# The writer-space is the folder that holds book-framework/, wherever this is run from.
WS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOOKS = os.path.join(WS, "books")
OUT = os.path.join(BOOKS, "LIBRARY.md")
if not os.path.isdir(BOOKS) or not os.path.isdir(os.path.join(WS, "book-framework")):
    sys.exit(f"No writer-space around this framework ({WS} has no books/). Onboard the writer-space first.")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def scan():
    rows = []
    for book in sorted(os.listdir(BOOKS)):
        lib = os.path.join(BOOKS, book, "library")
        if not os.path.isdir(lib):
            continue
        for root, dirs, files in os.walk(lib):
            dirs.sort()
            for name in sorted(files):
                if name in ("CONTEXT.md", ".DS_Store", ".gitkeep"):
                    continue
                p = os.path.join(root, name)
                rows.append((book, os.path.relpath(p, lib), os.path.getsize(p), sha256(p)))
    return rows

def read_inventory():
    rows = []
    if not os.path.exists(OUT):
        sys.exit("No books/LIBRARY.md yet. Run without options first.")
    for ln in open(OUT, encoding="utf-8"):
        if ln.startswith("| ") and not ln.startswith("| Book") and not ln.startswith("|---"):
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            if len(c) >= 4 and len(c[3]) == 64:
                rows.append((c[0], c[1].strip("`"), int(c[2].replace(",", "")), c[3]))
    return rows

def human(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024

def write(rows):
    total = sum(r[2] for r in rows)
    lines = [
        "# Library inventory",
        "",
        "Every file in every book's `library/` folder. Those folders are gitignored (other writers' books, large sources), so this list is how they are found again: on a new computer, or after a loss.",
        "",
        "Rebuild: `python3 book-framework/tools/library_inventory.py`. Back up: `... --backup <backed-up folder>`. Bring back: `... --restore <that folder>`. Check: `... --check`.",
        "",
        f"{len(rows)} files, {human(total)}.",
        "",
        "| Book | File (in the book's `library/`) | Bytes | SHA-256 |",
        "|---|---|---:|---|",
    ]
    for b, f, s, h in rows:
        lines.append(f"| {b} | `{f}` | {s:,} | {h} |")
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"OK books/LIBRARY.md: {len(rows)} files, {human(total)}")

def index(dirpath, want_sizes):
    found = {}
    for root, dirs, files in os.walk(dirpath):
        for name in files:
            p = os.path.join(root, name)
            try:
                s = os.path.getsize(p)
            except OSError:
                continue
            if s in want_sizes:
                found.setdefault(sha256(p), p)
    return found

ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group()
g.add_argument("--check", action="store_true")
g.add_argument("--backup", metavar="DIR")
g.add_argument("--restore", metavar="DIR")
a = ap.parse_args()

if a.check:
    listed, here = read_inventory(), {(b, f): h for b, f, s, h in scan()}
    missing = [(b, f) for b, f, s, h in listed if (b, f) not in here]
    changed = [(b, f) for b, f, s, h in listed if (b, f) in here and here[(b, f)] != h]
    unlisted = [k for k in here if k not in {(b, f) for b, f, s, h in listed}]
    for b, f in missing: print(f"MISSING   {b}/library/{f}")
    for b, f in changed: print(f"CHANGED   {b}/library/{f}")
    for b, f in unlisted: print(f"UNLISTED  {b}/library/{f}  (run without options to add it)")
    print("OK: everything listed is here." if not (missing or changed or unlisted) else
          f"{len(missing)} missing, {len(changed)} changed, {len(unlisted)} not yet listed.")
elif a.backup:
    rows = scan(); write(rows)
    have = index(a.backup, {r[2] for r in rows}) if os.path.isdir(a.backup) else {}
    copied = 0
    for b, f, s, h in rows:
        if h in have:
            continue
        dst = os.path.join(a.backup, b, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(BOOKS, b, "library", f), dst)
        copied += 1
    print(f"Backup: {copied} copied, {len(rows) - copied} already there (matched by hash) in {a.backup}")
elif a.restore:
    rows = read_inventory()
    need = [r for r in rows if not os.path.exists(os.path.join(BOOKS, r[0], "library", r[1]))]
    have = index(a.restore, {r[2] for r in need})
    restored, lost = 0, []
    for b, f, s, h in need:
        if h in have:
            dst = os.path.join(BOOKS, b, "library", f)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(have[h], dst); restored += 1
        else:
            lost.append(f"{b}/library/{f}")
    print(f"Restore: {restored} restored, {len(rows) - len(need)} already here.")
    for x in lost: print(f"NOT FOUND in backup: {x}")
else:
    write(scan())
