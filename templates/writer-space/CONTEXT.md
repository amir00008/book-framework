# writer-space/

One writer, many books, one method.

- `AGENTS.md` (with `CLAUDE.md` and `GEMINI.md`, which only point to it) routes any AI assistant: session start, scope rules, read order, commands.
- `README.md` is for people: what this writer-space holds, what it leaves out, and how to set it up on a new computer. It is also the page a private repository shows.
- `book-framework/` is the method, identical for every writer who uses it. It is a copy of the public Book Framework (a `git clone`, or a downloaded folder) and is replaced by a newer version without touching a book or the writer's files.
- `_writer/` is the only personal folder: who the writer is, how they write, what they have learned. It travels from book to book and grows as they work.
- `books/` holds the books, one folder each.

Nothing else belongs at this root. A file made for a book lives in that book's folder (rule 20 in `book-framework/process/AI-COLLABORATION.md`).

**Sharing.** The framework is public and contains nothing personal. To give another writer the method, point them at its repository. Never share `_writer/` or `books/` by accident: the writer-space repository, if there is one, should be private.

**Version control is optional everywhere.** The writer-space can be one private repository (`_writer/` and these root files), each book can be its own, the framework is its own clone, or none of it is under git. The process works either way. See `book-framework/process/GITHUB-SETUP.md`.
