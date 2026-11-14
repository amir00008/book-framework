# 06 REVIEWS: cold reads, triage, and the regression pass

*This file is the discipline for every pair of eyes that is not yours: AI readers, beta readers, expert readers, editors, contest feedback. It exists because the most dangerous moment in a book's life is the moment good-sounding advice arrives and you are tired.*

**The standing law: no outside finding ever reaches the manuscript directly.** It is logged here, verified against the text, checked against `04-STYLE.md`, ruled on by you, and only then applied through the normal round loop. Roughly a third of outside findings survive that check. The other two thirds are either smoothing deliberate style or asking for something the text already does.

---

## Why a cold read

The AI that has been writing with you cannot review your book. It knows the vision file, the style contract, the reasons behind every choice. It reads the book you intended. A reader will not have any of that. They will have the words on the page and nothing else.

A **cold read** closes that gap: a fresh AI, or a fresh session with no project context, is handed the manuscript alone and asked to say what it actually is. No author name, no synopsis, no style contract, no "here is what I was going for". The findings are worth something precisely because the reader could not have been told the answer.

**Rule: the session that writes the book never runs its own cold read.** Open a new chat, a different tool, or hand the file to a different model. A warm session can *triage* cold-read findings (that is its job) but it cannot produce them.

---

## The five kinds of reader

| Kind | Given | Good for | Not good for |
|---|---|---|---|
| **Cold AI read** | The manuscript only | Structure, pacing, where attention drops, unintended impressions, plot holes, unearned turns, tics visible at volume | Taste, voice, whether a deliberate rule is "wrong" |
| **Warm AI read** | Manuscript + style contract + continuity | Rule compliance, continuity, timeline arithmetic, scan triage, regression checks | Reader experience (it knows too much) |
| **Human beta read** | The manuscript, a short set of questions | Boredom, confusion, emotional truth, whether they finished | Line edits, prescriptions, craft vocabulary |
| **Expert / sensitivity read** | The manuscript or the relevant chapters, plus an honest brief | Whether lived experience, a profession, a period, a faith, or a community is represented truthfully | Craft judgments (they are not your editor) |
| **Editor / lektor / proofreader** | The manuscript, the protected-terms list from `04-STYLE.md`, and the rules they must keep | Language, correctness, consistency, the errors you can no longer see | Voice: a standardizing hand "corrects" deliberate style, and returns clean files with no trace of it |

Run them in that order over a finished draft: cold reads first (cheap, fast, brutal), then your own read as a reader, then humans, then experts if the book needs them. The editor comes last, on a text that has stopped changing.

*A lektor is the language editor of Central and Eastern European publishing, who corrects grammar, spelling and usage to the standard language. Wherever this framework says "editor", a lektor is included, and a lektor is exactly the standardizing hand the protected-terms list exists for.*

---

## Cold read protocol

1. **Compile a clean copy.** `MANUSCRIPT.docx` or `.pdf` straight from the build. No comments, no tracked changes, no working notes, no chapter status table.
2. **Strip identity if you can.** Author name off the title page. If the book is a second edition or has a published history, do not say so. You want the reader's reaction, not their reaction to a reputation.
3. **Send it with one brief, and only one.** Pick a brief from the list below. Do not stack four briefs into one prompt. A reviewer asked for everything returns a checklist of nothing.
4. **Ask for diagnosis, not prose.** You want *where* and *why*, with the line quoted. You do not want rewritten paragraphs. Rewritten paragraphs are how another writer's voice gets into your book.
5. **Save the raw response verbatim** to `archive/ai-reviews/NN-tool-YYYY-MM-DD.md`, with the brief you used at the top of the file. Never save a summary of a review as if it were the review.
6. **Log it** in the Review log at the bottom of this file, then triage.

### Reviewer briefs

Paste-ready, in `book-framework/templates/forms/reviewer-briefs.md`. One brief per review:

