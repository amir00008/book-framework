#!/usr/bin/env python3
"""
package_skills.py: build uploadable .skill files from skills/.

    python3 book-framework/tools/package_skills.py

Writes skills/dist/<name>.skill for every skills/<name>/SKILL.md. A .skill is
a zip whose root is the skill's own folder. The dist/ folder is a build
output (gitignored): rebuild after any skill change instead of editing it.
Upload in the Claude app under Customize > Skills, or copy skills/<name>/ to
~/.claude/skills/ for Claude Code.
"""
import os, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.join(os.path.dirname(HERE), "skills")
DIST = os.path.join(SKILLS, "dist")
os.makedirs(DIST, exist_ok=True)

for name in sorted(os.listdir(SKILLS)):
    folder = os.path.join(SKILLS, name)
    if name == "dist" or not os.path.isfile(os.path.join(folder, "SKILL.md")):
        continue
    head = open(os.path.join(folder, "SKILL.md"), encoding="utf-8").read().split("---")[1]
    desc = [l for l in head.splitlines() if l.startswith("description:")]
    if desc and ("<" in desc[0] or ">" in desc[0]):
        sys.exit(f"ERROR: {name}/SKILL.md description contains < or >; the skill uploader rejects it")
    out = os.path.join(DIST, f"{name}.skill")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(folder):
            for f in files:
                if f == ".DS_Store":
                    continue
                p = os.path.join(root, f)
                z.write(p, os.path.join(name, os.path.relpath(p, folder)))
    print("OK", os.path.relpath(out, os.path.dirname(SKILLS)))
