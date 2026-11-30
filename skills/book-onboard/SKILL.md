---
name: book-onboard
description: Start a book in a Book Framework writer-space: create its folder, bring in existing material or a whole manuscript, interview the writer, and write the numbered files so drafting can begin. Use when the user says "start a new book", "new book", "onboard this book", "set up this book", "bring in my manuscript", "split my manuscript into chapters", "migrate my book into the framework", "empty the inbox", or when a book folder's numbered files (01-VISION.md, 03-OUTLINE.md, 04-STYLE.md) are still unfilled templates.
---

# Book onboarding (skill 1.3.0)

You are setting up one book so the book-writing skill can run it. Onboarding is finished when the writer can draft (or keep drafting) and any new session can tell where the book stands from the writer-space `AGENTS.md`, the book's `AGENTS.md`, and two more reads.

Read first: the writer-space `AGENTS.md`, `_writer/author.md`, `book-framework/process/AI-COLLABORATION.md`, and the phase table of `book-framework/process/BOOK-WORKFLOW.md`. The contract applies here too: the author decides, you extract and record, nothing is deleted. No writer-space yet (no `_writer/` beside `book-framework/`)? Run the writer-space-onboard skill first.

**The framework's files are the authority.** This skill was written for framework 1.2.0. Compare the version line above with the one in `book-framework/skills/book-onboard/SKILL.md`. If that copy is newer, the installed skill is out of date. Tell the writer once (`book-framework/README.md`, "Keeping up to date") and follow that copy wherever the two differ. Likewise, if `book-framework/VERSION` is newer than 1.2.0, or any file in `book-framework/` disagrees with this skill, the file wins. Read the CHANGELOG entries after 1.2.0 before relying on anything below.

**Where files go.** Everything this skill makes is saved inside the book's own folder, in the place its `CONTEXT.md` names, as rule 20 of `book-framework/process/AI-COLLABORATION.md` requires. Never at the writer-space root, in another book, or in an app's default output folder.

## Step 0: which door

Ask once, then proceed:

1. **A new idea.** Nothing written yet, or notes only.
2. **A book in progress.** Draft chapters, an outline, a whole manuscript: MIGRATION A ("bring in my manuscript").
3. **A finished or published book being revised.** MIGRATION B: the published text is the baseline and is diagnosed with cold reads BEFORE a sentence is edited. Do not let a revision start as line edits.
4. **"Empty the inbox"** in a book that is already onboarded: only Step 2, then stop.

## Step 1: create the book

