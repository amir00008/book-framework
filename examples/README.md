# examples/

**`the-keepers-ledger/`** is a two-chapter book, invented for this repository, that shows what a book looks like after one round of the method. Open it before you start your own.

- `chapters/` is the book. Chapter 1 still carries a working note at the top, which the compiler strips.
- `MANUSCRIPT.md` is what `compile.py` builds from them. It is a build output and is never edited.
- `04-STYLE.md` has two of the book's own rules and a device budget wired into `book.config.json` as a scan.
- `06-REVIEWS.md` shows a cold read handled the framework's way: the map of findings first, then triage, with one finding vetoed because it fights a rule of the book and one dropped because its quote is not in the text.
- `archive/ai-reviews/` keeps that cold read raw. `archive/round-logs/round-01.md` records the round, including the AI prose that entered the book and what the author did with it (rule 21).

Build it yourself, from the framework folder:

```bash
python3 tools/compile.py examples/the-keepers-ledger
node tools/make_docx.js examples/the-keepers-ledger      # after npm install
```

A real book lives in `books/` inside a writer-space, not here.
