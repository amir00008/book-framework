# AGENTS.md: writer-space entry point

This folder is one writer's workspace: a shared book framework, the writer's own profile, and their books. Read this file first, then only what the task needs. Do not preload the folder.

## At the start of every session

1. **Framework updates.** Run `python3 book-framework/tools/check_update.py --quiet`. It looks at most once a week and says nothing when offline or when there is nothing new. If it prints, tell the writer once, in a line or two, and offer the steps in `book-framework/README.md` ("Keeping up to date"). Never update the framework on your own. Without a shell, read `.framework-check.json` at the root instead: if its `last_check` is more than a week old and you can fetch web pages, fetch the `version_url` in `book-framework/upstream.json` and compare it with `book-framework/VERSION`. Otherwise skip this step.
2. **The root.** Expected here: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTEXT.md`, `README.md`, `_writer/`, `book-framework/`, `books/`, and hidden dot-files. Anything else, mention once and ask where it belongs. Never move or delete it without the writer's yes.

## Scope: one book per session

1. The session's book is named by the project instructions ("Book: books/<slug>") or by the writer's first message. If neither names one, list `books/` and ask. Never guess.
2. Work only inside that book's folder. Other books are read-only and are opened only when the writer asks.
3. `book-framework/` is read-only during book work. A change to the framework is its own task, asked for by the writer and made by the rules in `book-framework/AGENTS.md`.
4. `_writer/` belongs to the writer. Book work may propose additions there (see `_writer/CONTEXT.md`). It writes nothing there without the writer's yes.
5. A project or session scoped to the writer-space itself (no book named) works on `_writer/`, the root files and, when the writer asks, the framework. It opens `books/` only to read or migrate.

## Where files go

Every file a session makes for a book stays inside that book's folder, where its `CONTEXT.md` says. Never at this root, never in another book, never in an app's default output folder. Writer-space work saves to `_writer/` or the framework. The law is rule 20 in `book-framework/process/AI-COLLABORATION.md`.

## Orient for book work (in this order, then stop)

1. `books/<slug>/AGENTS.md`: this book, where it stands, its own standing orders.
2. `_writer/author.md`: who the writer is and how they want to be worked with.
3. `book-framework/process/AI-COLLABORATION.md`: the contract. It overrides your defaults.
4. `book-framework/process/BOOK-WORKFLOW.md`: the phase table at the top, then only the section for the current phase.

Confirm your reading of the book's state in one sentence before doing anything.

## When the framework is newer than the book

The shared tools always run at the framework's current version, so every build already uses them. What a book records is the version it was last checked against (`framework_version` in `book.config.json`). When `compile.py` notes that the framework is newer:

1. Read the `book-framework/CHANGELOG.md` entries between the two versions, in order, and their "What a book must do" lines.
2. Tell the writer in a few lines what applies to this book (often nothing) and do it on a yes.
3. Set `framework_version` to the current version, rebuild, confirm the manuscript changed only where intended, and commit `framework: <slug> to <version>` if the book uses git.

A frozen book (its own `tools/` folder) is never updated this way.

## Projects in the Claude app

Each project links this writer-space folder. Its instruction says what the session works on.

- **The writer-space itself** (framework, `_writer/`, migrations), no book in scope:
  ```
  Scope: writer-space itself, the framework (book-framework/), _writer/, and the root files. No book is in scope. Open books/ only to read or migrate, never to edit a book's content unless I name it.
  ```
- **One book:** `Book: books/<slug>. Read books/<slug>/AGENTS.md after the root.` Each book's `AGENTS.md` carries its own line, ready to paste.

## Where things are

| Folder | What it is |
|---|---|
| `book-framework/` | The method: process, tools, templates, skills. Shared by every book. See its `README.md`. |
| `_writer/` | The writer: profile, language registers, voice samples, worlds, anything that travels between books. |
| `books/` | One folder per book. Each holds only that book. |

Every folder has a `CONTEXT.md` that says what belongs in it. Unsure where something goes: the book's `_inbox/`, then triage.

## Commands (run from this folder)

```bash
python3 book-framework/tools/new_book.py <slug> --title "Working Title"   # start a book
python3 book-framework/tools/compile.py books/<slug>                     # chapters -> MANUSCRIPT.md + scans
node book-framework/tools/make_docx.js books/<slug>                      # MANUSCRIPT.md -> MANUSCRIPT.docx
python3 book-framework/tools/library_inventory.py --backup <folder>     # after adding to any library/: inventory + backup
python3 book-framework/tools/check_update.py                            # is there a newer framework?
```

`npm install` once inside `book-framework/` before the first docx build. The full list is in `book-framework/tools/CONTEXT.md`.

**On Windows,** run every command here, including the update check at session start, with `py` in place of `python3`. There, `python3` usually opens the Microsoft Store. If neither `py --version` nor `python --version` prints a version, Python is missing. Tell the writer once and point to the Quickstart in `book-framework/README.md`.
