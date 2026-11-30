# BOOK-WORKFLOW: from first idea to a finished, reviewed, submittable book

This is the whole process. It was proven on real books. Follow it, but adapt it: the phases are a map, not a cage. The laws that govern every phase are in `AI-COLLABORATION.md` and are not repeated here.

**Read the table, then only your phase's section.** Paths are from the writer-space root. `<book>` is `books/<slug>`.

| Phase | What happens | Read first | Writes to | Human check |
|---|---|---|---|---|
| 0 | Who is writing | `_writer/author.md` | `_writer/author.md` | Writer corrects the profile the AI drafted |
| 1 | What the book is | `<book>/01-VISION.md` | `01-VISION.md` | A stranger could repeat the promise back |
| 2 | Ideas and open questions | `02-BRAINSTORM.md` | `02-BRAINSTORM.md` | Writer answers or defers each open question |
| 3 | What must be true | `research/`, `02-BRAINSTORM.md` | `research/` | Each spine fact has a source or a reason |
| 4 | Structure | `01-VISION.md`, `research/` | `03-OUTLINE.md`, `frameworks/`, `book.config.json` parts | Writer believes the chapter list |
| 5 | Voice contract | `_writer/registers/`, `04-STYLE.md` | `04-STYLE.md`, `book.config.json` scans | Register, POV, tense, dialogue ruled |
| 6 | Drafting | `04-STYLE.md`, `05-CONTINUITY.md`, the chapter | `chapters/`, `05-CONTINUITY.md`, `research/` | Writer forges or vetoes every AI proposal |
| 7 | Author rounds | the reviewed docx, `04-STYLE.md` | `chapters/`, `archive/round-logs/` | Diff shows only intended lines changed |
| 8 | Scans and continuity | compile output, `04-STYLE.md`, `05-CONTINUITY.md` | `05-CONTINUITY.md` FLAGS, `04-STYLE.md` scans | Writer rules every FLAG |
| 9 | Outside readers | `06-REVIEWS.md`, the review | `06-REVIEWS.md`, `archive/` | Writer rules APPLY / VETO / DEFER |
| 10 | Lock | the Lock checklist below | `book.config.json` (`frozen_at`), `tools/` | Every box ticked, dated |
| 11 | Publishing | `07-PUBLISHING.md`, `01-VISION.md` | `07-PUBLISHING.md`, `archive/publishing/` | Writer approves anything sent |
| 12 | Carry forward | the book's round logs and rulings | `_writer/` | Writer approves what moves into the profile |
| any | Paste-in prompt for tools that cannot see the folder | the numbered files | `<book>/PROJECT-PROMPT.md` (generated) | Rebuilt after any change to voice, ethics, structure or phase |

Phases 6 through 9 are a loop, not a line. You will draft, round, scan, review, and go back to drafting many times.

---

## Phase 0: The writer (`_writer/author.md`)

Before the book, the writer. The profile lives once, in `_writer/author.md`, and every book in the writer-space reads it: who you are, how you write, your standing orders to the AI, your defaults for a new book, and what your past books taught you. The writer-space-onboard skill interviews you for it the first time. Fifteen minutes is enough to start.

It grows from the first book on, not only at the end: a row in the book table when a book starts, standing orders and lessons as they come up (the AI offers, you decide), and a dated review at the end of every book (Phase 12). Language registers and voice samples live beside it in `_writer/registers/` and `_writer/voice-samples/`.

**Done when:** the AI can read `_writer/author.md` and know your voice, your languages, your working habits, and what to encourage or avoid.

## Phase 1: Vision (`01-VISION.md`)

One page. What the book is, who it is for, what you promise the reader, target length, language(s), and any ethical positions (real people? real events? what will you not do?). If you cannot write the promise to the reader in two sentences, the book is not ready to outline: go to Phase 2 first and come back.

If the book will exist in more than one language, decide the policy here, and know what you are choosing: a re-authoring is a different book with the same facts and gets its own folder. A translation is a derivative of this one and stays with it. Do not discover this mid-draft.

**AI's job:** ask the questions that expose fuzziness ("who exactly picks this up, and why do they finish it?"), then help compress the answers. Not to write the vision for you.

**Done when:** a stranger could read the page and describe your book back to you correctly.

## Phase 2: Brainstorm (`02-BRAINSTORM.md`)

The junk drawer with a system. Ideas, scenes, arguments, characters, titles, open questions. The one rule: **nothing is ever deleted.** Material cut from the manuscript or from the outline moves here, into a "Cut material" section. Half of it comes back later in better form.

