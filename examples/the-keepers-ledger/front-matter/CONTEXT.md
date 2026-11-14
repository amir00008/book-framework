# front-matter/

What the compiler places before the first chapter.

- `dedication.md`: its own centered page after the title page. Every paragraph until the first chapter stays on that page.

- Anything named in `front_matter` in `book.config.json` (a foreword, a preface, an author's word): a headed section after the dedication, before part one, in the listed order. A file listed but missing is skipped.

A heading line at the top of `dedication.md` (`# Dedication`) is a label and is not printed. Title, subtitle and author name come from `book.config.json`.
