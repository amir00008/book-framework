# Manuscript tests: a battery of seven, run ONE at a time

*Craft-level tests for a finished draft, distilled from a professional literary editor's review practice. They complement the reviewer briefs: a brief asks an outside reader for reactions. A test sends a warm session hunting one specific defect with defined search patterns. The doctrine (verbatim quotes, mark-don't-fix, count before claiming, the author rules) is in `book-framework/process/AI-COLLABORATION.md` and is not repeated here.*

**Usage rule: one test per request.** An assistant given six tasks returns a list about nothing. Good form: "Run Test 3 on Part One. Only Test 3."

**Per-book gate:** before first use, the book's own `06-REVIEWS.md` records which tests apply and which do not, with reasons. That table is the book's, never this file's.

---

## Test 1: Mystification and monumentalizing the past

The defect: the writer claims significance the material has not earned. The past acquires an aura, people become better than people are, and the reader stops believing. Benchmark: people without auras, no better and no worse than us.

Three detectable forms:
- **(a) Knowledge nobody could have.** Search: "though he could not have known", "without being aware", "never suspecting that". (A retrospective narrator MAY know ahead, but must pay by saying they did not know it then.)
- **(b) Inheritance as substance.** Search: "in the blood", "in the bones", "the blood remembers", "carried in the genes", "inherited silence". Distinguish authorial claims (defect) from a character's perception marked as theirs (legitimate).
- **(c) The golden age.** Search: elevated tone over the past, "in those days people", "a time when", sacred hush.

Report: quote, form (a/b/c), one sentence on why the text has not earned it.

## Test 2: Suffering that costs nothing

The defect: hard experience told so that it is beautiful and nobody pays a price on the page. Two questions per passage: Does anyone pay (fatigue, pettiness, error, loss)? Would a skeptic believe it (not agree, believe)? Also hunt: trouble that resolves itself, people behaving flawlessly in catastrophe, conclusions that console instead of describe.

## Test 3: Tell after show

The defect: the scene proves the point, then a paragraph explains it. Find sentences that can be deleted with no loss. Quote the sentence and the passage before it. NOT the same as Test 1: this is surplus (reader thinks "you already showed me"). That is trust (reader does not believe). Never move a finding between the two.

## Test 4: Claims with numbers, claims without sources

*Nonfiction, and the author's note of any historical novel.* Every sentence claiming a **number or frequency**, a **cause**, or a **group's state of mind** is sorted into three bins: sourced, marked as testimony or tradition, or bare. Only the bare list is the report, each row with the verifier's own knowledge check. Check support and marking, not truth.

## Test 5: The pattern, not the person

*For books about a living community.* Find places where description narrows until a reader from that community could recognize a real individual: unique occupation plus place, an identifiable event, a family situation only one family has. Ethics and libel both. Quote and say what makes it recognizable. Never propose the replacement.

## Test 6: Does the prose explain itself

Audit every foreign or technical term. **The direction depends on audience distance:** for a home audience the term stays bare and a glossary or endnotes explain. For a distant audience the FIRST occurrence carries support inside the sentence, in the narrator's voice. In both directions the same bans hold: no parenthetical translations, no "that is, ..." appositions, no subtitles under the prose.

## Test 7: AI tells

The defect: prose that reads as machine-made. It matters in three places: prose the AI drafted as a proposal (checked BEFORE the author sees it), any passage that passed through an AI edit, and everything that goes to an agent or publisher (query, synopsis, bio), because those readers now read for it.

Run `compile.py` with `scans.ai_tells` on for the book's languages (patterns in `book-framework/tools/ai_tells.json`) for the countable candidates, then read for the shapes no pattern catches. Families, adapted from blader/humanizer (MIT) and Wikipedia's "Signs of AI writing":

- **Staging instead of stating** (strong on a single sighting): not X but Y, the one-line dramatic closer, sayings that sound deep, a staged run-up before the point, arguing with no one.
- **Rhythm by rule** (weak alone, count clusters): forced triads, repeated sentence openings, dashes as the universal connector, stacked qualifiers.
- **Inflation**: overused AI words, inflated significance ("a testament to", "a pivotal role"), vague association, shallow "-ing" riders, sales language, borrowed authority.
- **Leftovers**: chatbot residue, writing about the text instead of its subject, re-explaining what the reader already knows.

**The contract outranks the pattern.** A refrain on the allow-list, a deliberate triad, a period voice, a construction the writer's voice samples (`_writer/voice-samples/`) show they use on purpose: these are voice, not tells. Check every candidate against `04-STYLE.md` and the samples before reporting it. Never rewrite: report quote, family, and why it reads as machine-made here. Equivalent constructions exist in every language ("ne X, nego Y"). Judge them the same way.

---

## Report format (all tests)

One table, one row per finding, ordered by confidence: number, test, verbatim quote, chapter, why it is a defect, and an EMPTY ruling column the author fills with a date. Close with two lines: **what I could not verify** (and why), and **what I counted versus estimated** (if nothing was counted, say so). Expect roughly a third of findings to survive the author's ruling.