This is also where a book that does not exist yet gets interrogated. Before an outline is worth writing, the AI should push on:

- What is the engine: what makes a reader turn from page 30 to page 31?
- Whose book is it, and what does it cost them? What is subtracted from them by the end?
- What is the one thing this book has that no comparable book has?
- What are the three structures this could take, and what does each one make impossible?
- What must be true for it to work, and which of those things do you not yet know? (Those become Phase 3.)
- What will you refuse to write?

Keep a running **"Open questions (for the author)"** list at the top: numbered decisions only you can make. The AI adds questions here instead of deciding for you. You strike them out with the decision and date when resolved.

**Done when:** never. This file stays open until the book ships.

## Phase 3: Research spine (`research/`)

For any book that rests on facts (history, a profession, a place, a faith, a technology) the research comes before the outline, not after the draft. You are not researching the whole world. You are establishing the **spine**: the ten to thirty things that must be true for the book to stand, and the sources that make them true.

- One note per topic in `research/`, named for the topic, with sources and dates. A note says what is established, what is contested, and what you could not confirm.
- List what you do NOT know and what the book will do about it. An honest gap is a plot constraint. An unnoticed gap is an error a reviewer will find at round nine.
- Anything unverified that enters the text is marked unverified in `02-BRAINSTORM.md` the same day.
- From Phase 6 on, the rule holds permanently: **every fact gets a research note the same day it enters the manuscript.**
- Other writers' books kept for measuring go in `library/` (gitignored). Only the findings, with counts and sources, go in `research/`.

**Done when:** you can name what must be true, and each of those has a note with a source or an explicit "invented, and here is why that is allowed".

## Phase 4: Outline (`03-OUTLINE.md`)

The chapter map: a table of chapter number, file name, title, part, timeframe/topic, and status (`Not started / First draft / Author reviewed / Reviewed outside / Done`). Word-count targets if you use them, and permission to ignore them ("some chapters are just perfect" short). Chapter order for the build is `parts` in `book.config.json`. Keep the two in sync.

For a complex part of the book (a climax, a birth, a battle, a technical section), write a **framework** first: a separate file in `frameworks/` that plans that part beat by beat before drafting. Cheaper to argue with a plan than with 6,000 words.

**Done when:** you have a chapter list you believe in for at least the next part. Outlines change. The status column is what keeps you honest.

## Phase 5: Style contract (`04-STYLE.md`)

The voice contract. Every editing decision in every later phase is checked against THIS file, so rules live here, not in chat memory. What goes in: register and tense, POV, punctuation rules, dialogue formatting, vocabulary (banned words, kept foreign terms), protected terms an editor must not touch, recurring devices, and the **scan list**: the automated checks this book runs, set in the `scans` section of `book.config.json`, with the **allow-list** of intentional repetitions and refrains so scans and reviewers do not flag them.

If the writer has a register for this language in `_writer/registers/`, the contract is seeded from it, then made the book's own. Inside the book, the book's contract wins.

Rulings accumulate. When you decide something mid-book ("this word, not that one, everywhere"), it gets one line here with the date. The contract only changes by author decision.

**If you also work in an AI workspace that cannot see this folder** (a chat on your phone, a tool without folder access) generate `PROJECT-PROMPT.md` at the book's root from `book-framework/templates/forms/project-prompt.md` and paste that. It is a build output: never edit it, rebuild it after any ruling that changes voice, ethics, structure, or phase, and remember that when it disagrees with the numbered files, they win.

**Done when:** it exists with at least register, POV, tense, and dialogue rules. It will keep growing all the way to the end.

## Phase 6: Drafting (`chapters/`)

Write. This is the phase where the AI's first job is **encouragement and momentum, not correction** (see `AI-COLLABORATION.md`). Draft chapters land in `chapters/` as `NN-slug.md`. Write wherever you like (Word, the chat, a phone note) but the chapter file is where the text lives.

Rules that save you later:

- **One file per chapter, edited in place** (law 1 and rule 2 of the contract). Git or `MANUSCRIPT.prev.md` is the history, never a second file.
- **Every fact gets a research note the same day** it enters the manuscript, or it goes into `02-BRAINSTORM.md` marked unverified.
- New characters, dates, and recurring objects go into `05-CONTINUITY.md` as they appear, not "later".
- Compile early, compile often. Seeing the growing manuscript is fuel.

**Done when:** a part (or the whole draft) exists and you are ready to edit it as a reader.

## Phase 7: Author rounds (editing)

The heart of the process. One "round" = one full pass of author review + applied edits. Repeat until done. Real books take many rounds (ten is normal, not a failure).

