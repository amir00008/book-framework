# writer-space

The private writer-space of <writer's name>: the writer's profile, the root files that tell any AI assistant how to work here, and a home for the books. Built on the [Book Framework](https://github.com/amir00008/book-framework).

Keep this repository private. It holds who the writer is and what they have learned.

## What is in this repository

| Path | What it is |
|---|---|
| `AGENTS.md` | The entry point for every AI assistant. `CLAUDE.md` and `GEMINI.md` only point to it. |
| `CONTEXT.md` | What belongs at this root. |
| `_writer/` | The writer: `author.md`, language registers, voice samples, and anything else that travels from book to book. See `_writer/CONTEXT.md`. |
| `books/CONTEXT.md`, `books/LIBRARY.md` | How the books folder works, and the inventory of every book's library once there is one. |

## What is not in it

- `book-framework/`: the method, a clone of the public framework, ignored here. Update it with `git pull` inside it, never edit it in place.
- `books/<slug>/`: one folder per book, and its own private repository if the writer wants one. Ignored here.
- Each book's `library/`: in no repository. Back it up with `book-framework/tools/library_inventory.py --backup <folder>`, using the folder named under Defaults in `_writer/author.md`.

## A new computer

Clone this repository, put the framework inside it, then clone each book into `books/`. The commands are in `book-framework/process/GITHUB-SETUP.md`, "A second computer". Then restore the libraries with `library_inventory.py --restore <folder>`.

This repository: <repository URL>

## Working here

- Pull before a session and push after it, here and in each book.
- One AI project or session per scope: the writer-space itself, or one book. The instruction lines are in `AGENTS.md`, under "Projects in the Claude app".
- The writer decides. The AI proposes, records and checks (`book-framework/process/AI-COLLABORATION.md`).
