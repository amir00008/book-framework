# The Keeper's Ledger: book entry point

This folder is one book (`books/the-keepers-ledger`) in a writer-space. The method is shared in `../../book-framework/`. The writer is in `../../_writer/`. This file says what is true of this book only. Rules that apply to every book live in `../../book-framework/process/AI-COLLABORATION.md` and are not repeated here.

## Project in the Claude app

One project per book, with the writer-space folder linked. Its whole instruction, to paste:

```
Book: books/the-keepers-ledger. Read books/the-keepers-ledger/AGENTS.md after the root.
```

## Orient

Read `../../_writer/author.md`, then `../../book-framework/process/AI-COLLABORATION.md`, then the phase table at the top of `../../book-framework/process/BOOK-WORKFLOW.md` and the section for this book's current phase. Then only the numbered file the task needs.

Where the book stands:

- **Phase and chapter status:** `03-OUTLINE.md`
- **What happened last:** newest file in `archive/round-logs/`, then the last commit if this book uses git
- **What is unresolved:** open questions in `02-BRAINSTORM.md`, FLAGS in `05-CONTINUITY.md`, DEFER rows in `06-REVIEWS.md`
- **Shared facts:** if `book.config.json` names a `world`, read `../../_writer/worlds/<world>.md` before checking any date or fact. A contradiction is a FLAG, never a quiet fix.
- **Not onboarded yet** (numbered files still templates): use the book-onboard skill.

Confirm your reading of the state in one sentence before doing anything.

## This book's files

| | |
|---|---|
| `book.config.json` | title, chapter order, scans, docx look, protected terms: the tools read it |
| `01-VISION.md` | what the book is, who for, what it refuses to do |
| `02-BRAINSTORM.md` | open questions, ideas, unverified facts, cut material |
| `03-OUTLINE.md` | chapter map, status, promises and payoffs |
| `04-STYLE.md` | this book's voice contract: it wins over any register in `_writer/` |
| `05-CONTINUITY.md` | characters, canonical calendar, motifs, canon, FLAGS |
| `06-REVIEWS.md` | cold reads, triage, rulings, regression |
| `07-PUBLISHING.md` | positioning, submissions, production |
| `chapters/` | THE SOURCE OF TRUTH: one file per chapter, edited in place |
| `MANUSCRIPT.md`, `MANUSCRIPT.docx`, `PROJECT-PROMPT.md` | build outputs, never edited |

Every folder has a `CONTEXT.md`. Book-only scripts live in `scripts/`. Every file a session makes for this book is saved inside this folder, where that `CONTEXT.md` says, never at the writer-space root or in an app's output folder (rule 20 of the contract).

## Builds (from the writer-space root)

```bash
python3 book-framework/tools/compile.py books/the-keepers-ledger
node book-framework/tools/make_docx.js books/the-keepers-ledger
```

If this book has its own `tools/` folder, it is frozen (locked): build with those copies instead, as the shared tools will tell you.

## This book's standing orders

*Orders that apply to this book only, dated, one per line. Orders that apply to every book belong in `_writer/author.md`.*

- 2026-11-13: This is the framework's example book. It lives in `examples/`, not `books/`, and has no writer-space around it. Build it from the framework folder with `python3 tools/compile.py examples/the-keepers-ledger`.
- 2026-11-13: Evidence mode (Phase 7). AI line edits arrive as tracked changes under an AI author name.
