# skills/

AI skills that run the framework. They defer to the folder: `AGENTS.md`, `process/` and the book's own files are the authority. The skills say how to use them.

| Skill | Say | Job |
|---|---|---|
| `writer-space-onboard/` | "onboard my writer space" | Root files, `_writer/`, `books/`, interviews the writer for `_writer/author.md` |
| `book-onboard/` | "start a new book", "onboard this book", "bring in my manuscript", "empty the inbox" | Creates a book, imports a manuscript, interviews for the numbered files |
| `book-writing/` | "run a round", "compile", "triage this", "cold read" | Runs a book after onboarding: drafting, rounds, scans, reviews, Lock |
| `writer-profile/` | "update my profile", "build a register", "end of book" | Grows `_writer/`: author profile, registers, voice samples |

**Install.** Claude app: download the `.skill` files from the framework's latest GitHub release (or run `python3 book-framework/tools/package_skills.py` and take them from `skills/dist/`) and upload each under Customize, Skills. Claude Code: copy `skills/<name>/` into `~/.claude/skills/`. Re-upload after any change here. The version is in each `SKILL.md`, and each skill compares itself with the copy here and says when it is out of date. `tools/check_update.py` names stale Claude Code skills.

Without the skills installed, everything still works by hand: the skills only automate what `process/BOOK-WORKFLOW.md` describes.