1. **Author reads** `MANUSCRIPT.docx` (in Word with Track Changes ON and their own name as the Word user name, or any reader with notes) and makes edits and comments.
2. **AI picks up the round:** copies the reviewed file to `archive/author-reviews/author-review-N.docx` with a NEW number every time, then runs `python3 book-framework/tools/extract_review.py <book>/archive/author-reviews/author-review-N.docx` to pull the insertions, deletions, and comments out, and filters anything already applied in previous rounds.
3. **AI applies each change to the chapter files** with exact-match replacement, asserting every target in the batch before writing any of them.
4. **After every deletion, read the neighborhood**: the paragraph before and after.
5. **Comments get answers.** Where a comment asks for a rewrite, the AI drafts it, checks it (Test 7, voice samples), flags it clearly as AI prose, and the author vetoes or forges it in their own words.
6. **Recompile.** `compile.py` keeps the previous build as `MANUSCRIPT.prev.md` and reports how many lines changed. With git, also diff against the last committed `MANUSCRIPT.md`. Confirm only intended lines changed.
7. **Run the sanity scans** (Phase 8), update `05-CONTINUITY.md`, write the round log to `archive/round-logs/round-N.md` from the form, and commit with a round-numbered message (`round 4: chapter 12 tightened, two flags resolved`) if the book uses git.

**Done when:** a round produces almost no changes and the ones it does produce are taste, not fixes. That is when the book is ready for outside readers, not before.

### Evidence mode (optional): a record of who changed what

For a writer who wants to show how the book was made, to a publisher, a certifying body or readers, the round loop can leave evidence of authorship and not only a history of changes.

- **The writer edits in Word with Track Changes on and their own name as the Word user name** (Word, Options or Preferences, General, User name). Every insertion, deletion and comment then carries the writer's name and a date, and `extract_review.py` reports both.
- **The reviewed file is archived before anything is accepted**, under a new number in `archive/author-reviews/`, as step 2 already requires. Accepting changes erases them from the working file. The archived copy keeps them.
- **AI line edits arrive as tracked changes too, under an author name that says AI** ("AI: Claude", "AI: Gemini"), in a copy of `MANUSCRIPT.docx` saved to `archive/ai-edits/`. The writer accepts or rejects each one in Word, and that file is then handled like any reviewed docx. An AI never edits under the writer's name, and never applies its own line edits straight to `chapters/` in this mode.
- **The round log says what entered the book** (rule 21 of the contract), and with git each round is a dated commit.

Together these say which changes came from the writer, which came from an AI and what the writer did with them. It is evidence of process, not proof: a Word user name can be set to anything, and drafting done outside Word is not captured. The attestation that will be built from this record is described in `ROADMAP.md`. A writer who does not need any of this skips it, and the round loop works the same.

## Phase 8: Sanity scans and continuity

Run after every compile. `compile.py` runs the automated ones from `book.config.json`. Book-specific checks live in `<book>/scripts/`.

- Leftover draft markers (`TODO`, `Draft:`, `[...]`).
- The book's own style rules (banned words, punctuation policy: whatever the contract says).
- **Name scan:** only allowed character names appear, printed line by line (one line can hide several hits).
- **Timeline arithmetic:** recompute every age, date, and interval mentioned, across chapters, against the canonical calendar in `05-CONTINUITY.md`, not against memory.
- **Repetition scan (n-gram shingles):** verbatim phrases appearing in more than one place. Judge every hit against the home/echo rule below. Intentional refrains go on the allow-list in `04-STYLE.md`.
- **Device rationing:** once you or a reviewer name a signature construction, count it and set a budget. A device used with intent is voice. The same device unrationed is a tic.
- **AI-tell candidates** (Test 7), when the author has turned them on for the book's languages.

**Scans accumulate.** Every round that discovers a new failure mode adds a permanent scan for it, listed in `04-STYLE.md` and wired into `book.config.json` or `scripts/`. A scan is how a lesson survives the round that taught it.

**The home/echo rule:** every story, anecdote, argument, or image has exactly ONE home where it is told in full. Every other occurrence is a short, marked echo ("as we saw…"). Keep the table of homes in `05-CONTINUITY.md`. This single rule kills the most common reader complaint ("you already told me this") and lets you triage reviewers' repetition notes in minutes.

**Truth discipline** (if the book touches real people or events): real names, dates, and quotes are verified against sources before they ship. Quotes are verbatim from a primary source or paraphrased without quotation marks. Where fiction touches real people, disclose the device honestly in the endnotes. Family or witness material gets checked with the family, and the research note records what was confirmed and when.

