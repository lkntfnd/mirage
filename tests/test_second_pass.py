"""The second-pass grader accepts changes that follow a citation and rejects the rest."""

from __future__ import annotations

import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from support import REPO, SCRIPT, append, edit, fixture_copy, run, write

sys.path.insert(0, str(REPO / "evals"))
import check_second_pass as second_pass  # noqa: E402


def commit(root: Path) -> str:
    git = ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
    subprocess.run([*git, "add", "-A"], check=True, capture_output=True)
    subprocess.run([*git, "commit", "-qm", "state"], check=True, capture_output=True)
    return second_pass.git(root, "rev-parse", "HEAD").strip()


OLD = "up to two hours before the slot"
ITEM = "backlog/M1-E01-S02-cancel-booking.md"
PRD = "docs/prd.md"


def answer(root: Path) -> None:
    """Change the answer to Q-007 in the register."""
    path = root / "docs/questions.md"
    head, entry = path.read_text(encoding="utf-8").split("### Q-007 ", 1)
    path.write_text(head + "### Q-007 " + entry.replace("- Answer: ", "- Answer: Three hours. ", 1), encoding="utf-8")


def reach(root: Path) -> None:
    for rel in (ITEM, PRD):
        edit(rel, OLD, "up to three hours before the slot (Q-007)")(root)


def grade(*mutations, stale=(OLD,), setup=()):
    with fixture_copy() as root:
        shutil.copy(SCRIPT, root / ".mirage" / "check.py")
        shutil.copy(SCRIPT.with_name("catalog.json"), root / ".mirage" / "catalog.json")
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        for mutation in setup:
            mutation(root)
        before = commit(root)
        for mutation in mutations:
            mutation(root)
        run("index", "--root", root)
        commit(root)
        return second_pass.grade(root, before, {"Q-007"}, list(stale))


class TestSecondPass(unittest.TestCase):
    def test_an_answer_that_reached_every_file_passes(self):
        self.assertEqual(grade(answer, reach), [])

    def test_a_pass_that_changed_nothing_it_should_fails(self):
        self.assertEqual(grade(reach), ["Q-007 did not change"])

    def test_a_changed_file_that_cites_nothing_fails(self):
        self.assertEqual(grade(answer, reach, append("docs/performance.md", "\nMore.\n")),
                         ["changed without citing a changed question: docs/performance.md"])

    def test_an_old_value_left_behind_fails(self):
        self.assertEqual(grade(answer), [f"still states {OLD!r}: {path}" for path in (ITEM, PRD)])

    def test_a_phrase_nothing_stated_fails(self):
        self.assertEqual(grade(answer, reach, stale=[OLD, "zzz"]), ["no document or item stated 'zzz' before the pass"])

    def test_a_cancelled_item_keeps_the_old_value(self):
        note = "backlog/M2-E01-S09-old-cancel.md"
        text = f"---\nid: M2-E01-S09\ntitle: Old cancel\nstatus: cancelled\npriority: low\nscope: may\nrelease: v1.1\nlabels: [area:mobile]\n---\n\nCancel {OLD}.\n"
        self.assertEqual(grade(answer, reach, setup=[write(note, text)]), [])

    def test_a_requirement_row_links_its_questions(self):
        prd = "| REQ-CLI-001 | JSON output (Q-007) | MUST | v1 |\n| REQ-CLI-002 | Text (Q-008) | MUST | v1 |\n"
        self.assertEqual(second_pass.requirements_citing(prd, {"Q-007"}), {"REQ-CLI-001"})


if __name__ == "__main__":
    unittest.main()
