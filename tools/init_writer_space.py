#!/usr/bin/env python3
"""
init_writer_space.py: set up the writer-space around this framework.

    python3 book-framework/tools/init_writer_space.py

Run once, from the folder that contains book-framework/. Copies
templates/writer-space/ into that folder: AGENTS.md, CLAUDE.md, GEMINI.md,
CONTEXT.md, README.md, .gitignore, .gitattributes, _writer/ and books/. Never overwrites a file that already exists;
reports what it created and what it left alone. The interview that fills
_writer/author.md is the writer-space-onboard skill's job, not this script's.
"""
import os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMEWORK = os.path.dirname(HERE)
SPACE = os.path.dirname(FRAMEWORK)
SRC = os.path.join(FRAMEWORK, "templates", "writer-space")

created, kept = [], []
for root, dirs, files in os.walk(SRC):
    rel = os.path.relpath(root, SRC)
    target_dir = os.path.join(SPACE, rel) if rel != "." else SPACE
    os.makedirs(target_dir, exist_ok=True)
    for f in files:
        if f == ".DS_Store":
            continue
        s, d = os.path.join(root, f), os.path.join(target_dir, f)
        r = os.path.relpath(d, SPACE)
        if os.path.exists(d):
            kept.append(r)
        else:
            shutil.copyfile(s, d)
            created.append(r)

print(f"writer-space: {SPACE}")
print("created:", *(created or ["(nothing)"]), sep="\n  ")
if kept:
    print("left as they were (already existed):", *kept, sep="\n  ")
if created:
    print("Next: open this folder with your AI assistant and say \"onboard my writer space\".")
    print("The writer-space-onboard interview fills _writer/author.md. No AI? Read AGENTS.md here.")
else:
    print("Nothing to add. Every file the framework provides is already here.")
    print("To redo or fill in the author profile, ask your AI assistant to \"interview me again\".")
