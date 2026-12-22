---
name: mirage
description: Start or continue mirage in this project. Sets up .mirage/, checks the required skills, reports where the documentation and backlog stand, and runs the next phase. Use when the owner types /mirage, or asks to start, continue or check the project's mirage documentation and backlog.
disable-model-invocation: true
---

# Mirage

Mirage takes a project from idea to a complete, validated documentation set and a local backlog that agents build from. You run its phases in order and stop only where the owner must decide.

Mirage's vocabulary is fixed. The owner makes decisions, a question is a decision recorded in `docs/questions.md`, an input is something needed from outside the conversation recorded in `docs/inputs.md`, and the backlog in `backlog/` is the only source of truth for planned work. A tracker such as Plane or Jira only shows that backlog as a board.

## 1. Check the required skills

Mirage's interview runs on Matt Pocock's `grilling` and `domain-modeling` skills. Confirm both are in your available skills.

If either is missing, stop and tell the owner how to install them:

- **Claude Code.** `/plugin install mattpocock-skills@claude-plugins-official`, then `/reload-plugins`.
- **Codex and other agents.** `npx skills@latest add mattpocock/skills`, selecting `grilling`, `grill-me`, `domain-modeling` and `to-questionnaire`.

Done when both skills are available.

## 2. Set up .mirage/

The validator lives in the project so the project's CI can run it without mirage installed.

- If `.mirage/check.py` is absent, create `.mirage/` and copy `scripts/check.py` and `scripts/catalog.json` from this skill's folder into it.
- If it is present, compare it with this skill's copy, by `MIRAGE_VERSION` and then by content. Compare the content with one plain `cmp` command that holds full paths. When that is refused, read the `MIRAGE_VERSION` line in both files, tell the owner that only the versions were compared, and go on. When this skill's copy is newer, or is the same version with different content, tell the owner, and copy both files over when the owner agrees. Updating changes files in their repository. A newer validator can report things the older one accepted, so run `python3 .mirage/check.py check` after an update and fix what it reports first.

Copy with one plain command that holds full paths, no variables and nothing else. This skill's folder is outside the project, so the agent's permission system may ask the owner to approve it. Say first that the command copies mirage's validator into the project. When it is refused and nobody can approve it, such as in a non-interactive run, give the owner the exact command to run and stop. Never retype the files, because a copy that differs silently is a validator nobody can trust.

The same holds for an update. The phases use commands that an older validator does not have, so ask about the update and wait for the answer before any phase. Run a phase on an older validator only when the owner has declined the update, has heard that a changed answer cannot be traced, and still wants to go on.

Every later step runs the validator as `python3 .mirage/check.py <command>` from the project root. Python 3.9 or newer is required.

Done when `python3 .mirage/check.py version` prints a version.

## 3. Read the project state

Run `python3 .mirage/check.py status`. It prints where the documents, the questions, the inputs and the backlog stand, what can start now, and the next phase with its reason. It works before `.mirage/project.json` exists. A validator that does not know the command is older than this skill, so update it as step 2 says.

Give the owner that state in a few lines, with the numbers as printed.

`check --only` takes any of these groups, comma-separated: `project`, `docs`, `index`, `register`, `prd`, `refs`, `coverage`, `backlog`, `sources`, `links`, `secrets`.

## 4. Run the next phase

Invoke the skill `status` names after `next:`. When it finishes, run `status` again and continue. After a changed answer it also lists the lines that changed in a section that does not name it. Before you finish, add the question's ID to each one that follows it. Stop when `status` says `nothing`, when the owner stops you or when a phase needs the owner.

`status` cannot see two things:

- The documents or the backlog changed since the last audit. Then run `mirage-audit`.
- The owner wants a tracker board. Then run `mirage-sync`.

**The backlog waits for the documentation.** Never start `mirage-backlog` while `docs-ready` is not `sufficient`. Tasks written from thin documents carry guesses into every lane. Close the gaps first: `mirage-interview` for missing decisions, then `mirage-docs`, then `mirage-audit`.

For a change request on a documented project, run the same phases on the change only: `mirage-interview` for the new decisions, `mirage-docs` for the affected documents, `mirage-backlog` for the items that already exist and rest on the change, then `mirage-audit` for both. When the change adds requirements, audit the documents before `mirage-backlog` plans new items for them. When the owner's request already gives the answers, record them and skip the interview.

The owner can run `/grill-me` at any time to stress-test one decision in depth. Afterwards run `/mirage` again, so `mirage-interview` records what was decided.

## 5. Keep the validator in CI

When the project has CI and no step runs the validator yet, add one that runs `python3 .mirage/check.py check` on every pull request. [references/ci.md](references/ci.md) has ready-made steps for common CI services. Done when the step exists, or the owner declined it.

## Finish

Run `python3 .mirage/check.py status` once more. Report which phases ran, then its numbers as printed: open questions, delegated answers awaiting confirmation, missing inputs, whether `docs-ready` and `check` are clean, and what can start now per lane.
