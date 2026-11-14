# _writer/

**The writer, not any one book.** Everything here travels from book to book and grows as the writer works. It is the only personal folder in the writer-space: keep the writer-space repository private, and never copy this folder into a book.

## What lives here

- `author.md`: who the writer is, the books they have written, their voice, how they work, their standing orders to the AI, their defaults for a new book, and dated lessons from each book. Every session reads it.
- `registers/`: portable language contracts, one per language or register the writer works in. See `registers/README.md`.
- `manuscript-style.json`: the writer's manuscript look (dialogue mark, scene break, font, spacing). It overrides standard manuscript format for every book. A book overrides it in its own config.
- `voice-samples/`: short passages that sound unmistakably like the writer. See `voice-samples/README.md`.
- Anything else the writer decides belongs to them rather than to a book: their own rules, a personal test battery, a glossary they reuse, notes on reviewers they trust. Add a file or folder, give it a one-line entry in this list, and it is part of the profile.

## How it grows

From the first book, not only at the end of one.

- **Starting a book** adds a row to the book table in `author.md`.
- **During any book**, the AI watches for things that belong to the writer rather than the book: a ruling made a second time in a second book, a language rule, a lesson from an editor, a standing order said in passing ("never do X without asking"). It offers once, names the file it would go into, and writes only on a yes. A new kind of thing gets a new file, proposed by name, never created silently.
- **Finishing a book** (Phase 12) is a review of what accumulated, plus the book's lessons, dated.

## The line between writer and book

A book's `04-STYLE.md` is that book's voice contract and always wins inside that book. The files here are the writer's defaults: they seed a new book's contract, and a book may depart from them on purpose. When it does, the departure is recorded in the book's `04-STYLE.md`, and what the book taught comes back here as a dated lesson, not as a silent edit to the default.

**Not here:** anything true of only one book (that book's numbered files), the method (`../book-framework/`).
