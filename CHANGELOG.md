# CHANGELOG

Each version says what changed, what an existing book must do about it, and what an existing writer-space must do. A book records the version it was last checked against in `book.config.json` (`framework_version`), and `compile.py` notes when that is behind.

## 1.2.0 (unreleased)

- **Writer-space README.** Since 1.1.0 the root `AGENTS.md` and `compile.py` have listed `README.md` as part of the writer-space, but nothing created one. New `templates/writer-space/README.md`, for people rather than assistants: what the writer-space repository holds, what it leaves out, how to set it up on a new computer, and how to work in it. `init_writer_space.py` creates it, the writer-space `CONTEXT.md` lists it, and the smoke test checks it.
- **Skills.** writer-space-onboard 1.3.0 creates the README, fills in the writer's name and repository URL, and checks it in the walk test. Re-upload it. The other three skills are unchanged.

**What a book must do:** nothing.

**What an existing writer-space must do:**
1. Run `python3 book-framework/tools/init_writer_space.py`. It adds `README.md` if you have none and overwrites nothing. Replace its two placeholders (your name, your repository URL), or keep the README you already have.
2. Optionally copy the `README.md` line from `templates/writer-space/CONTEXT.md` into your root `CONTEXT.md`.
3. Re-upload the writer-space-onboard skill.

## 1.1.0 (2026-11-13)

The first public release. The framework now lives in its own repository, and a writer-space takes it as a clone (or a downloaded copy) inside `book-framework/`.

- **An assistant, not a ghostwriter.** `process/AI-COLLABORATION.md` now says plainly that how much the AI writes is the writer's choice. The framework is built for assisting (brainstorming, research, editing, verification) and does not forbid more. **Rule 21, AI involvement is on the record:** when AI-drafted prose enters a chapter, the round log says where and what the writer did with it. The round-log form has a new section for it. **Evidence mode** (optional, `BOOK-WORKFLOW.md` Phase 7): the writer edits in Word with Track Changes under their own name, an AI's line edits arrive as tracked changes under an AI author name in the new `archive/ai-edits/`, and every reviewed file is archived before anything is accepted. `_writer/author.md` records whether a writer uses it. `ROADMAP.md` describes the attestation this record will feed.
- **Rule 20, every file stays where it belongs.** In `process/AI-COLLABORATION.md`. Anything a session makes for a book is saved inside that book's folder, where its `CONTEXT.md` says. Never at the writer-space root, never in another book, never in an app's default output folder. Writer-space work saves to `_writer/` or the framework. The writer-space `AGENTS.md` and every skill point to it.
- **Root hygiene.** `compile.py` reports anything at the writer-space root outside the known layout (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTEXT.md`, `README.md`, `_writer/`, `book-framework/`, `books/`, hidden files). It never moves anything.
- **Upstream update check.** New `upstream.json` (where the framework comes from) and `tools/check_update.py`. At most once a week, silent offline, it tells the writer when a newer version exists and points at "Keeping up to date" in `README.md`. It never downloads or changes anything. `compile.py` runs it after every build, and the writer-space `AGENTS.md` runs it at the start of every session. It also names Claude Code skills in `~/.claude/skills/` that are older than the framework's. State is kept per computer in `.framework-check.json` at the writer-space root.
- **Language packs.** New `tools/languages.json` holds number words, working-note prefixes and new-book defaults per language, beside the Test 7 patterns in `tools/ai_tells.json`. `compile.py` and `new_book.py` read it, and a language is added there without touching code. Packs ship for English, Bosnian and **Spanish** (new, with its own Test 7 patterns). Number words now allow single-word forms past nineteen and ordinal compounds built on ordinal tens ("trigésimo primero"). Output is unchanged for every existing book. `freeze_book.py` copies the file into a locked book.
- **Smoke test.** New `tools/smoke_test.py` builds a throwaway writer-space, books in two languages, a docx and a frozen book, and checks the rules the tools enforce. CI runs it on Linux, macOS and Windows.
- **Public repository.** `LICENSE` (MIT), `THIRD_PARTY_NOTICES.md`, `CONTRIBUTING.md`, issue templates, and a release workflow that attaches the packaged skills to each GitHub release. `package-lock.json` is now versioned, so every writer builds with the same docx package.
- **`GEMINI.md`** beside every `CLAUDE.md` (framework, writer-space, book), pointing to `AGENTS.md` for Gemini CLI and Antigravity.
- **Example book.** `examples/the-keepers-ledger/`, two invented chapters after one round: a compiled manuscript, a scan, a cold read triaged with a map, and a round log with its record of AI prose.
- **README** in English and Bosnian (`README.bs.md`). It has a quickstart for a new writer, with how to open the folder in the Claude desktop app, Claude Code, Google Antigravity and other assistants that read `AGENTS.md`. It says what the framework sends over the network (one small file a week, nothing about you) and that what you write with it is yours.
- **Smaller changes.** `library_inventory.py` runs from any folder. `init_writer_space.py` says what to do next. The writer-space `.gitignore` template ignores `book-framework/` (its own repository) and `.framework-check.json`. Examples taken from real books are replaced with neutral ones, "lektor" is explained where it first appears, em dashes and semicolons are gone from the prose, and the migration path for books from the framework's private pre-release layout is retired.
- **Skills 1.2.0.** All four skills: rule 20, the session-start update check, and a version comparison that says when the installed skill is older than the framework's copy. Re-upload them.

**What a book must do:** nothing. Every build stays byte-identical. From the next round on, the round log gets the "AI prose that entered the book" section (copy it from `templates/forms/round-log.md`). A book may copy the new rule-20 sentence from the end of "This book's files" in `templates/book/AGENTS.md` into its own `AGENTS.md`.

**What an existing writer-space must do:**
1. If your writer-space repository tracked `book-framework/`, stop tracking it and take the framework as a clone instead: `git rm -r --cached book-framework`, add `book-framework/` and `.framework-check.json` to `.gitignore` (as in `templates/writer-space/.gitignore`), commit, then put a clone of the public repository in `book-framework/`.
2. Copy the sections "At the start of every session" and "Where files go" from `templates/writer-space/AGENTS.md` into your root `AGENTS.md`, add the `check_update.py` line to its commands, and copy `GEMINI.md` from `templates/writer-space/` (or run `init_writer_space.py`, which adds it and overwrites nothing).
3. Re-upload the skills.

## Before 1.1.0

Versions 1.0.0 to 1.0.4 were private, used by one writer across several books while the method settled. They introduced the shared writer-space (one framework serving every book, the writer's own `_writer/` folder, books holding only their content), the tools (`compile.py` with its scans and one-file-per-chapter guard, `make_docx.js` with standard manuscript format and real footnotes, `extract_review.py`, `compare_returned.py`, `import_manuscript.py`, `freeze_book.py`, `library_inventory.py`), the review discipline (verbatim verification, the map of findings before any fix, regression reads, Test 7 for AI tells), worlds for canon shared across books, and the four skills. A book made with any of them is at 1.0.x and needs nothing to come up to 1.1.0.
