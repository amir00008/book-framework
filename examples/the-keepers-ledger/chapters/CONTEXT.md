# chapters/

**THE SOURCE OF TRUTH.** The book is these files. `MANUSCRIPT.md` and `MANUSCRIPT.docx` are build outputs and are never edited.

- **One file per chapter, edited in place.** Named `NN-slug.md` with a two-digit order prefix. Never a second copy: no `-v2`, `-new`, `-final`, `-revised`, `-old`, `-copy`, unless the author asks for one by name. History lives in git, or in the round log and `MANUSCRIPT.prev.md`. `compile.py` stops if it finds a versioned copy or two files with the same number.
- Start a chapter from `../../book-framework/templates/forms/chapter.md`.
- One blank line between paragraphs. A paragraph with internal newlines is a compile error, because Word would merge them.
- Optional status header at the very top, which `compile.py` reports next to the word count:

  ```
  ---
  status: first-draft
  ---
  ```

- Order comes from `parts` in `book.config.json`. Keep it in sync with `03-OUTLINE.md`. A chapter file not listed there is reported, not compiled.

**Not here:** notes about a chapter (working notes go above the first `---` inside it, or in `02-BRAINSTORM.md`), old drafts (`archive/`), review copies (`archive/author-reviews/`).
