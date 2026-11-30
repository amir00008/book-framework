#!/usr/bin/env python3
"""
smoke_test.py: prove the framework works end to end, in a throwaway writer-space.

    python3 tools/smoke_test.py                 # from the framework folder (or book-framework/ in a writer-space)
    python3 tools/smoke_test.py --keep          # keep the scratch folder and print where it is
    python3 tools/smoke_test.py --require-docx  # fail, rather than skip, when Node or the docx package is missing

This is rule 6 of book-framework/AGENTS.md as a command, and what CI runs on
every push. It copies the framework into a temporary folder, onboards a
writer-space there, and checks:

  writer-space    init_writer_space.py creates the root files, _writer/ and books/
  new books       new_book.py in English, Bosnian and Spanish, defaults from languages.json
  compile         chapters to MANUSCRIPT.md, headings, front matter, working notes stripped
  rebuild         a second compile reports "identical"
  one file        a versioned chapter copy stops the build
  root hygiene    a stray folder at the root is reported
  update check    unreachable upstream is silent and records the attempt, never fails a build
  docx            make_docx.js writes MANUSCRIPT.docx (needs Node and npm install)
  freeze          the shared compile refuses a frozen book, the frozen copy builds it identically
  example         examples/the-keepers-ledger builds and its MANUSCRIPT.md is current
  skills          package_skills.py builds one .skill per skill

It never touches a real book. A real book is checked by hand, in a scratch
copy, before a framework change is called done (book-framework/AGENTS.md).
Standard library only.
"""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMEWORK = os.path.dirname(HERE)
KEEP = "--keep" in sys.argv
REQUIRE_DOCX = "--require-docx" in sys.argv

results = []