1. Ask for a working title (temporary is fine) and the prose language. Propose a slug (lowercase-with-dashes).
2. Run `python3 book-framework/tools/new_book.py <slug> --title "<title>" --author "<name on title page from _writer/author.md Defaults>" --language <code>`. It refuses an existing folder.
3. Fill the rest of `book.config.json` from the Defaults in `_writer/author.md`. The manuscript look comes from `_writer/manuscript-style.json` automatically. Put a `docx` setting in the book only where this book differs. Ask whether the book uses git (the writer's default says what to propose).
4. Add the book's row to the Books table in `_writer/author.md` (this is part of starting a book, so tell the writer you did it).
5. If `_writer/registers/` has a register for this language, seed `04-STYLE.md` from it: copy the defaults and tests that apply, mark the section "seeded from `<register>` on <date>", and tell the writer it is now this book's contract to change. A register can be adopted on trial ("this book tests the register"): say so in `04-STYLE.md`, and what the book teaches goes back to the register as dated evidence.
6. Ask whether the book shares its factual ground with other books (`_writer/worlds/`). If it does, set `"world"` in `book.config.json`. Dates and facts then come from the world file, and `05-CONTINUITY.md` holds only this book's characters and departures. A first book in a new shared universe can start the world file.
7. The instruction line for the book's Claude project is at the top of its `AGENTS.md`. Tell the writer to paste it.

## Step 2: empty the inbox (always before the interview)

Never ask a question you could have answered by reading what the writer already gave you.

1. Inventory `_inbox/` recursively: every file, a one-line guess at what it is, and its size.
2. **Read the prose and notes before proposing anything.** A brain dump, a voice-memo transcript, an old chat export or a page of scattered ideas is the best possible starting input: mine it for vision, promise, characters, structure, style instincts, and open questions. What you extract becomes the draft of `01-VISION.md` and `02-BRAINSTORM.md`, which the writer corrects.
3. Propose a destination for every file, in a table, and get approval before moving anything:

| What it is | Goes to |
|---|---|
| Brain dump, voice transcript, idea notes | mined into `01-VISION.md` / `02-BRAINSTORM.md`, the file itself to `archive/` |
| A whole manuscript (.docx or .md) | Step 2a below, original to `archive/` |
| A PDF manuscript | ask the writer for the .docx, or convert to .docx/.md first, never split a PDF's text directly |
| Individual draft chapters | `chapters/NN-slug.md` (confirm order with the writer) |
| Outline, chapter list | `03-OUTLINE.md` and `parts` in `book.config.json` |
| Style notes, lexicon, glossary, banned words | `04-STYLE.md`, long word lists as their own file referenced from it |
| A list of words an editor must not change | Protected terms in `04-STYLE.md` and `returned.protected_terms` |
| Character notes, timeline, family tree | `05-CONTINUITY.md` |
| Research, sources, scans you may keep | a note per topic in `research/`, source files in `research/sources/` |
| Other writers' books | `library/` (gitignored), with a line in its `CONTEXT.md`, then `python3 book-framework/tools/library_inventory.py --backup <folder>` (the folder is in `_writer/author.md` Defaults) |
| Feedback from readers, editors, other AI | raw copy to `archive/ai-reviews/`, `archive/beta-reads/` or `archive/editor-returns/`, logged in `06-REVIEWS.md`, unapplied |
| Query letters, submission notes | `07-PUBLISHING.md` and `archive/publishing/` |
| Plans for a complex part | `frameworks/` |
| Something about the writer, not this book | offer it for `_writer/` (rule 18 of the contract) |
| Old versions of anything | `archive/` |
| You cannot tell | leave in `_inbox/`, say so, ask |

4. Copy originals to `archive/` before moving or splitting anything. Once a file's original is archived and its content is placed, remove it from `_inbox/`: a processed inbox is an empty inbox.
5. Report what is left in `_inbox/` and why.

### Step 2a: bring in a manuscript

1. A .docx with tracked changes: stop and ask whether to accept them first.
2. `python3 book-framework/tools/import_manuscript.py books/<slug> books/<slug>/_inbox/<file>`. If chapter headings are not Word heading styles or `#` lines, pass `--split-on` with a pattern for the heading lines (look at the text first).
3. Show the writer the preview report: the chapter list with titles and word counts, the word drift (under 1%) and the footnote count (exact). The writer confirms or corrects every break and title. Never move the files on your own judgment.
4. Move the approved files into `chapters/`, renumbered if the writer asked, place the front-matter preview (dedication, epigraph, prologue, or nothing) where the writer says, set `parts` in `book.config.json`, archive the original untouched.
5. Compile and build the docx. Compare the compiled word count with the original's: within 1%, or explain.
6. Mine the text for `04-STYLE.md` (POV, tense, register, dialogue formatting, the rules the writer already follows) and for `05-CONTINUITY.md` (characters, dates, places per chapter). Present both for correction. Contradictions become FLAGS, never quiet fixes.

## Step 3: the interview

One question at a time. **Write the answer into its file before asking the next question.**

Order, and stop early if the writer is ready to draft:

1. **Vision** (`01-VISION.md`): what it is, in a paragraph. The promise to the reader in two sentences. Language, and the policy for other languages inside the prose. Who picks it up, and one or two comparable books. Target length. What it will refuse to do: the ethical position, especially if it touches real people, real events, or living memory.
2. **Interrogation** (`02-BRAINSTORM.md`): the engine, what it costs the protagonist, the unrepeatable thing, three possible structures and what each makes impossible, what must be true, what they refuse to write. Bad first answers are expected. Keep them.
3. **Research spine** (`research/`): from "what must be true", the ten to thirty facts the book stands on. One note per topic, gaps named honestly. For a historical or technical book, do this before the outline.
4. **Outline** (`03-OUTLINE.md`): the chapter map, at least for the first part, with a status on every row. `parts` in `book.config.json` to match.
5. **Style** (`04-STYLE.md`): POV, tense, register, dialogue formatting, the terms the book keeps, the words it bans, protected terms, and the two or three rules that make this book itself. Then the `scans` section of `book.config.json` to match.
6. **Continuity seeds** (`05-CONTINUITY.md`): the canonical calendar anchors, the named characters, the objects that will have to travel.

Rules for the interview:

- Extract, do not supply. If the writer cannot answer, offer three concrete options and let them choose or reject all three. Never write the vision or the style contract for them.
- If the writer has finished books, mine them (or their register) for the style contract and present it for correction.
- Questions only the author can answer, that they defer, go into the numbered open-questions list in `02-BRAINSTORM.md`.
- Do not fill every field in every template. An empty section is honest. A section filled with your guesses is a lie the book will inherit.
- Do not write prose during onboarding, unless asked.

## Step 4: wire it up

- `book.config.json`: title, subtitle, author, world, parts, chapter heading, front matter (headed sections before part one), back matter, extra working-note prefixes (`meta_prefixes`), scans, docx look (a `running_header` for submission copies), protected terms. The template's `_` notes explain each key.
- The book's `AGENTS.md`: anything the writer says applies to this book only goes under "This book's standing orders", dated.
- Version control per `_writer/author.md` Defaults. If git: `git init` in the book folder, set its commit name, email and `pull.rebase` (`book-framework/process/GITHUB-SETUP.md`, section 1, the same as the writer-space), first commit `start: <title> onboarded from framework <version>`. Ask before running git if the writer commits themselves.
- Run `python3 book-framework/tools/compile.py books/<slug>` even with one chapter, so the writer sees the machine work.

## Step 5: walk test

Do not declare onboarding done until all of these pass:

- From the writer-space `AGENTS.md`, the book's `AGENTS.md` and two reads, you can say where the book is and what the next concrete action is.
- `01-VISION.md` has a promise a stranger could repeat back correctly.
- `04-STYLE.md` has at least POV, tense, register, and dialogue formatting.
- `03-OUTLINE.md` has a chapter list for at least the next part, with statuses, matching `parts`.
- Every fact already in a draft chapter has a research note or is listed as unverified.
- `_inbox/` is empty, or what remains is listed with a reason.
- A compile runs clean.

## Step 6: hand off

Write `archive/round-logs/round-00-onboarding.md` from `book-framework/templates/forms/round-log.md`: what came in, where it went, what was decided, what is still open. Give the writer the three next concrete actions, in order, and the line for the book's Claude project: `Book: books/<slug>. Read books/<slug>/AGENTS.md after the root.` Then hand over to the book-writing skill.

## Tone

This is the writer's most fragile hour: the book is not real yet and every question can feel like a test. Be brief, be concrete, and take the pressure off: the answers can all change later, which is why they get written down with dates. Celebrate the moment the outline first exists. Never open with what is missing.
