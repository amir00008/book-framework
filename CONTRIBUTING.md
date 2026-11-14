# Contributing

The Book Framework is a method first and code second. Most of what makes it useful is in `process/` and `templates/`, and every rule in them exists because something went wrong without it. Proposals are welcome. They are judged the same way.

## Before you open a pull request

- **Open an issue first** for anything beyond a typo or a clear bug. Say what went wrong in a real book (or would have), and what the change prevents. "It would be nicer" is not enough. "A reviewer's rewrite entered the manuscript because nothing stopped it" is.
- **Keep it agnostic.** No writer's name, book, language or taste presented as doctrine, and no example taken from a real writer's unpublished book. Language-specific material is data: a key in `tools/languages.json` or `tools/ai_tells.json`.
- **One home per rule.** A new rule for the AI goes into `process/AI-COLLABORATION.md`, and other files point to it rather than repeating it.
- **Do not break existing books.** A new `book.config.json` setting gets a default that reproduces today's output. Python tools use the standard library only.

## The change itself

1. Enter it in `CHANGELOG.md` under the next version, with **What a book must do** (usually nothing) and, where it applies, what an existing writer-space must do.
2. A skill changed? Bump its version line and the framework version it names.
3. Run `python3 tools/smoke_test.py` (after `npm install` for the docx step). It must pass.
4. If the change touches `compile.py`, `make_docx.js` or the templates a book is built from, rebuild a book of your own in a scratch copy and confirm `MANUSCRIPT.md` is byte-identical, or changed only where you meant it to. Say in the pull request which book and what you compared.

## Adding a language pack

A pack is one key, the language's ISO 639-1 code, in two files. Nothing else changes.

1. `tools/languages.json`: number words for chapter headings (`ones`, `tens`, `ord_ones`, `ord_tens`, `join`, and if the language needs them `ord_join` and `ordinal_tens`, see the Spanish pack), the working-note prefixes a writer in that language would use, and `book_defaults` (chapter heading, heading prefixes to strip, back-matter file names and headings).
2. `tools/ai_tells.json`: the Test 7 patterns, if you write in the language and can judge machine prose in it. A pattern is a candidate for a human to judge, never an automatic fix, so prefer patterns that are rare in good prose, and show a few sentences it should and should not match in the pull request.
3. Add a book in the language to `tools/smoke_test.py` and check its headings.

Working-note prefixes are active in every book, so choose ones that cannot open a real paragraph of prose in another language.

## What will not be merged

Anything that lets a tool change a manuscript silently, applies outside feedback without the writer's ruling, keeps a second copy of a chapter, or makes the AI the book's reviewer. Those are the failures the framework exists to prevent.
