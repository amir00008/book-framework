#!/usr/bin/env python3
"""
new_book.py: create a new book folder in the writer-space from templates/book/.

    python3 book-framework/tools/new_book.py <slug> --title "Working Title" [--author "Name"] [--language en]

Creates books/<slug>/ with the numbered files, the folder skeleton, AGENTS.md,
CLAUDE.md and book.config.json. Refuses to touch an existing folder. Does not
run git: whether the book is a repository is the writer's choice (see
process/GITHUB-SETUP.md). A working title is fine; it can change any time in
book.config.json and the folder can be renamed later.
"""
import argparse, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMEWORK = os.path.dirname(HERE)
SPACE = os.path.dirname(FRAMEWORK)
TEMPLATE = os.path.join(FRAMEWORK, "templates", "book")

ap = argparse.ArgumentParser()
ap.add_argument("slug", help="folder name, lowercase-with-dashes (e.g. the-river-book)")
ap.add_argument("--title", required=True)
ap.add_argument("--author", default="")
ap.add_argument("--language", default="en", help="prose language code, a key in tools/languages.json (en, bs, ...)")
a = ap.parse_args()

if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.slug):
    sys.exit("ERROR: slug must be lowercase letters, digits and dashes")
dest = os.path.join(SPACE, "books", a.slug)
if os.path.exists(dest):
    sys.exit(f"ERROR: {os.path.relpath(dest, SPACE)} already exists; nothing changed")

shutil.copytree(TEMPLATE, dest)

version = open(os.path.join(FRAMEWORK, "VERSION")).read().strip()
cfg_path = os.path.join(dest, "book.config.json")
cfg = json.load(open(cfg_path, encoding="utf-8"))
cfg["framework_version"] = version
cfg["title"] = a.title.upper()
cfg["author"] = a.author or cfg["author"]
cfg["language"] = a.language
# Language defaults are data (tools/languages.json), never code.
langs = json.load(open(os.path.join(HERE, "languages.json"), encoding="utf-8"))
if a.language in langs and not a.language.startswith("_"):
    cfg.update(langs[a.language].get("book_defaults", {}))
else:
    print(f"NOTE: no defaults for language '{a.language}' in tools/languages.json. "
          f"English chapter headings and number words are used. Add the language there "
          f"to give it its own.")
json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(cfg_path, "a", encoding="utf-8").write("\n")

for name in ("AGENTS.md",):
    p = os.path.join(dest, name)
    txt = open(p, encoding="utf-8").read()
    txt = txt.replace("{{TITLE}}", a.title).replace("{{SLUG}}", a.slug)
    open(p, "w", encoding="utf-8").write(txt)

print(f"OK books/{a.slug}/ created from framework {version}")
print(f"   title: {a.title}   language: {a.language}")
print("Next: onboard it (book-onboard skill), or drop material into its _inbox/ first.")