| | Brief | Use it for |
|---|---|---|
| A | Structural cold read | attention, cuts, confusion, does the book answer its own question |
| B | Reader-experience cold read | where they would stop, what stayed, what they did not believe |
| C | Line and tic read | repeated constructions and images, counted |
| D | Authenticity / period read | the material world: objects, money, distance, law, custom, medicine |
| E | Regression read | after applying: is each finding resolved, and did the fix break anything |
| F | Closing read | the one change worth making before it goes out |
| G | Beta reader questions | humans: experience, not critique |
| H | Expert / sensitivity read | truth of representation inside their remit |

---

## The test battery

Beyond the reader briefs, `book-framework/templates/forms/manuscript-tests.md` holds seven named craft tests (mystification, unearned suffering, tell-after-show, unsourced claims, pattern-not-person, self-explaining prose, AI tells) with search patterns and a fixed report format. Each run is saved verbatim to `archive/ai-reviews/` as `TN-<scope>-YYYY-MM-DD.md`. They are run by a warm session, ONE per request, on a finished draft. Before first use, record in this file which tests apply to this book and which do not, with reasons. The applicability table is the book's, not the factory's.

## When an editor returns a file

An editor who edits is the one outside reader whose changes arrive already applied. With tracked changes on, the round loop handles it (`extract_review.py`). A clean returned file, with no tracked changes, is the dangerous case: it looks finished, and the quiet changes are invisible.

