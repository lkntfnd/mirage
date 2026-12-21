"""Grade the second pass of an evaluation: a changed answer reaches what rests on it, and nothing else.

Usage: python3 evals/check_second_pass.py <project dir> <commit before> Q-nnn [Q-nnn ...] --stale=TEXT [--stale=TEXT ...]

The project's HEAD holds the state after the pass. Exits 1 when any criterion fails.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REGISTERS = ("docs/questions.md", "docs/inputs.md", "docs/audit-log.md")
FREE = REGISTERS + ("docs/summary.md", "docs/README.md", "backlog/README.md", ".mirage/project.json")
# A finished or dropped item records what was built or planned then, so it keeps the old value.
CLOSED = re.compile(r"^status: *(done|cancelled) *$", re.M)
REQ = re.compile(r"\bREQ-[A-Z][A-Z0-9]{1,7}-\d{3}\b")


def git(project: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(project), *args], capture_output=True, text=True, check=True).stdout


def show(project: Path, commit: str, path: str) -> str:
    result = subprocess.run(["git", "-C", str(project), "show", f"{commit}:{path}"], capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else ""


def names(text: str, ids: set) -> bool:
    return any(re.search(rf"\b{re.escape(entry)}\b", text) for entry in ids)


def paths(project: Path, command: str, *args: str) -> list:
    return [path for path in git(project, command, "-z", *args).split("\0") if path]


def question_entry(register: str, question: str) -> str:
    match = re.search(rf"^### {question} .*?(?=^##|\Z)", register, re.M | re.S)
    return match.group().strip() if match else ""


def requirements_citing(prd: str, questions: set) -> set:
    """Requirements whose table row cites one of the questions."""
    found = set()
    for line in prd.splitlines():
        first = REQ.search(line.split("|")[1]) if line.startswith("|") and line.count("|") > 1 else None
        if first and names(line, questions):
            found.add(first.group())
    return found


def grade(project: Path, before: str, questions: set, stale: list) -> list:
    failures = []
    if git(project, "status", "--porcelain").strip():
        failures.append("the project has uncommitted changes")
    check = subprocess.run([sys.executable, str(project / ".mirage" / "check.py"), "check", "--root", str(project)],
                           capture_output=True, text=True)
    if check.returncode != 0:
        failures.append("check is not clean:\n" + check.stdout.strip())

    changed = paths(project, "diff", "--name-only", "--no-renames", before, "HEAD")
    registers = [show(project, commit, "docs/questions.md") for commit in (before, "HEAD")]
    for question in sorted(questions):
        old, new = (question_entry(register, question) for register in registers)
        if not old or old == new:
            failures.append(f"{question} did not change")
    linked = set(questions)
    for commit in (before, "HEAD"):
        linked |= requirements_citing(show(project, commit, "docs/prd.md"), questions)
    for path in changed:
        if path not in FREE and not names(show(project, before, path) + show(project, "HEAD", path), linked):
            failures.append(f"changed without citing a changed question: {path}")

    scope = ("docs", "backlog", "AGENTS.md", "README.md", "GLOSSARY.md", "CONTEXT.md")
    scanned = {path for commit in (before, "HEAD") for path in paths(project, "ls-tree", "-r", "--name-only", commit, "--", *scope)
               if path not in FREE and not path.startswith("docs/sources/")}
    before_texts = [show(project, before, path) for path in scanned]
    for value in stale:
        if not any(value in text for text in before_texts):
            failures.append(f"no document or item stated {value!r} before the pass")
    for path in sorted(scanned):
        text = show(project, "HEAD", path)
        if path.startswith("backlog/") and CLOSED.search(text):
            continue
        failures += [f"still states {value!r}: {path}" for value in stale if value in text]
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("project", type=Path)
    parser.add_argument("before")
    parser.add_argument("questions", nargs="+")
    parser.add_argument("--stale", action="append", required=True, metavar="TEXT",
                        help="a phrase that stated the old answer, long enough to match nothing else")
    args = parser.parse_args()
    failures = grade(args.project.resolve(), args.before, set(args.questions), args.stale)
    print("\n".join(failures + [f"FAIL: {len(failures)} problems"]) if failures else "PASS")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
