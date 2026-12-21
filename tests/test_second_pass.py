"""The second-pass grader accepts changes that follow a citation and rejects the rest."""

from __future__ import annotations

import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from support import REPO, SCRIPT, append, edit, fixture_copy, run

sys.path.insert(0, str(REPO / "evals"))
import check_second_pass as second_pass  # noqa: E402

CITING_ITEM = "backlog/M1-E01-S02-cancel-booking.md"


def commit(root: Path) -> str:
    git = ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
    subprocess.run([*git, "add", "-A"], check=True, capture_output=True)
    subprocess.run([*git, "commit", "-qm", "state"], check=True, capture_output=True)
    return second_pass.git(root, "rev-parse", "HEAD").strip()


def grade(*mutations, stale=()):
    with fixture_copy() as root:
        shutil.copy(SCRIPT, root / ".mirage" / "check.py")
        shutil.copy(SCRIPT.with_name("catalog.json"), root / ".mirage" / "catalog.json")
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        before = commit(root)
        append("docs/questions.md", "\n")(root)
        for mutation in mutations:
            mutation(root)
        run("index", "--root", root)
        commit(root)
        return second_pass.grade(root, before, {"Q-007"}, list(stale))


class TestSecondPass(unittest.TestCase):
    def test_a_changed_file_that_cites_the_question_passes(self):
        self.assertEqual(grade(edit(CITING_ITEM, "up to two hours", "up to three hours")), [])

    def test_a_changed_file_that_cites_nothing_fails(self):
        self.assertEqual(grade(append("docs/performance.md", "\nMore.\n")),
                         ["changed without citing a changed question: docs/performance.md"])

    def test_an_old_value_left_behind_fails(self):
        self.assertEqual(grade(stale=["up to two hours before the slot"]),
                         [f"still states 'up to two hours before the slot': {path}" for path in (CITING_ITEM, "docs/prd.md")])

    def test_a_requirement_row_links_its_questions(self):
        prd = "| REQ-CLI-001 | JSON output (Q-007) | MUST | v1 |\n| REQ-CLI-002 | Text (Q-008) | MUST | v1 |\n"
        self.assertEqual(second_pass.requirements_citing(prd, {"Q-007"}), {"REQ-CLI-001"})


if __name__ == "__main__":
    unittest.main()