1. **Before sending:** give the editor the protected-terms list and the book's non-negotiable rules (dialogue formatting, numbers in words, punctuation policy) in writing, and ask for Track Changes. A brief is not protection, but it makes a later disagreement a matter of record.
2. **When it comes back:** save it verbatim to `archive/editor-returns/`, then run `python3 book-framework/tools/compare_returned.py books/<slug> <file>` and save its report beside it. The script works out which chapters a partial return covers, then reports: protected terms removed or thinned, dialogue marks swapped for quotes, digits and punctuation introduced, headings changed, and sentences with no counterpart in the manuscript (another writer's voice entering the book).
3. **Nothing is applied wholesale.** Corrections are triaged like any finding: verified, checked against `04-STYLE.md`, ruled on by the author, then applied to `chapters/` through the round loop. The returned file never replaces a chapter file.
4. **What the editor taught:** a change that was wrong becomes a protected term or a scan. A change that was right becomes a style ruling. If it would hold for any book in this language, offer it to the writer's register in `_writer/registers/`.

---

## Verbatim verification (the rule that stops the worst failure)

**Every quoted line in a review is checked against the manuscript before the finding is considered at all.** Search for the quote. If it is not in the text word for word:

- The finding is marked **UNVERIFIED** and does not proceed.
- If a reviewer produces more than one invented quote, the entire review drops to unverified and is triaged only for findings you can independently confirm yourself.

Reviewers, human and machine, describe books they have partly imagined. A tool that quotes accurately is worth ten that summarize plausibly. This single check is what separates a review you can act on from a review that will slowly rewrite your book into an average one.

**Also verify the finding, not just the quote:** "you use this construction constantly" is a claim with a number attached. Count it. If a scan can count it, add the scan to `04-STYLE.md` and let it run every round from then on.

---

## Reliability calibration

Reviewers earn trust by round. Keep the table below and consult it before you take a finding seriously. A tool that has been right three times gets a hearing. A tool that invents quotes gets ignored no matter how confident its prose is. Calibration is per tool *and* per kind of finding: a reviewer can be excellent on structure and useless on facts.

---

## Triage

**Start with the map, not the first finding.** When a review (or a batch of reviews on the same draft) comes in, verify the quotes, then group every finding by theme before ruling on any of them: structure, pacing, a character, a device, facts, language. Show the writer one table: theme, number of findings, seriousness, chapters touched, recommended order. The writer rules theme by theme. A fix to a theme often resolves several findings at once, and a finding that looked urgent alone may turn out to be a symptom.

Then every finding gets one row. Work the columns left to right and stop as soon as a column disqualifies it.

| # | Finding (one line) | Source + date | Quote verified? | Against `04-STYLE.md` | Text already does it? | Ruling + date |
|---|---|---|---|---|---|---|

The four questions, in order:

1. **Is it real?** Is the quote in the book, and is the claim true when counted?
2. **Is it the contract?** If the finding objects to something `04-STYLE.md` commits to on purpose, the default is veto. Deliberate style always looks like an error to a reader who was not told. Record the veto. Do not re-litigate it next round.
3. **Does the text already do this?** A reviewer asking for something the book already delivers is telling you it is not landing where they were looking, which is a placement problem, not a content gap. Note that distinction. The fix is different.
4. **What does it cost?** Some real findings are not worth the surgery. That is a legitimate ruling. Write it down with the reason so the next reviewer's identical finding takes thirty seconds instead of an afternoon.

Rulings are **APPLY / VETO / DEFER**. A DEFER goes into the Open findings table with the condition that would resolve it ("apply if a human reader feels the same"). Nothing sits unruled at the end of a triage session.

---

## Applying and the regression pass

Findings ruled APPLY go into the normal round loop in `book-framework/process/BOOK-WORKFLOW.md`: exact-match edits into the chapter files, recompile, diff, scans, commit.

Then, and this is the step most processes skip: **send the revised draft back to the reviewer that produced the findings, with brief E.** A fix has three ways to go wrong that no scan catches: it does not actually resolve the problem, it resolves it and breaks the seam around it, it resolves it and creates a duplicate two paragraphs away because the sentence you cut was carrying information.

Repeat until a regression pass returns nothing structural. Two clean regression passes on the same draft is a strong finish signal.

**After every cut, read the neighborhood.** The paragraph before and after a deleted sentence, every time. Deletions create duplicates and orphans more often than insertions do.

---

## Human beta readers

Cold AI reads find structure. Humans find whether the book is alive. Do not substitute one for the other.

- **Three to five readers**, chosen for the shelf the book sits on, not for kindness. At least one who does not know you well.
- **Give them a deadline** (three to four weeks) and the fewest questions that produce usable answers: where did you stop reading, what confused you, what stayed with you, did you believe the ending. Nothing about craft.
- **Do not defend the book.** The reader is never wrong about their own experience and is often wrong about the cause.
- Beta feedback lands in this file's triage table like everything else. Where several readers hit the same place with different explanations, the place is real and the explanations are noise.

---

## Expert and sensitivity reads

Required when the book depends on lived experience, a profession, a faith, a community, or living memory you do not carry yourself. Their remit is truth of representation, not craft.

- Approach honestly: what the book is, what you are asking, what you will do with the answer, and that you are not asking for free editing.
- Give them the chapters that concern them and the context they need to judge, including the parts that worry you.
- Their findings are verified like all others, but a **veto from an expert inside their remit is close to binding** and needs an explicit written reason to override.
- Record the read in the research note or endnote apparatus: who, when, what was confirmed, what was changed. If the book touches real people or events, this record is what proves the book kept its promises.

---

## Stopping rule

Reviews end. Stop when: findings contradict each other, findings are taste rather than defect, a regression pass returns nothing structural, and the closing read (brief F) names at most one change. A book can be reviewed to death. Every round after the last real finding trades voice for safety.

---

## Review log

*Every review received, in order. Raw text in `archive/ai-reviews/` (machine) or `archive/beta-reads/` (human).*

| # | Date | Reviewer / tool | Brief | Draft reviewed | Findings | Verified | Applied | File |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## Reliability calibration

| Reviewer / tool | Reviews | Quotes accurate? | Strong on | Useless on | Standing |
|---|---|---|---|---|---|
| | | | | | |

## Open findings (DEFER)

*Ruled but not applied. Each with the condition that would change the ruling.*

| # | Finding | Deferred because | Would resolve if | Date |
|---|---|---|---|---|
| | | | | |