## Phase 9: Outside readers (`06-REVIEWS.md`)

When the author rounds stop producing fixes, the book has outrun your own eyes. Now, and not before, it goes to readers who were told nothing. The full protocol lives in the book's `06-REVIEWS.md`. The shape of it:

1. **Cold AI reads.** A fresh AI or a fresh session, handed the manuscript alone. The session that has been writing with you cannot review the book it helped make.
2. **Verbatim verification.** Every quote in a review is found in the text word for word, or the finding does not proceed.
3. **Map, then triage.** Group every verified finding by theme and show the whole map first. The writer rules theme by theme. Then, per finding: is it real, does it fight the style contract, does the text already do it, is it worth the surgery. Ruling recorded with a date: APPLY, VETO, DEFER.
4. **Apply through Phase 7.** Same round loop, same discipline.
5. **Regression read.** Send the revised draft back to the reviewer that produced the findings, item by item.
6. **Human beta readers**, three to five, with a deadline and a handful of experience questions. Then expert or sensitivity reads if the book depends on lived experience or a community you do not carry yourself.
7. **The editor** comes last, on a text that has stopped changing, with the protected-terms list. A clean returned file goes through `compare_returned.py` before anyone reads it as the new version.

**Done when:** findings contradict each other or are matters of taste, the regression pass is clean, and a closing read names at most one change worth making.

## Phase 10: Lock

The book stops changing. Work the checklist and record the answers. The point is that the next question about the book has an answer on disk rather than in your memory.

- [ ] Final full read of the compiled manuscript as a reader, not an editor.
- [ ] All scans clean, or every remaining hit explicitly allow-listed in `04-STYLE.md`.
- [ ] Every FLAG in `05-CONTINUITY.md` ruled and dated. No open contradictions.
- [ ] Every DEFER in `06-REVIEWS.md` ruled. Nothing "we will decide later".
- [ ] Front matter (dedication) in `front-matter/`, epigraph, author's note and acknowledgments in `back-matter/`. The compiler places them.
- [ ] Title, subtitle, and author name locked in `book.config.json` exactly as they will appear.
- [ ] Word count recorded. Language and any glossary or notes apparatus decided.
- [ ] Every load-bearing object, promise, and planted detail has a fate.
- [ ] Clean build with no manual steps: `compile.py` then `make_docx.js`.
- [ ] **Frozen:** `python3 book-framework/tools/freeze_book.py <book>` gives the book its own copy of the build tools, so later framework changes cannot alter it. Rebuild once with the frozen copies and confirm `MANUSCRIPT.md` is identical.
- [ ] Committed and pushed (if the book uses git), tagged as the locked draft.

## Phase 11: Publishing (`07-PUBLISHING.md`)

If the book is going out: positioning, comparable titles, query or proposal, synopsis, submission tracking, and the decision between routes. Same rules as everywhere else: the author decides, the AI drafts and verifies (including Test 7 on everything that goes to an agent or publisher), and rejections and responses are logged rather than remembered.

## Phase 12: Carry forward (`_writer/`)

**Not optional.** This is how the method compounds: book three starts smarter than book two.

Much of it will already be there, offered and accepted along the way. The end of a book is the review: go through the round logs and rulings with the writer and propose, item by item, what moves into `_writer/`:

- `author.md`: what this book taught about the process, standing orders that proved right, the book's row updated (status, length, one line about what it is), a dated lessons entry.
- `registers/`: style rulings that would hold for any book in this language, with their evidence.
- `author.md` reviewers table: which reviewers proved reliable across books, and which did not.
- `voice-samples/`: a passage or two from the finished book, if the voice has moved.

Nothing moves without the writer's yes. The next book starts by reading all of it.

---

## Builds

```bash
python3 book-framework/tools/compile.py <book>        # chapters/ -> MANUSCRIPT.md + scans
node book-framework/tools/make_docx.js <book>         # MANUSCRIPT.md -> MANUSCRIPT.docx
python3 book-framework/tools/extract_review.py <book>/archive/author-reviews/author-review-4.docx
python3 book-framework/tools/compare_returned.py <book> <returned file>
```

`npm install` once inside `book-framework/` before the first docx build. Every setting is in the book's `book.config.json`. The tools themselves are never edited for one book. Only overwrite the docx on disk when Word is closed and every tracked change has been picked up.

---

## Starting a new book

