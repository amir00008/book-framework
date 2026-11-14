# AGENTS.md: Book Framework

This folder is the method, shared by every book in a writer-space. It holds nothing about any writer or any book. `CLAUDE.md` (one line, `@AGENTS.md`) and `GEMINI.md` only point here, so every assistant reads this same file.

Find your case, then stop reading here.

**1. You are working on a book.** You are in the wrong file. Start from the writer-space `AGENTS.md` one level up, then the book's own `AGENTS.md`.

**2. There is no writer-space around this folder yet** (no `AGENTS.md` and no `_writer/` beside `book-framework/`). The writer wants one set up: use the writer-space-onboard skill, or follow `skills/writer-space-onboard/SKILL.md` by hand. Its first step is `python3 book-framework/tools/init_writer_space.py`.

**3. This folder is not inside a writer-space at all** (it is the framework's own repository, cloned on its own). You are working on the framework. Follow the rules below, and test in a scratch writer-space, never in the folder around this one.

**4. You are changing the framework.**

1. It is its own task, asked for by the writer or the maintainer. Book sessions treat this folder as read-only.
2. Every change is announced with its reason, and entered in `CHANGELOG.md` under the next version, with what a book must do about it (usually nothing, sometimes a migration note for a numbered file) and what an existing writer-space must do.
3. Keep it agnostic. No writer's name, language, book or rule belongs here, and no example may come from a real writer's book. Language-specific material is data (a key in `tools/languages.json` or `tools/ai_tells.json`), never doctrine and never code.
4. One home per rule. The laws and the AI's rules live in `process/AI-COLLABORATION.md`. Other files point to it.
5. Tools keep backward compatibility with existing `book.config.json` files: a new setting gets a default. Python tools use the standard library only.
6. Test before calling it done. `python3 tools/smoke_test.py` builds a throwaway writer-space, books in two languages, a docx and a frozen book, and must pass. Then rebuild at least one real book in a scratch copy and confirm `MANUSCRIPT.md` is byte-identical (unless the change is meant to alter it, and then only where intended).
7. After a skill changes: bump its version line and the framework version it names, run `tools/package_skills.py`, and say in the CHANGELOG that the skills must be refreshed.
8. Every file a session makes stays where it belongs (rule 20 in `process/AI-COLLABORATION.md`). Framework work saves inside this folder, scratch work in a temporary folder that is deleted afterwards.

**Releasing a version.** `VERSION` and the CHANGELOG heading agree, the smoke test passes, the commit is tagged `vX.Y.Z` and pushed. The release workflow builds the `.skill` files and attaches them to the GitHub release. Writer-spaces learn about it through `tools/check_update.py`, which reads `upstream.json`.

Map: `README.md` (what this is, quickstart), `process/` (doctrine), `tools/` (scripts), `templates/` (forms, the writer-space and book skeletons), `skills/` (AI skills), `VERSION`, `CHANGELOG.md`, `upstream.json` (where updates come from), `CONTRIBUTING.md`, `LICENSE`.
