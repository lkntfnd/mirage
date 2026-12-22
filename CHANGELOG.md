# Changelog

Mirage's plugin, its validator and its vendored copy in a project share one version. This file lists what changed for the people who use them.

## 0.2.0

Steadier interviews, less for the agent to work out by hand, and changes that reach everything they should. Files in your project keep their format.

- **Steadier interviews.** Questions about how the team works, and about things that do not apply, are grouped. Questions about the product stay separate. On the same brief, two runs before this version asked 46 and 94 questions, and three runs of this version asked 52, 52 and 56.
- **`check.py status`.** One command prints where the project stands and which phase comes next. `/mirage` no longer works that out from four commands, and reports the counts it prints.
- **`check.py trace`.** Prints every line that names a question, an input, a requirement or an ADR, and every line that names a requirement citing it. After an answer changes, `status` lists the changed lines whose section names none of the changed answers.
- **References in Japanese and Chinese text.** `check` now sees an ID with no space after it. It may report a missing one that it overlooked before.
- **A change stays a change.** The audit after a changed answer reviews only that change, and reports older problems without fixing them.
- **No work on an outdated validator.** `/mirage` asks to update the project's copy before it runs a phase.

To update, run `claude plugin update mirage@mirage`. The next `/mirage` offers to replace the validator in your project.

## 0.1.0

The first release.

### What it does

- `/mirage` sets up a project, reports where it stands and runs the next phase.
- `mirage-interview` asks every question the project's documents need, each with a recommended answer. The owner can answer, or delegate one question, a round, a document or everything left.
- `mirage-docs` writes the documents the project needs from a catalog of 43 kinds, a component specification for any part the catalog does not know, and the documents a project declares for itself.
- `mirage-audit` reviews the documents and the backlog and logs each pass.
- `mirage-backlog` plans milestones, epics, stories and tasks as one Markdown file each, and only after `check.py docs-ready` prints `sufficient`.
- `mirage-sync` shows the backlog in GitHub Issues, Plane, Jira or Linear and pulls status back.
- `check.py` validates the documents and the backlog in the project's own CI. It needs Python 3.9 or newer and nothing else.

### Fixed since the pre-release on `main`

- The documented install now adds the official marketplace first. Without it the install finished and the plugin did not load.
- Sync finds edits people made on the board before it applies any status. Before, an item that was both moved and edited lost the edit without a report.
- "Let the push replace it" now writes the item back. Before, nothing was sent.
- A status changed only in the file is no longer overwritten by the older status on the board.
- Sync keeps labels people added on the board, in every tracker.
- Sync reports a parent, milestone, priority, estimate or due date changed on the board, not only a title, description or label.
- A changed answer now reaches files that use it without citing its question, and values worked out from it.
- After a change, mirage checks that every changed file cites the answer behind it, and reviews the change in a fresh context.
- `/mirage` says why copying the validator into the project needs approval.
- Reported counts come from the generated index.
- The `offline` flag no longer applies to every tool that runs locally.
- The executive summary is brought up to date after the backlog is planned.
- The GitHub adapter finds existing items by listing them, because GitHub's search lags behind new issues.

### Not proven yet

- Sync has run against live GitHub Issues only. The Plane, Jira and Linear adapters have not run against a live tracker.
- Two of the four evaluations, `corporate-website` and `hardware-kit`, have not run through the installed plugin. The two that did ran before the last changes to how mirage handles change requests, which the second pass covered.
- The GitHub sync has not been tried with finished items that carry evidence, estimates, due dates, removed blockers or deleted files.
- The skills install for Codex, and no Codex session has run them.

### Upgrading from the pre-release

The pre-release also called itself 0.1.0, so `claude plugin update` reports that it is already the latest version. Uninstall and install mirage once to get the release.
