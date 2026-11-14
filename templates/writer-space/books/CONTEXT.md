# books/

One folder per book, created with `python3 book-framework/tools/new_book.py <slug> --title "..."` (or say "start a new book"). Each holds only that book: its numbered files, `chapters/`, `research/`, `archive/` and its own `AGENTS.md` and `book.config.json`. Process, tools and templates are shared from `../book-framework/`. The writer is in `../_writer/`.

A book may be its own git repository, or not. This folder is ignored by the writer-space repository either way.

Folder names are lowercase-with-dashes and may change when a working title becomes a real one. Rename the folder, update the project instructions that name it, and nothing else needs to change.

`LIBRARY.md` lists every file in every book's `library/` (gitignored, so not in any repository) with its size and hash. After adding a file to a library: `python3 book-framework/tools/library_inventory.py --backup <backed-up folder>`. On a new computer: `--restore <that folder>`.

**Not here:** anything shared between books (`../book-framework/`), anything about the writer (`../_writer/`).