def check(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  ({detail})" if detail and not ok else ""))


def run(args, cwd, env=None):
    e = dict(os.environ, BOOK_FRAMEWORK_NO_UPDATE_CHECK="1", PYTHONIOENCODING="utf-8")
    if env:
        e.update(env)
    p = subprocess.run(args, cwd=cwd, env=e, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return p.returncode, p.stdout + p.stderr


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


tmp = tempfile.mkdtemp(prefix="bf-smoke-")
ws = os.path.join(tmp, "writer-space")
fw = os.path.join(ws, "book-framework")
shutil.copytree(FRAMEWORK, fw, ignore=shutil.ignore_patterns(".git", "node_modules", "dist", "__pycache__", ".DS_Store"))
if os.path.isdir(os.path.join(FRAMEWORK, "node_modules")):
    try:
        os.symlink(os.path.join(FRAMEWORK, "node_modules"), os.path.join(fw, "node_modules"),
                   target_is_directory=True)
    except OSError:                    # Windows without symlink rights
        shutil.copytree(os.path.join(FRAMEWORK, "node_modules"), os.path.join(fw, "node_modules"))
py = sys.executable

try:
    # writer-space
    code, out = run([py, "book-framework/tools/init_writer_space.py"], ws)
    expected = ["AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONTEXT.md", "README.md", ".gitignore", ".gitattributes", "_writer/author.md",
                "_writer/manuscript-style.json", "books/CONTEXT.md"]
    missing = [p for p in expected if not os.path.exists(os.path.join(ws, p))]
    check("writer-space: init creates root, _writer/, books/", code == 0 and not missing, ", ".join(missing) or out)
    code, out = run([py, "book-framework/tools/init_writer_space.py"], ws)
    check("writer-space: a second init overwrites nothing", code == 0 and "left as they were" in out and "Nothing to add" in out, out)

    # new books
    code, out = run([py, "book-framework/tools/new_book.py", "demo", "--title", "Demo Book", "--author", "A. Writer"], ws)
    book = os.path.join(ws, "books", "demo")
    check("new book (en)", code == 0 and os.path.isfile(os.path.join(book, "book.config.json"))
          and os.path.isfile(os.path.join(book, ".gitattributes")), out)
    code, out = run([py, "book-framework/tools/new_book.py", "demo-bs", "--title", "Knjiga", "--language", "bs"], ws)
    cfg = json.load(open(os.path.join(ws, "books", "demo-bs", "book.config.json"), encoding="utf-8"))
    check("new book (bs): defaults from languages.json",
          code == 0 and cfg.get("number_words") == "bs" and cfg["chapter_heading"].startswith("Poglavlje"), out)
    code, out = run([py, "book-framework/tools/new_book.py", "demo-es", "--title", "Libro", "--language", "es"], ws)
    es = os.path.join(ws, "books", "demo-es")
    for n, t in ((1, "La casa"), (21, "El río"), (31, "El puente")):
        write(os.path.join(es, "chapters", f"{n:02d}-c.md"), f"# {t}\n\nBorrador: nota de trabajo.\n\nEl agua subió.\n")
    code2, out2 = run([py, "book-framework/tools/compile.py", "books/demo-es"], ws)
    mes = open(os.path.join(es, "MANUSCRIPT.md"), encoding="utf-8").read() if code2 == 0 else ""
    check("new book (es): Spanish headings and working notes",
          code == 0 and "## Capítulo uno: La casa" in mes and "## Capítulo veintiuno: El río" in mes
          and "## Capítulo treinta y uno: El puente" in mes and "Borrador" not in mes, out + out2)
    code, out = run([py, "book-framework/tools/new_book.py", "demo", "--title", "Again"], ws)
    check("new book refuses an existing folder", code != 0, out)

    # compile
    write(os.path.join(book, "chapters", "01-the-river.md"),
          "---\nstatus: first-draft\n---\n# The River\n\nNote: a working note, never printed.\n\n---\n\n"
          "The water was high that year.\n\nNobody crossed it twice.\n")
    write(os.path.join(book, "chapters", "02-the-bridge.md"), "# The Bridge\n\nThey built it in spring.\n")
    write(os.path.join(book, "front-matter", "dedication.md"), "# Dedication\n\nFor the ones who stayed.\n")
    code, out = run([py, "book-framework/tools/compile.py", "books/demo"], ws)
    ms = open(os.path.join(book, "MANUSCRIPT.md"), encoding="utf-8").read() if code == 0 else ""
    check("compile: builds MANUSCRIPT.md", code == 0 and "## Chapter One: The River" in ms and "## Chapter Two: The Bridge" in ms, out)
    check("compile: working notes and labels stripped", "working note" not in ms and "# Dedication" not in ms and "For the ones who stayed." in ms)
    check("compile: chapter status reported", "[first-draft]" in out, out)
    code, out = run([py, "book-framework/tools/compile.py", "books/demo"], ws)
    check("rebuild: identical", code == 0 and "identical, nothing changed" in out, out)
    code, out = run([py, "../../book-framework/tools/compile.py"], book)
    check("compile from inside the book", code == 0, out)

    write(os.path.join(book, "chapters", "02-the-bridge-v2.md"), "# The Bridge\n\nCopy.\n")
    code, out = run([py, "book-framework/tools/compile.py", "books/demo"], ws)
    check("one file per chapter: a versioned copy stops the build", code == 2 and "versioned copy" in out, out)
    os.remove(os.path.join(book, "chapters", "02-the-bridge-v2.md"))

    os.makedirs(os.path.join(ws, "Claude outputs"))
    code, out = run([py, "book-framework/tools/compile.py", "books/demo"], ws)
    check("root hygiene: a stray root folder is reported", code == 0 and "Claude outputs" in out, out)
    os.rmdir(os.path.join(ws, "Claude outputs"))

    # update check: unreachable upstream, silent, attempt recorded
    up = os.path.join(fw, "upstream.json")
    u = json.load(open(up, encoding="utf-8"))
    u["version_url"] = "http://127.0.0.1:9/VERSION"
    json.dump(u, open(up, "w", encoding="utf-8"))
    code, out = run([py, "book-framework/tools/check_update.py", "--quiet"], ws,
                    env={"BOOK_FRAMEWORK_NO_UPDATE_CHECK": "0", "HOME": tmp, "USERPROFILE": tmp})
    state = json.load(open(os.path.join(ws, ".framework-check.json"))) if os.path.exists(os.path.join(ws, ".framework-check.json")) else {}
    check("update check: offline is silent, attempt recorded", code == 0 and out.strip() == "" and "last_attempt" in state, out)
    state.update(latest="999.0.0")
    json.dump(state, open(os.path.join(ws, ".framework-check.json"), "w"))
    code, out = run([py, "book-framework/tools/compile.py", "books/demo"], ws, env={"HOME": tmp, "USERPROFILE": tmp})
    check("update check: a newer version is announced after a build, nothing changed",
          code == 0 and "999.0.0 is available" in out and open(os.path.join(fw, "VERSION")).read().strip() != "999.0.0", out)
    os.remove(os.path.join(ws, ".framework-check.json"))

    # docx
    have_node = shutil.which("node") and os.path.isdir(os.path.join(fw, "node_modules", "docx"))
    if have_node:
        code, out = run(["node", "book-framework/tools/make_docx.js", "books/demo"], ws)
        check("docx: MANUSCRIPT.docx written", code == 0 and os.path.isfile(os.path.join(book, "MANUSCRIPT.docx")), out)
    elif REQUIRE_DOCX:
        check("docx: Node and the docx package available", False, "run npm install in the framework folder")
    else:
        print("SKIP docx: Node or the docx package missing (npm install in the framework folder)")

    # freeze
    before = open(os.path.join(book, "MANUSCRIPT.md"), encoding="utf-8").read()
    code, out = run([py, "book-framework/tools/freeze_book.py", "books/demo"], ws)
    check("freeze: the book gets its own tools", code == 0 and os.path.isfile(os.path.join(book, "tools", "languages.json")), out)
    code, out = run([py, "book-framework/tools/compile.py", "books/demo"], ws)
    check("freeze: the shared compile refuses a frozen book", code != 0 and "frozen" in out, out)
    code, out = run([py, "books/demo/tools/compile.py", "books/demo"], ws)
    after = open(os.path.join(book, "MANUSCRIPT.md"), encoding="utf-8").read()
    check("freeze: the frozen copy builds the same manuscript", code == 0 and before == after, out)

    # the example book builds, and its committed manuscript is current
    ex = os.path.join(fw, "examples", "the-keepers-ledger")
    if os.path.isdir(ex):
        committed = open(os.path.join(ex, "MANUSCRIPT.md"), encoding="utf-8").read()
        code, out = run([py, "tools/compile.py", "examples/the-keepers-ledger"], fw)
        rebuilt = open(os.path.join(ex, "MANUSCRIPT.md"), encoding="utf-8").read()
        check("example book: builds, committed MANUSCRIPT.md is current", code == 0 and committed == rebuilt, out)

    # skills
    code, out = run([py, "book-framework/tools/package_skills.py"], ws)
    n_skills = len([d for d in os.listdir(os.path.join(fw, "skills")) if os.path.isfile(os.path.join(fw, "skills", d, "SKILL.md"))])
    built = os.listdir(os.path.join(fw, "skills", "dist")) if os.path.isdir(os.path.join(fw, "skills", "dist")) else []
    check(f"skills: {n_skills} packaged", code == 0 and len(built) == n_skills, out)
finally:
    if KEEP:
        print("scratch kept at", tmp)
    else:
        shutil.rmtree(tmp, ignore_errors=True)

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)} passed, {len(failed)} failed")
sys.exit(1 if failed else 0)
