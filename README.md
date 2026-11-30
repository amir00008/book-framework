# Book Framework

English · [Bosanski](README.bs.md)

A method and a folder structure for writing a book with an AI partner, from first idea to a finished, reviewed, submittable manuscript.

It was distilled from real books written this way, in more than one language. A nonfiction book went through ten editing rounds. A literary novel went through twenty-one, with AI cold reads and regression passes. A historical novel in a reconstructed 19th-century register went through a professional language edit. Every rule in here exists because something went wrong without it.

The folder is the system. Plain Markdown files hold each book's state, small routing files tell any AI assistant where to look, and every folder carries a `CONTEXT.md` that says what belongs in it. There is no app and no database. A writer can open any file and see exactly where the book stands. The structure follows the Interpretable Context Methodology ([icm-architect](https://github.com/RinDig/icm-architect)). Numbered files carry order, folders scope what an assistant reads, and the method is kept apart from the work it produces.

**An assistant, not a ghostwriter.** The AI brainstorms, researches, edits, verifies, keeps continuity, triages outside feedback and runs the builds. It drafts prose only when you ask, flags it as its own, and never changes a sentence silently. How much it writes is your choice, and the framework does not forbid more. It keeps the choice on the record, so you can always say honestly how your book was made. It is not an app either. Everything is a file you can open.

Writers who want evidence of how a book was made can work in **evidence mode**: their own edits in Word with Track Changes under their name, an AI's edits as tracked changes under an AI name, every reviewed file archived before anything is accepted (`process/BOOK-WORKFLOW.md`, Phase 7).

## Quickstart

Want to see a book after one round first? Open [`examples/the-keepers-ledger/`](examples/).

You need an AI assistant that can read and write files in a folder (Claude with folder access, Claude Code, Codex, Cursor, Gemini CLI, or similar), Python 3.8 or newer, and Node.js 16 or newer for the Word export. Git is optional.

**On Windows,** start each command with `py` instead of `python3`. There, `python3` usually opens the Microsoft Store instead of running Python. If `py --version` prints no version, Python is not installed. Install it from python.org (tick "Add python.exe to PATH") or with `winget install Python.Python.3.12`, then open a new terminal.

**1. Make your writer-space and put the framework inside it.** Create an empty folder called `writer-space` anywhere you like (in Finder, File Explorer, or the terminal), then put the framework inside it as `book-framework`:

```bash
mkdir writer-space && cd writer-space
git clone https://github.com/amir00008/book-framework.git book-framework
cd book-framework && npm install && cd ..
```

No git? Download the latest release as a zip, unzip it, rename the folder to `book-framework`, and put it inside an empty `writer-space` folder.

**2. Onboard.** Open the `writer-space` folder with your AI assistant and say:

> Read book-framework/AGENTS.md and onboard my writer space.

It creates the root files, your own folder `_writer/` and `books/`, then interviews you for your author profile, one question at a time. Without an assistant, run `python3 book-framework/tools/init_writer_space.py` and fill in `_writer/author.md` yourself.

How to open the folder in a few assistants:

| Assistant | Open the writer-space | After onboarding |
|---|---|---|
| **Claude desktop app** | Start a project (or a chat), add the `writer-space` folder to it, and say the sentence above. Upload the skills for one-word commands. | One project per book, see below. |
| **Claude Code** | `cd writer-space && claude`, then the sentence above. | It reads `CLAUDE.md`, which points to `AGENTS.md`. |
| **Google Antigravity** | Open the `writer-space` folder as the workspace and give the agent the sentence above. | It reads `AGENTS.md` (and `GEMINI.md`, which points to it) by itself. |
| **Gemini CLI** | `cd writer-space && gemini`, then the sentence above. | It reads `GEMINI.md`, which points to `AGENTS.md`. |
| **Codex, Cursor, Copilot** | Open the folder, then the sentence above. | Each reads `AGENTS.md`. |

Any assistant that can read and write files in a folder works. If yours does not read `AGENTS.md` on its own, start each session with "Read AGENTS.md".

