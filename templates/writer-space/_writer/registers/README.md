# registers/: portable language contracts

A **register** is the writer's contract with one language or one way of using it: their English literary voice, their 19th-century period narrative register, their nonfiction essay voice. It holds what stays true from book to book in that language, so the next book does not have to rediscover it.

One file per register, named for it: `english-literary.md`, `period-narrative.md`, `spanish-essay.md`. Write it in whichever language serves. A register for prose in another language may well be written in that language.

## What a register holds

1. **Tests first.** The checks that catch this register going wrong: a construction that creeps in, a word a standardizing editor always "corrects", a tense that drifts. Each test says what to search for and what counts as a hit. Tests survive changes of period and subject. Settings may not.
2. **Measured evidence.** Numbers, not impressions: how often a tense, a device or a punctuation mark appears per thousand words in the writer's own finished books, and in the reference books they measure themselves against. Say what was counted and how. Where something was estimated, say so.
3. **Defaults.** Dialogue formatting, punctuation policy, spelling and transliteration decisions, protected words an editor must not touch, words the register refuses. These seed a new book's `04-STYLE.md`.
4. **Provenance.** Which book, which edit, which reader taught each rule, with dates.

## How one gets built

- **From a finished book**: measure it, extract the rules it already follows, present them for correction. Writers know their rules better than they can state them.
- **From an editor's returned pages**: what they changed, counted against the source (`book-framework/tools/compare_returned.py`). The changes that were wrong become protected terms and tests. The changes that were right become defaults.
- **From reference books**: what the writer reads as the measure of this register, counted the same way. The books themselves stay outside the repository (a book's `library/` folder). Only the findings come here.
- **From rulings repeated across books**: the same decision made twice is a register rule.

The writer-profile skill builds and updates registers. It proposes. The writer rules.

## How it is used

When a new book is in this register, its `04-STYLE.md` is seeded from the register and then made the book's own. **The book's contract wins inside the book.** When a book overturns a register rule with evidence, the evidence comes back here as a dated entry, and the rule changes only by the writer's decision. A register grows. It does not set like concrete.

A warning worth keeping at the top of every register: a portable contract carries habits as easily as craft. Re-test the defaults against each new book rather than inheriting them unexamined.