1. Say **"start a new book"**, or run `python3 book-framework/tools/new_book.py <slug> --title "Working Title"`. A temporary title is fine.
2. The book gets a row in `_writer/author.md`, and `book.config.json` is filled from the writer's defaults there.
3. Put everything you already have into the book's `_inbox/`: notes, a dictated brain dump, draft chapters, research, an old manuscript. Unsorted is the expected state.
4. Say **"onboard this book"** (the book-onboard skill), or work Phases 1 to 5 by hand. Onboarding empties `_inbox/`, interviews you, writes the numbered files as you answer, runs a first compile, and stops at a walk test.
5. If the book uses git: set its commit name, email and `pull.rebase` (`GITHUB-SETUP.md`, section 1), then first commit `start: <title> onboarded from framework <version>`. Private remote if you want one (`GITHUB-SETUP.md`).
6. In the Claude app: a project for the book, the writer-space folder linked, and one line of instructions: `Book: books/<slug>. Read books/<slug>/AGENTS.md after the root.`
7. Then Phase 6, and the loop.

## MIGRATION A: a book already in progress ("bring in my manuscript")

You do not need to start from zero.

1. Create the book (above) and drop the manuscript into its `_inbox/` as .docx or .md (convert a PDF first). If the .docx still has tracked changes, accept or reject them before importing: splitting a version nobody has read is how a book loses a round.
2. `python3 book-framework/tools/import_manuscript.py <book> <book>/_inbox/<file>` writes a preview: one file per chapter in `_inbox/import-preview/`, italics, bold and footnotes kept, plus a report of chapter, word and footnote counts against the original. Words within 1%, footnotes exact.
3. The author confirms the chapter breaks and titles. Then the files move to `chapters/`, the text before the first chapter is placed (dedication, epigraph, prologue, or nothing), and the original goes to `archive/` untouched.
4. Distill the rest into the numbered files: `01-VISION.md`, `03-OUTLINE.md` and `parts` in `book.config.json`, `04-STYLE.md` (mine the text for the rules you already follow. The AI is good at this, and you correct it). The AI asks only what the material leaves genuinely open.
5. Compile and build the docx. Confirm the round-trip word count is within 1% of the original.
6. Build the initial `05-CONTINUITY.md` (characters, ages, dates, places per chapter) and the home/echo table. Contradictions found during this pass are **flagged, not silently fixed**.
7. From then on: the normal round loop.

## MIGRATION B: a finished or published book you are revising

A second edition is not a fresh draft and it is not a light polish. The danger is opening the file and starting to "improve" sentences before you know what the book's real problem is.

1. Bring it in as in A. The published text goes into `chapters/` unchanged and is the baseline before a single edit. `archive/` keeps the published original untouched. If the new edition is a new book drawing on the old one, the old chapters go read-only into `sources/` instead, with a `CONTEXT.md` naming where they came from, and nothing is pasted from there without being rewritten under the new contract.
2. **Diagnose before you touch anything.** Run cold reads (Phase 9) on the published text: two or three, different tools, structural and reader-experience briefs. You wrote it. You cannot see it any more.
3. Do your own read as a reader, with distance, after the cold reads are in and before you have ruled on them.
4. Decide the edition's mandate in `01-VISION.md` and write it down: what stays untouchable, what is open, and what the second edition is FOR. Without a written mandate, a revision expands until it is a rewrite.
5. Then, and only then, rounds. Every change is measured against the mandate, and against what the first edition already got right.

## A book with more than one writer

Optional: a book with one writer needs none of this. Each writer keeps their own writer-space and their own `_writer/`. The book is one repository, cloned into `books/<slug>/` in every writer's writer-space, and it is the only thing they share.

- `book.config.json` names every writer on the title page (`"author": "First Writer and Second Writer"`).
- The book's `AGENTS.md` names every writer under "This book's standing orders", says how decisions are made between them (who rules on what, or all on everything), and that each session reads the `_writer/` of the writer who opened it.
- The book's `04-STYLE.md` is the shared voice contract and wins over every writer's register. A ruling is dated and initialed.
- Commit messages and round logs say which writer's round it was. Pull before every session, push after. Two writers on one chapter at once is a merge conflict waiting to happen, so the outline's status column says who holds which chapter.

## What NOT to do

Do not edit the compiled MANUSCRIPT files directly. Do not keep a second copy of a chapter. Do not let any tool "improve the flow" of deliberate style. Do not apply a reviewer's suggestion without checking whether the text already does what they ask (it often does). Do not act on a quote you have not found in the manuscript. Do not let the session that writes the book grade it. Do not let a fact into the text without a research note. Do not trust a stale copy of anything. When in doubt, re-open the source. Do not delete. Archive.
