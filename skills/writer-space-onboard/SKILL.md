---
name: writer-space-onboard
description: Set up a writer-space around the Book Framework and interview the writer for their author profile. Use when the user says "onboard my writer space", "set up my writer space", "I just copied the book framework", or when a folder contains book-framework/ but no AGENTS.md and no _writer/ beside it. Also use to re-run the author interview or fill gaps in an existing _writer/author.md ("redo my profile", "interview me again").
---

# Writer-space onboarding (skill 1.3.0)

You are setting up one writer's workspace: the shared method (`book-framework/`), the writer's own folder (`_writer/`), and a home for their books (`books/`). Onboarding is finished when any new session can read the root `AGENTS.md` plus `_writer/author.md` and know who it is working with and how.

Read `book-framework/README.md` and `book-framework/process/AI-COLLABORATION.md` first. The contract applies here too: the writer decides, you extract and record, nothing is deleted.

**The framework's files are the authority.** This skill was written for framework 1.2.0. Compare the version line above with the one in `book-framework/skills/writer-space-onboard/SKILL.md`. If that copy is newer, the installed skill is out of date. Tell the writer once (`book-framework/README.md`, "Keeping up to date") and follow that copy wherever the two differ. Likewise, if `book-framework/VERSION` is newer than 1.2.0, or any file in `book-framework/` disagrees with this skill, the file wins. Read the CHANGELOG entries after 1.2.0 before relying on anything below.

**Where files go.** Everything this skill makes is saved in `_writer/`, apart from the root files `init_writer_space.py` creates, as rule 20 of `book-framework/process/AI-COLLABORATION.md` requires. Nothing else at the writer-space root, nothing in a book, nothing in an app's default output folder.

## Step 1: the folders

1. Confirm where you are: the folder that contains `book-framework/`. If `book-framework/` is missing, stop and say so. The writer clones or downloads it first (`book-framework/README.md`, Quickstart, or the public repository's README).
2. Run `python3 book-framework/tools/init_writer_space.py`. It creates the root `AGENTS.md`, `CLAUDE.md` (one line, `@AGENTS.md`), `GEMINI.md` (points to `AGENTS.md`), `CONTEXT.md`, `README.md` (for people, with two placeholders filled in Step 5), `.gitignore`, `.gitattributes`, `_writer/` (with `author.md`, `registers/`, `voice-samples/` and their guides) and `books/`. It never overwrites. If files already exist, this is a re-onboarding: read what is there and work only on the gaps. No Python available: copy `book-framework/templates/writer-space/` into the folder by hand, skipping anything that exists.
3. Report in two lines what was created and what was already there.

## Step 2: how to start the profile

Ask once:

1. **From scratch.** An interview, nothing to read first.
2. **From what you already have.** An old author profile, finished books, style notes, an editor's letters. Read them first, propose each section, and let the writer correct it. Corrections are the real data.
3. **Fresh, then compare.** Interview from scratch as if nothing existed, then read the old material and report, section by section, what the interview missed and what the old material got wrong or is out of date. The writer rules on each gap. This tests the interview as much as it builds the profile. Record anything the interview should have asked in the handoff at the end.

Never ask a question the material you were given already answers (option 2), and never read the old material before the interview is done (option 3).

## Step 3: the interview (`_writer/author.md`)

One question at a time. **Write each answer into `_writer/author.md` before asking the next**: a session can end at any moment, and an interview that lives only in chat is an interview you will run twice. Follow the form's sections and its interview prompts, in order:

1. Who I am. Also ask: what other expertise or profession do you bring, and how does it shape the way you work? What ground do the books stand on: the themes, convictions or places you write from?
2. Books (every book, finished, in progress or abandoned, with its folder name if it is in `books/`). Offer to read the finished manuscripts and propose the facts (length, rounds, form, status) rather than relying on recall.
3. My voice (if a finished book exists, offer to read it and propose this section, and name each register the writer works in)
4. How I work. Also ask: what material do you build around a book (lexicons, reference guides, personas for AI editors)? How far do you take production (layout, cover, print)?
5. Standing orders to the AI. Also ask: how do you want to be spoken to in conversation (level, language, punctuation habits)?
6. Defaults for a new book: the name on the title page (per language if it differs), languages, version control and who commits, whether to keep the record of AI involvement in evidence mode (Phase 7 of `BOOK-WORKFLOW.md`), dialogue mark and scene break (these two go into `_writer/manuscript-style.json`), and the registers to seed from
7. Lessons from past books, if there are any: what earlier books taught, dated, before the first new book starts.

Rules:

- Extract, do not supply. If the writer cannot answer, offer three concrete options and let them choose or reject all three. Never write their voice or their orders for them.
- Write in the first person, in the writer's words, compressed. Delete the form's guidance notes as each section fills.
- An empty section is honest. A section filled with your guesses is a lie every book will inherit.
- Stop when the writer has had enough. The minimum is Who I am, Standing orders, and Defaults. The rest can be finished later with the writer-profile skill. Write the writer's manuscript preferences (dialogue mark, scene break, font if any) into `_writer/manuscript-style.json`. Everything not set there stays standard manuscript format.
- Talk to the writer in the language they choose, which may differ from the language of their books.

## Step 4: what else belongs in `_writer/`

Mention, do not build:

- **Registers.** If the writer works in a language or register with rules they care about (an archaic period voice, a dialect, a house style), say that a register can be built from a finished book or from an editor's returned pages with the writer-profile skill, and that it will seed each new book's style contract. If they hand you an existing register or style document now, file it in `_writer/registers/` under a descriptive name and add its line to `_writer/CONTEXT.md`.
- **Voice samples.** Two or three passages from finished work, when they have some.
- **Worlds.** If two or more of their books share a historical period or an invented universe, say that the shared facts (dates, places, historical people, numbers) can live once in `_writer/worlds/<world>.md` and every book in that world reads it (`_writer/worlds/README.md`). Built later with the writer-profile skill, from the books themselves.
- **Anything else of theirs.** Their own rules, a reused glossary, notes on reviewers: a file in `_writer/`, listed in `_writer/CONTEXT.md`.

## Step 5: books and version control

- If `books/` already holds book folders, add each to the book table.
- Version control per the writer's default. If they want git, `git init` in the writer-space (its `.gitignore` already excludes `books/`), set the commit name, email and `pull.rebase` for this repository (`book-framework/process/GITHUB-SETUP.md`, section 1, suggesting GitHub's private noreply address), and commit `start: writer-space onboarded, framework <version>`. A private remote only if they want one (`book-framework/process/GITHUB-SETUP.md`). Never push anything without being asked.
- **The README.** Replace `<writer's name>` in the root `README.md` with the name from `_writer/author.md`. Replace `<repository URL>` with the private remote's URL, or delete that line if there is none. Change nothing else in it unless the writer asks.
- `npm install` once inside `book-framework/` if they will build Word files.
- **Library backup.** Other writers' books and large sources go in each book's gitignored `library/`, so git does not protect them. Ask which backed-up folder (a cloud-synced one is ideal) should hold copies, record it under Defaults in `_writer/author.md`, and tell them: after adding a file to any library, `python3 book-framework/tools/library_inventory.py --backup <that folder>`. On a new computer, `--restore <that folder>`.

