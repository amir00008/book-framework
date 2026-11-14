# back-matter/

What the compiler places after the last chapter, in this order:

- `epigraph.md`: own page, no heading, placed first
- then whatever `back_matter` in `book.config.json` names, in that order

The default list is `authors-note.md` ("Author's Note") and `acknowledgments.md` ("Acknowledgments"). A glossary, a cultural-context section, endnotes: add the file here and its line to `back_matter`. A file listed but missing is skipped, so the list can run ahead of the writing. If the book touches real people or events, the author's note is where the devices are disclosed honestly.
