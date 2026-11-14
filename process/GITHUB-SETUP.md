# GITHUB-SETUP: version control and backup (optional, recommended)

Git gives a book two things nothing else does: a reversible history of every editing round, and an off-machine backup. You do not need to "know git": the whole workflow is four commands, and your AI assistant can run them for you. Nothing in the framework requires it. Without git, `MANUSCRIPT.prev.md` and the round logs carry the history.

## The shape

- **The framework** (`book-framework/`) is a clone of the public Book Framework repository. You never commit to it. `git pull` inside it brings a new version.
- **The writer-space** is one **private** repository: `_writer/` and the root files. Its `.gitignore` excludes `book-framework/` and `books/`. This is how your profile travels to a second computer.
- **Each book** is its own repository (or not, your choice per book), living inside `books/`. A book's history stays with the book.

Private matters: `_writer/` holds who you are and what you have learned, and a book's repository holds the unpublished book.

## 1. Initialize (once per repository)

```bash
cd path/to/writer-space            # or books/<slug> for a book (never book-framework/)
git init
git add -A
git commit -m "start: writer-space created"     # or "start: <title> onboarded from framework <version>"
```

The `.gitignore` files keep build noise (`node_modules/`, OS junk, `MANUSCRIPT.prev.md`, `library/`) out of history. The compiled `MANUSCRIPT.md` / `MANUSCRIPT.docx` ARE committed: diffing compiled output between rounds is part of the process.

## 2. Private GitHub remote (once per repository)

Create an empty **private** repository on github.com (New repository, name it, Private, do NOT add a README or .gitignore), then:

```bash
git remote add origin https://github.com/YOUR-USERNAME/your-repo.git
git branch -M main
git push -u origin main
```

Use HTTPS, not SSH: simpler on a writer's machine. If prompted to log in: username = your GitHub username, password = a **Personal Access Token**, not your account password (github.com, Settings, Developer settings, Personal access tokens, Fine-grained, repo scope). Your OS keychain remembers it after the first time.

With the `gh` CLI installed, one command replaces all of the above: `gh repo create your-repo --private --source . --push`

## 3. Daily work (after every round or writing session)

```bash
git add -A
git commit -m "round 4: chapter 12 tightened, two flags resolved"
git push
```

Round-numbered commit messages turn `git log` into the book's production diary.

## 4. A second computer

```bash
git clone https://github.com/YOUR-USERNAME/writer-space.git
cd writer-space
git clone https://github.com/amir00008/book-framework.git book-framework   # the framework
cd book-framework && npm install && cd ..                              # once, for the docx build
cd books
git clone https://github.com/YOUR-USERNAME/<book-repo>.git <slug>     # each book you want there
```

Afterwards, `git pull` in the writer-space brings your profile, `git pull` in `book-framework/` brings a framework update (the update check tells you when there is one), and `git pull` in a book brings that book. Commit and push before you switch machines, every time.

## Notes and pitfalls

- **Keep git repositories out of Dropbox, iCloud and OneDrive.** A sync client copying `.git/` while git writes to it corrupts repositories and leaves stale lock files. GitHub is the sync. The cloud folder is not needed.
- Branch named `master` instead of `main`? `git branch -M main`, then push again.
- Windows: run the tools with `python` instead of `python3` if that is how Python is installed. Paths inside the framework use forward slashes and work on both.
- **Stale `.git` lock files.** Symptom: every commit fails with `fatal: cannot lock ref 'HEAD': Unable to create '.../.git/HEAD.lock': File exists`. Cause: a git operation was interrupted, or an assistant working through a bridge that cannot delete files left the lock behind. Nothing commits until you clear it:

  ```bash
  find .git -name "*.lock" -print -delete    # check nothing else is running git first
  git status                                 # confirm the working tree is intact
  ```

  The locks are empty placeholder files: deleting them loses no work. If you find a `.git/_to_delete/` folder, that is an assistant that could not delete and moved the locks aside instead. Remove it.
- **Sharing the framework** (not your books, not `_writer/`): point the other writer at the public repository. To change the method for yourself or for a group, fork it and edit `upstream.json` in the fork so every writer-space using the fork checks the fork for updates.
