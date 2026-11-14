---
name: writer-profile
description: Grow the writer's own folder (_writer/) in a Book Framework writer-space: update the author profile, build or update a language register from measured evidence, choose voice samples, build a shared world (canon across books), and run the end-of-book review that carries lessons forward. Use when the user says "update my profile", "add this to my profile", "build a register", "make a register from this book", "what did the lektor teach us", "pick voice samples", "build a world", "shared canon", "check the world", "end of book", "carry forward", or when a book session has gathered rulings or lessons that belong to the writer rather than the book.
---

# Writer profile (skill 1.2.0)

`_writer/` is the writer, not any one book: `author.md`, `registers/`, `voice-samples/`, and whatever else the writer keeps there (listed in `_writer/CONTEXT.md`). Every book reads it. This skill grows it. It proposes and the writer rules. Nothing in `_writer/` changes without a yes.

Read first: `_writer/CONTEXT.md`, `_writer/author.md`, and `book-framework/process/AI-COLLABORATION.md`. When a book is in scope, its `AGENTS.md`, `04-STYLE.md` and newest round logs.

**The framework's files are the authority.** This skill was written for framework 1.1.0. Compare the version line above with the one in `book-framework/skills/writer-profile/SKILL.md`. If that copy is newer, the installed skill is out of date. Tell the writer once (`book-framework/README.md`, "Keeping up to date") and follow that copy wherever the two differ. Likewise, if `book-framework/VERSION` is newer than 1.1.0, or any file in `book-framework/` disagrees with this skill, the file wins. Read the CHANGELOG entries after 1.1.0 before relying on anything below.

**Where files go.** Everything this skill makes is saved in `_writer/`, and in a book's folder only for that book's own files, from that book's session, as rule 20 of `book-framework/process/AI-COLLABORATION.md` requires. Never at the writer-space root, in another book, or in an app's default output folder.

## The test for "belongs to the writer"

Something moves into `_writer/` when it would hold for the writer's NEXT book too:

- a ruling made a second time, in a second book.
- a language or register rule (punctuation, tense, dialogue marks, words a standardizing editor always changes).
- a lesson from an editor or reviewer about the writer's habits.
- a standing order said in passing ("never run git", "talk to me in Spanish, whatever the book's language").
- which reviewers and tools proved reliable, across books.

Everything true of only one book stays in that book's files. When unsure, ask.

## Update the profile

1. Show the exact lines you propose to add or change in `_writer/author.md`, under which section, with the date and the book or event they came from.
2. Write only what the writer approves, in their words. Never delete a dated lesson. Superseded entries stay, with the new entry citing the old.
3. A new kind of thing with no home (their own rules, a reused glossary): propose a file name, create it only on a yes, and add its line to `_writer/CONTEXT.md`.

## Build or update a register

A register is a portable contract for one language or register (`_writer/registers/README.md` says what it holds). Build it from evidence, never from impressions.

1. **Name the register and its sources.** Which finished books, which editor's returned pages, which reference books (kept in a book's `library/`, never copied into `_writer/`).
2. **Measure.** Count with code, not by eye: per-thousand-word rates of the tenses, devices and punctuation that define the register, the words an editor changed and what into (`compare_returned.py` output is evidence), the protected terms that must survive. Every number says what was counted and how. Anything estimated says so. Where a pattern collides with other forms in the language (an ending shared by a tense and a noun), split the count and report the range.
3. **Write it in the README's order:** tests first, then measured evidence, then defaults, then provenance (which book, which edit, which date taught each rule).
4. **Present for correction,** section by section. The writer rules on every default.
5. **Updating:** when a book overturns a register rule with evidence, add the evidence as a dated entry. The rule changes only by the writer's decision.

When the register is measured, compare it with an earlier book in the same language when one exists: the distance between the two is the most useful evidence (sentence length, figure, punctuation). Measured figures go in a table with what was counted and how.

## Voice samples

Two or three passages per register, 200 to 800 words, from finished, author-approved text the AI never drafted. Propose candidates with one line each on why they are the writer at their most themselves. The writer picks. Save each as its own file in `_writer/voice-samples/` with a header line: book, language, register, why. Prefer passages a reader singled out (beta reads, an editor's praise): that is evidence, not taste. Ask the writer to confirm the passage was never AI-drafted. Do not pick samples from a register that an editor or lektor is actively challenging. Wait for the ruling.

## Build or update a world

A world (`_writer/worlds/README.md`) holds the facts several books share. Build it in three passes, each shown to the writer:

1. **Extract.** Every dated or historical claim in every book of the world (prose, footnotes, endnotes, continuity files, research notes, author's notes), with where each book says it. Compute weekdays and other-calendar dates with code. Mark computed ones.
2. **Conflicts.** Every disagreement, between books and inside one book (a continuity table against the text, an old flag against a later ruling), with a proposed ruling. The writer rules on each.
3. **Verify.** The anchors against sources, cited. Where sources disagree, record the ruling and the alternatives. Note calendar-style traps (Julian against Gregorian). The writer's own earlier research counts as a source. Say where it is.

Then: set `"world"` in each book's `book.config.json`, add the world line to each book's `AGENTS.md`, and put fixes to book text (a wrong footnote, an anachronism) as first items in that book's `06-REVIEWS.md`, to be done in the book's own session. Never edit a book's prose from the writer-space.

## End-of-book review (Phase 12)

1. Gather: the book's round logs, `04-STYLE.md` rulings, `06-REVIEWS.md` calibration table, open FLAGS and DEFERs resolved at Lock.
2. Propose, item by item, what moves: the book's row in `author.md` (status, length, one line about it), a dated lessons entry, standing orders that proved right, register rules with their evidence, reviewers who earned or lost trust, new voice samples if the voice moved, facts the book established for its world.
3. The writer approves each item. Write only those.
4. Say what the next book will start with.

## Tone

This is the writer's own record of themselves. Quote them, do not paraphrase them into a brochure. Short entries, dated, in their words.
