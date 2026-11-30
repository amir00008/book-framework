# tools/

Scripts shared by every book. Run from the writer-space root, with the book's path. Or from inside a book, with no path. They read the book's `book.config.json` and are never edited for one book: a book-only script goes in that book's `scripts/`.

```bash
# On Windows, py in place of python3 (README.md, Quickstart).
# books
python3 book-framework/tools/new_book.py <slug> --title "Working Title"   # create books/<slug>/
python3 book-framework/tools/compile.py books/<slug>                     # chapters -> MANUSCRIPT.md + scans
node book-framework/tools/make_docx.js books/<slug>                      # MANUSCRIPT.md -> MANUSCRIPT.docx
python3 book-framework/tools/extract_review.py <reviewed.docx> -o round-N-edits.md   # tracked changes + comments
python3 book-framework/tools/compare_returned.py books/<slug> <returned.docx|.md>    # what an editor changed
python3 book-framework/tools/import_manuscript.py books/<slug> <manuscript.docx|.md> # split into a chapter preview
python3 book-framework/tools/freeze_book.py books/<slug>                 # Lock: give the book its own tools

# the writer-space and the framework
python3 book-framework/tools/init_writer_space.py                        # root files, _writer/, books/ (never overwrites)
python3 book-framework/tools/package_skills.py                           # skills/ -> skills/dist/*.skill
python3 book-framework/tools/library_inventory.py [--check | --backup DIR | --restore DIR]   # books/LIBRARY.md: every library/ file, backed up and restorable
python3 book-framework/tools/check_update.py [--now | --quiet | --off | --on]   # is there a newer framework? (weekly, silent offline, changes nothing)

# the framework itself
python3 tools/smoke_test.py                                              # throwaway writer-space, every tool, must pass before a release
```

- `compile.py` stops on a versioned chapter copy or two files with one number, keeps the previous build as `MANUSCRIPT.prev.md` and reports the diff, prints chapter status from the optional header in each chapter file, warns when the book's `framework_version` is behind.
- `make_docx.js` writes real Word footnotes from `[^n]` and reports unmatched ones. Needs `npm install` once in `book-framework/`.
- `library_inventory.py` lists every file in every book's gitignored `library/` (size and SHA-256) in `books/LIBRARY.md`, which the writer-space repository versions. `--backup DIR` copies them to a backed-up folder (adds, never deletes). `--restore DIR` brings them back on a new computer, found by hash.
- `check_update.py` reads `upstream.json`, looks at most once a week, keeps its state in `.framework-check.json` at the writer-space root, and is silent offline. It never downloads or changes anything. `compile.py` runs it after every build.
- `compile.py` also reports anything at the writer-space root outside the known layout (rule 20 of the contract).
- `languages.json` holds the language packs: number words for chapter headings, working-note prefixes, and the defaults `new_book.py` writes for a new book. `ai_tells.json` holds the Test 7 patterns per language. Add a language by adding a key to each.
- Python scripts use the standard library only.

**Not here:** anything about one book's content.
