# 04 STYLE: the voice contract

*This is the book's constitution. Every edit, every scan, every reviewer suggestion is checked against THIS file. It changes only by author decision, and rulings are dated. If the writer has a register for this book's language in `_writer/registers/`, this file is seeded from it at onboarding and then becomes the book's own: inside this book, this file wins. Delete the guidance notes (in italics) as you fill it in.*

## Language and register

*Prose language. POV and tense. Narrator's position in time. Register: formal, spoken, lyrical? If other languages appear inside the prose (dialogue, terms), what is the policy: translated, italicized, left bare?*

## Vocabulary

*Words and terms this book KEEPS (e.g. period terms, dialect, technical vocabulary, listed so scans do not flag them). Words this book BANS (anachronisms, jargon that breaks the world, crutch words you overuse). Spelling and transliteration decisions.*

## Punctuation and formatting

*Dialogue formatting (quotes? em-dash lines? none?). Policies on em-dashes, semicolons, italics, numbers vs. words, scene separators. The compiled docx follows these: set the `docx` section of `book.config.json` to match.*

## The book's own rules

*The rules that make this book THIS book. Devices you commit to, constraints you accept, structures that repeat. Number them. These are the rules the AI defends even against reviewers.*

1.

## Protected terms

*Words an editor or proofreader must not change, standardize or "correct": period vocabulary, dialect, the book's coinages, deliberate spellings. A general plea to keep authentic terminology does not survive contact with a standardizing hand. A named list can be refused but not overlooked. List them here with the reason, mirror the list in `returned.protected_terms` in `book.config.json`, and send it WITH the manuscript to anyone who edits. `compare_returned.py` checks every returned file against it.*

| Term | Why it stays | Known substitute to watch for |
|---|---|---|
| | | |

## Device budgets

*Every book grows signature constructions: a syntactic move, a rhythm, a way of turning a sentence. Used with intent it is voice. Unrationed it is a tic, and a cold reader will name it before you notice it. When a device is identified, count it and set a budget here: the construction, the current count, the ceiling, and where it is allowed to appear.*

| Device | Count | Budget | Where it is allowed |
|---|---|---|---|
| | | | |

## Terminology rulings (author decisions, dated)

*One line per ruling as they accumulate: "X, not Y, everywhere (date)". This section is why mid-book decisions survive to the end of the book.*

## Sanity scan list

*Which automated checks apply to this book. Set the `scans` section of `book.config.json` to match. Standard set: leftover draft markers, banned-word scan, allowed-names scan, timeline arithmetic, n-gram repetition scan. Optional: AI-tell candidates (Test 7), off until the author turns it on.*

**Scans accumulate.** Every round that discovers a new failure mode adds a permanent scan for it: a word that drifted, a construction that multiplied, a rule that slipped in one chapter. Add the scan here with the round that produced it and the reason, and wire it into `book.config.json` (a pattern in `device_patterns`, a string in `banned_strings`), or into a script in `scripts/` when it needs more than a pattern. A scan is how a lesson survives the round that taught it, and how a reviewer's claim about frequency gets answered with a number instead of an argument.

| Scan | Added in round | Why | Where it runs |
|---|---|---|---|
| | | | |

## Allow-list of intentional repetition

*Refrains, recurring images, mirrored scenes, stepped repetitions, listed explicitly so the repetition scan and reviewers' "you already said this" notes can be triaged fast. Each entry: the phrase/motif, where its HOME is, where echoes are allowed. (The home/echo table itself lives in `05-CONTINUITY.md`.)*
