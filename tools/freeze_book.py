#!/usr/bin/env python3
"""
freeze_book.py: give a locked book its own copy of the build tools.

    python3 book-framework/tools/freeze_book.py books/<slug>

Part of Phase 10 (Lock). The shared tools keep improving; a locked book must
keep building exactly as it did the day it was locked. This copies compile.py,
make_docx.js, ai_tells.json and languages.json into books/<slug>/tools/, copies the writer's
manuscript style into the book's own config, and records the framework version in book.config.json ("frozen_at"). From then on the shared
tools refuse to build that book and point at its own copy.

To unfreeze (reopen the book for a new edition), delete books/<slug>/tools/
and remove "frozen_at". Do that deliberately, with a dated note in the book's
newest round log.

The book's docx build needs the `docx` npm package. A frozen book resolves it
from book-framework/node_modules through NODE_PATH, so no second install:
    NODE_PATH=book-framework/node_modules node books/<slug>/tools/make_docx.js books/<slug>
"""
import json, os, shutil, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMEWORK = os.path.dirname(HERE)

if len(sys.argv) < 2:
    sys.exit(__doc__)
BOOK = os.path.abspath(sys.argv[1])
cfg_path = os.path.join(BOOK, "book.config.json")
if not os.path.exists(cfg_path):
    sys.exit(f"ERROR: no book.config.json in {BOOK}")
dest = os.path.join(BOOK, "tools")
if os.path.exists(dest):
    sys.exit(f"ERROR: {dest} already exists; the book is already frozen")

os.makedirs(dest)
for f in ("compile.py", "make_docx.js", "ai_tells.json", "languages.json"):
    shutil.copyfile(os.path.join(HERE, f), os.path.join(dest, f))

version = open(os.path.join(FRAMEWORK, "VERSION")).read().strip()
cfg = json.load(open(cfg_path, encoding="utf-8"))
# Snapshot the writer's manuscript style into the book, so a later change to
# _writer/manuscript-style.json cannot alter a locked book.
wpath = os.path.join(BOOK, "..", "..", "_writer", "manuscript-style.json")
if os.path.exists(wpath):
    wstyle = {k: v for k, v in json.load(open(wpath, encoding="utf-8")).items() if not k.startswith("_")}
    docx = cfg.setdefault("docx", {})
    for k, v in wstyle.items():
        docx.setdefault(k, v)
cfg["frozen_at"] = {"framework_version": version, "date": datetime.date.today().isoformat()}
json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(cfg_path, "a", encoding="utf-8").write("\n")
print(f"OK frozen at framework {version}: {os.path.relpath(dest)}")
