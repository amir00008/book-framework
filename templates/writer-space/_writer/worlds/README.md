# worlds/: shared canon across books

A **world** is the factual ground several books stand on: one historical period and place, or one invented universe. Its file holds what must be the same in every book set there, so that two books never disagree about a date, a route, a law or a name.

One file per world, named for it (`lisbon-1755.md`, `the-salt-coast.md`, `the-orrin-system.md`). A world that grows large becomes a folder with the same name and a `README.md`.

## What a world holds

- **Calendar:** dated events, with the calendar used (and the other calendar where the books need it).
- **Places and routes:** what existed then, under the names it had then.
- **People and institutions:** historical ones only (for an invented world: the powers, orders and offices).
- **Numbers:** populations, distances, money, measures.
- **Material world and spellings:** facts that look like style but are not.
- **Conflicts:** disagreements between books, or between a book and a source, until ruled.

Every fact says where the books state it, its source, and whether it has been verified. No prose and no fictional characters: those belong to a book.

## How books use it

- A book names its world in `book.config.json`: `"world": "lisbon-1755"`. `compile.py` notes when the named file is missing.
- Before checking a date or a fact, the AI reads the world file. The book's `05-CONTINUITY.md` holds only its own characters and its deliberate departures from the world, each with a reason.
- A book that contradicts the world raises a FLAG. It is never fixed quietly. When the world file changes (on the writer's yes), every other book in the world gets a check item.

## How one gets built

From the books already written in it: extract every dated or factual claim, list where the books disagree, let the writer rule, then verify the anchors against sources and cite them. For an invented world, the first book's research and brainstorm are the sources, and later books may not contradict them without a ruling.
