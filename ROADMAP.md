# Roadmap

What the framework is heading toward. Nothing here is promised by a date, and every item goes through the same rule as the rest: it ships when a real book has shown it is needed.

## AI involvement attestation

Readers increasingly want to know how a book was made, and organizations have begun certifying human-written text (the Authors Guild's "Human Authored" mark is one). A writer using this framework already leaves a trail, and 1.1.0 makes it deliberate.

- **Rule 21** of `process/AI-COLLABORATION.md`: every passage of AI-drafted prose that enters a chapter is recorded in the round log, with what the writer did with it.
- **Evidence mode** (`process/BOOK-WORKFLOW.md`, Phase 7): the writer edits in Word with Track Changes under their own name, an AI's line edits arrive as tracked changes under an AI author name, and every reviewed file is archived before anything is accepted.
- **Raw archives**: every AI review, test run and editor return is kept as received in `archive/`, and with git every round is a dated commit.

The next step turns that trail into an attestation the writer can publish or keep private.

1. **AI edits as tracked changes, built by a tool.** A script that writes an AI's proposed line edits into a copy of the manuscript as Word tracked changes under an AI author name, so evidence mode does not depend on what a given assistant can do.
2. **Check-ins.** At the end of each round, a short signed entry: what kinds of AI help the round used (brainstorming, research, editing, cold reads, drafting), which tools, and the files that show it, with their hashes.
3. **Who made the change.** A Word user name can be set to anything, so a name alone proves nothing. Each check-in would be signed with the writer's own key (the same SSH or GPG key GitHub uses to mark commits as verified), the archived files hashed and timestamped, and the tracked-change author names checked against the names the writer declared for themselves and for each AI tool. A change under an undeclared name is flagged, never counted.
4. **The attestation.** At Lock, built from the check-ins and verified against the archived files: which kinds of AI help the book received, where AI prose entered the text and what happened to it, and which tools were used. The writer signs it off and chooses whether to publish it.

A writer who chooses fully human text can show it. A writer who uses AI openly can say exactly how. The framework will not decide which is right, and an attestation is a record the writer makes, not a certification. Certifying bodies set their own rules.

## More language packs

German, French, Portuguese, Italian, and the other languages writers bring. A pack needs someone who writes in the language, above all for the AI-tell patterns (`CONTRIBUTING.md`).