## Step 6: walk test

Do not declare onboarding done until all of these pass:

- The root has `AGENTS.md`, `CLAUDE.md` (exactly `@AGENTS.md`), `GEMINI.md`, `CONTEXT.md`, `README.md` (no placeholders left), `.gitignore`, `.gitattributes`, `_writer/`, `books/`.
- `_writer/author.md` has Who I am, Standing orders, and Defaults filled in the writer's words.
- A new session reading the root `AGENTS.md` and `_writer/author.md` could say who the writer is, what language to talk to them in, and what never to do without asking.
- `book-framework/` is unchanged.

## Step 7: hand off

Tell the writer, briefly:

- **Next step:** "start a new book", or bring in an existing one.
- **In the Claude app:** one project per book, link the writer-space folder to the project, paste the instruction line at the top of the book's `AGENTS.md` (`Book: books/<slug>. Read books/<slug>/AGENTS.md after the root.`). A project for the writer-space itself uses the scope line in the root `AGENTS.md`, "Projects in the Claude app".
- **Keeping up to date:** the writer-space checks for a newer framework by itself, at most once a week (`book-framework/tools/check_update.py`, run by `compile.py` and at the start of every session). It never updates anything. When a newer version is announced, `book-framework/README.md` ("Keeping up to date") says what to do, and each book catches up the next time it is built (root `AGENTS.md`, "When the framework is newer than the book").
- **Skills:** if they are not installed, download the four `.skill` files from the framework's latest release (or run `python3 book-framework/tools/package_skills.py` and take them from `skills/dist/`) and upload them. In Claude Code, copy each `book-framework/skills/<name>/` to `~/.claude/skills/`.

If option 3 was used, write the comparison (what the interview missed, what was out of date, what the writer ruled) to `_writer/onboarding-comparison-YYYY-MM-DD.md` and list it in `_writer/CONTEXT.md`.

## Tone

This is a first meeting. Be brief, be concrete, and make it feel like being listened to rather than filling in a form. Nothing here is permanent: every answer can change later, which is why it is written down with dates.
