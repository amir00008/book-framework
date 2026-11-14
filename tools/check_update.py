#!/usr/bin/env python3
"""
check_update.py: tell the writer when a newer Book Framework exists.

    python3 book-framework/tools/check_update.py            # check (at most once a week) and say what it found
    python3 book-framework/tools/check_update.py --quiet    # print only when there is something to do
    python3 book-framework/tools/check_update.py --now      # check now, ignoring the weekly limit
    python3 book-framework/tools/check_update.py --off      # stop checking in this writer-space (--on to resume)

Where to look comes from book-framework/upstream.json (a fork points it at
itself). What was last seen is kept per computer in .framework-check.json at
the writer-space root, which the writer-space .gitignore excludes:

    {"enabled": true, "every_days": 7, "last_check": "2026-11-13",
     "last_attempt": "2026-11-13", "latest": "1.1.0"}

Rules it keeps:
  * It never downloads, installs or changes anything. When a newer version
    exists it says so, with the CHANGELOG link, and points at "Keeping up to
    date" in book-framework/README.md. Updating is the writer's decision.
  * Offline, or any network error, it stays silent. A failed attempt is retried at most
    once a day. A successful check is repeated at most once every every_days days.
  * BOOK_FRAMEWORK_NO_UPDATE_CHECK=1 in the environment skips the network.
  * Claude Code skills installed in ~/.claude/skills/ are compared with the
    framework's own skills/ and named when they are older.

compile.py calls run(quiet=True) after every build. An AI session runs it at
session start (writer-space AGENTS.md). Standard library only.
"""
import datetime, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMEWORK = os.path.dirname(HERE)
SPACE = os.path.dirname(FRAMEWORK)
STATE = os.path.join(SPACE, ".framework-check.json")
TIMEOUT = 3
VERSION_RE = re.compile(r"^\d+(\.\d+){1,3}$")
SKILL_VERSION_RE = re.compile(r"\(skill (\d+(?:\.\d+)+)\)")


def vtuple(v):
    return tuple(int(x) for x in v.split("."))


def is_writer_space():
    # Only a real writer-space gets a state file. A bare checkout of the
    # framework (a contributor's clone) must not litter the folder around it.
    return os.path.isfile(os.path.join(SPACE, "AGENTS.md")) and os.path.isdir(os.path.join(SPACE, "_writer"))


def read_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_state(state):
    try:
        with open(STATE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
            f.write("\n")
    except OSError:
        pass


def local_version():
    try:
        return open(os.path.join(FRAMEWORK, "VERSION"), encoding="utf-8").read().strip()
    except OSError:
        return None


def fetch_latest(url):
    req = urllib.request.Request(url, headers={"User-Agent": "book-framework-update-check"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        text = r.read(64).decode("utf-8", "replace").strip()
    return text if VERSION_RE.match(text) else None


def stale_skills():
    """Claude Code skills in ~/.claude/skills/ older than the framework's own."""
    found = []
    home_skills = os.path.join(os.path.expanduser("~"), ".claude", "skills")
    ours = os.path.join(FRAMEWORK, "skills")
    if not os.path.isdir(home_skills) or not os.path.isdir(ours):
        return found
    for name in sorted(os.listdir(ours)):
        mine = os.path.join(ours, name, "SKILL.md")
        theirs = os.path.join(home_skills, name, "SKILL.md")
        if not (os.path.isfile(mine) and os.path.isfile(theirs)):
            continue
        a = SKILL_VERSION_RE.search(open(mine, encoding="utf-8").read())
        b = SKILL_VERSION_RE.search(open(theirs, encoding="utf-8").read())
        if a and (not b or vtuple(b.group(1)) < vtuple(a.group(1))):
            found.append((name, b.group(1) if b else "unversioned", a.group(1)))
    return found


def run(quiet=False, now=False):
    """Returns True when the writer has something to act on."""
    current = local_version()
    upstream = read_json(os.path.join(FRAMEWORK, "upstream.json"), {})
    url = upstream.get("version_url")
    space = is_writer_space()
    state = read_json(STATE, {}) if space else {}
    state.setdefault("enabled", True)
    state.setdefault("every_days", 7)
    today = datetime.date.today()
    news = False

    if not state["enabled"] and not now:
        if not quiet:
            print("Framework update check is off for this writer-space (--on to resume).")
        return False

    due = now
    if not due and space:
        last = state.get("last_check")
        try:
            age = (today - datetime.date.fromisoformat(last)).days if last else None
        except ValueError:
            age = None
        due = (age is None or age >= int(state["every_days"])) and state.get("last_attempt") != today.isoformat()
    if os.environ.get("BOOK_FRAMEWORK_NO_UPDATE_CHECK") == "1":
        due = False

    if due and url and current:
        state["last_attempt"] = today.isoformat()
        try:
            latest = fetch_latest(url)
            if latest:
                state["latest"] = latest
                state["last_check"] = today.isoformat()
        except Exception:
            pass                       # offline or unreachable: say nothing
        if space:
            write_state(state)

    latest = state.get("latest")
    if current and latest and VERSION_RE.match(current) and vtuple(latest) > vtuple(current):
        news = True
        print(f"Book Framework {latest} is available (this writer-space has {current}). "
              f"What changed: {upstream.get('changelog_url', upstream.get('repository', ''))}")
        print("To update: book-framework/README.md, \"Keeping up to date\". Nothing has been changed.")
    elif not quiet:
        when = state.get("last_check") or "never (offline or no writer-space)"
        print(f"Book Framework {current}: no newer version known (last checked {when}).")

    for name, have, want in stale_skills():
        news = True
        print(f"Claude Code skill {name} is {have}, the framework has {want}: "
              f"copy book-framework/skills/{name}/ to ~/.claude/skills/{name}/.")
    return news


if __name__ == "__main__":
    args = set(sys.argv[1:])
    if args & {"--off", "--on"}:
        if not is_writer_space():
            sys.exit("Not inside a writer-space: nothing to switch.")
        st = read_json(STATE, {})
        st["enabled"] = "--on" in args
        write_state(st)
        print("Framework update check " + ("on." if st["enabled"] else "off."))
        sys.exit(0)
    run(quiet="--quiet" in args, now="--now" in args)