**3. Start a book.** Say **"start a new book"**. A working title is enough. Drop whatever you already have (notes, a voice-memo transcript, draft chapters, a whole manuscript) into the new book's `_inbox/` and say **"onboard this book"**.

**4. Work.** From then on: **"run a round"**, **"compile"**, **"triage this feedback"**, **"cold read"**, **"bring in my manuscript"**, **"end of book"**.

**Skills (Claude only, optional).** Download the four `.skill` files from the latest [release](https://github.com/amir00008/book-framework/releases) and add them in the Claude app under Customize, Skills. In Claude Code, copy each `book-framework/skills/<name>/` folder to `~/.claude/skills/`. Everything also works without them: the skills only automate what `process/BOOK-WORKFLOW.md` describes.

**One project per book (Claude app).** Link the writer-space folder to the project and give it one line of instructions, `Book: books/<slug>. Read books/<slug>/AGENTS.md after the root.` Every chat in that project then works on that book and only that book.

## How it is laid out

The framework lives inside a **writer-space**: one folder per writer, holding the shared method, the writer's own profile, and their books.

```
writer-space/
├── AGENTS.md            entry point for any AI assistant: session start, scope, read order, commands
├── CLAUDE.md, GEMINI.md   point to AGENTS.md (so every tool finds the same file)
├── CONTEXT.md           what this folder is
├── _writer/             THE WRITER, the only personal folder
│   ├── author.md        who you are, your books, your voice, standing orders, defaults, lessons
│   ├── manuscript-style.json   your manuscript look, over standard manuscript format
│   ├── registers/       portable language contracts, one per language or register
│   ├── voice-samples/   passages that sound like you
│   └── worlds/          facts several books share (a period, a place, an invented universe)
├── book-framework/      THE METHOD, this repository, identical for every writer
│   ├── process/         AI-COLLABORATION (the contract), BOOK-WORKFLOW (the phases), GITHUB-SETUP
│   ├── tools/           compile, docx build, review extraction, editor-return check, import, freeze, update check
│   ├── templates/       the writer-space and book skeletons, and the forms a book fills
│   ├── skills/          AI skills that automate the method
│   └── VERSION, CHANGELOG.md, upstream.json
└── books/
    └── <slug>/          ONE BOOK, only that book's content
        ├── AGENTS.md            this book: where it stands, its own standing orders
        ├── book.config.json     title, chapter order, scans, docx look, protected terms
        ├── 01-VISION.md         what the book is, who for, what it refuses to do
        ├── 02-BRAINSTORM.md     open questions, ideas, unverified facts, cut material
        ├── 03-OUTLINE.md        chapter map, status, promises and payoffs
        ├── 04-STYLE.md          the voice contract: scans, device budgets, protected terms
        ├── 05-CONTINUITY.md     characters, canonical calendar, motifs, canon, FLAGS
        ├── 06-REVIEWS.md        cold reads, triage, rulings, regression, editor returns
        ├── 07-PUBLISHING.md     positioning, submissions, production
        ├── chapters/            one file per chapter: THE SOURCE OF TRUTH
        ├── research/  frameworks/  front-matter/  back-matter/  scripts/  library/
        ├── archive/             never delete, archive
        └── _inbox/              drop anything here and it gets sorted
```

Nothing else lives at the root. Every file a session makes for a book stays inside that book's folder.

The manuscript look is layered the same way. Standard manuscript format is the default, the writer's `_writer/manuscript-style.json` goes on top, and a book's own settings on top of that. The Word file carries named paragraph styles, so a layout program such as InDesign can map them to its own styles when the book is packaged.

Three ideas hold it together.

1. **One method, many books.** Every book uses the same `book-framework/`. Nothing is copied into a book, so nothing drifts. A book holds only its own content and its own settings.
2. **The writer is separate from the book.** `_writer/` carries who you are and what you have learned from book to book, and grows as you work. A book's `04-STYLE.md` is that book's contract and wins inside it.
3. **A finished book stops moving.** At Lock, a book gets a frozen copy of the build tools, so later improvements to the framework can never change it.

## The three laws

The contract in `process/AI-COLLABORATION.md` is the one home of the rules. In short, chapter files are the source of truth, one per chapter, edited in place. Nothing changes silently. And no outside note reaches the manuscript until it has been verified against the text and ruled on by the writer. About a third of outside suggestions survive that. The book stays yours.

## Build a manuscript

```bash
python3 book-framework/tools/compile.py books/<slug>  # chapters/ -> MANUSCRIPT.md (+ sanity scans)
node book-framework/tools/make_docx.js books/<slug>   # MANUSCRIPT.md -> MANUSCRIPT.docx
```

Every setting is in the book's `book.config.json`. The full tool list is in `tools/CONTEXT.md`. On Windows, use `py` in place of `python3` (see Quickstart).

## Languages

Each language is a **language pack**: chapter headings in words ("Chapter Twenty-One", "Poglavlje dvadeset prvo", "Capítulo veintiuno"), the working-note prefixes the compiler strips, the defaults for a new book, and the AI-tell patterns for Test 7. Packs ship for **English**, **Bosnian** and **Spanish**. A pack is data, not code: it is a key in `tools/languages.json` and `tools/ai_tells.json`, and adding one changes no tool. A book in any other language works too, with English headings until its pack exists. See `CONTRIBUTING.md`.

## Keeping up to date

The framework changes, and `VERSION` and `CHANGELOG.md` say how. Each entry ends with **What a book must do** (usually nothing) and, where it applies, what an existing writer-space must do.

Your writer-space finds out by itself. At most once a week, `compile.py` and the start of every AI session check `upstream.json` for a newer version and tell you. The check is silent offline and never changes anything. Run it yourself with `python3 book-framework/tools/check_update.py`, or switch it off with `--off`.

1. **Get the new framework.** `git pull` inside `book-framework/`, or replace the folder with the new release. Never edit it for one book. Your own things live in `_writer/` and the books, which the new copy does not touch.
2. **Read the CHANGELOG** from your old version up. Do the writer-space steps it lists (a line in `.gitignore`, a section copied from `templates/writer-space/`), or ask your AI to "update my writer space to the new framework". `python3 book-framework/tools/init_writer_space.py` adds any new root file or folder and never overwrites.
3. **Books catch up one at a time.** Nothing changes in a book until it is built. Then `compile.py` notes that the framework is newer, and the AI follows the writer-space `AGENTS.md`. It reads the CHANGELOG entries in between, tells you what applies, does it on your yes, sets `framework_version`, rebuilds and commits. Or ask for all of them at once: "update framework on my books". A frozen (locked) book is never updated.
4. **Refresh the skills** when the CHANGELOG says they changed. Download them from the release, or run `python3 book-framework/tools/package_skills.py` and upload the files from `skills/dist/`. In Claude Code, copy `skills/<name>/` to `~/.claude/skills/` again (the update check names stale ones). A skill that is out of date still works. Every skill defers to the framework's own files and says when it should be refreshed.

## Your work is yours

The framework is MIT-licensed (`LICENSE`). The license covers the method, the tools and the templates. Books, profiles and everything else you write with it belong to you. Keep `_writer/` and `books/` in private repositories, or none.

**Privacy.** The framework itself sends nothing anywhere. The only network call is the weekly update check, which downloads one small file (`VERSION`) from this repository and sends no data about you or your books. Your AI assistant is another matter: whatever it reads, it sends to its provider. Check that provider's terms before you let it read an unpublished manuscript, and keep anything you would not share out of the folder you open.

## Where it is going

`ROADMAP.md` lists what comes next, among them an attestation of AI involvement that a writer can publish with a book.

## Contributing

Proposals are welcome, judged by the same rule as everything here: what went wrong without it. See `CONTRIBUTING.md`. Language packs are the easiest place to start.

## Credits

Structure after [icm-architect](https://github.com/RinDig/icm-architect). The AI-tell families in Test 7 are adapted from [blader/humanizer](https://github.com/blader/humanizer) (MIT) and Wikipedia's "Signs of AI writing". Notices are in `THIRD_PARTY_NOTICES.md`.
