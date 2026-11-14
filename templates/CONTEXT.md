# templates/

Blank forms, copied not edited. Nothing here is ever a book's content or the writer's.

- `writer-space/`: what "onboard my writer space" puts around the framework, namely the root `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTEXT.md`, `.gitignore`, `_writer/` (with the author form and the register and voice-sample guides) and `books/`. Copied by `tools/init_writer_space.py`, which never overwrites.
- `book/`: a new book's folder, with `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `book.config.json`, the numbered files `01` to `07`, and every folder with its `CONTEXT.md`. Copied by `tools/new_book.py`.
- `forms/`: single documents a book fills as it goes:
  - `chapter.md`: a new chapter, saved as `chapters/NN-slug.md`
  - `research-note.md`: one per factual topic, saved into `research/`
  - `round-log.md`: one per round, saved as `archive/round-logs/round-N.md`
  - `handoff.md`: end-of-session handoff, saved into `archive/handoffs/`
  - `reviewer-briefs.md`: paste-ready prompts for cold reads, beta readers, expert reads
  - `manuscript-tests.md`: seven craft tests for a finished draft, run one at a time
  - `project-prompt.md`: how to generate a book's `PROJECT-PROMPT.md`

**Rule:** copy the form to its destination and fill it there. Never fill a template in place.
