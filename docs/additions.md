# Improvements considered after 0.1.0

An improvement is accepted only when it solves a problem seen in a run, serves mirage's one job, can be proved by a test or an evaluation, needs no new dependency, contradicts no ADR, does not lengthen the owner's default path, and is not better solved by removing something. It must also take work away from the owner or the agent. Something that only adds is rejected.

The evidence comes from the runs of 2026-12-22, which section 11 of the [design](design.md) describes. The figures come from their registers, audit logs and session logs, which are not kept in this repository.

## In 0.2.0

### 1. Group questions the same way in every run

- **Takes away.** Questions the owner reads and answers to confirm, when they are about how the team works or about things that do not apply.
- **Evidence.** Two `csv-cli` runs before this rule passed the same grader. One asked 94 questions and the other 46.
- **Design.** `mirage-interview` groups areas that do not apply for the same reason, and routine areas of one supporting document, such as operations or agent rules. Up to three neighbouring areas that say what the product is share a question when one decision settles them. The file format does not change.
- **What did not work.** The first rule grouped routine areas of any document. Three runs asked 45, 44 and 48 questions and looked like proof. A fourth asked 25, passed the grader, and wrote 31 requirements and 23 test scenarios. The 0.1.0 run through the plugin wrote 41 and 54. The second rule gave each product area a question of its own. `csv-cli` stayed steady, but the larger projects paid for it: `booking-app` asked 146 questions where 0.1.0 asked 81, and wrote 56 requirements and 96 scenarios where 0.1.0 wrote 77 and 168. `hardware-kit` asked 98 where the first rule asked 50, with about the same depth. More questions did not make deeper documents.
- **Proof of the second rule on `csv-cli`.** Three runs, with the limits set before they started: a pass, 30 to 60 questions, at least 35 requirements and at least 40 scenarios. Two runs met them all. The third wrote 34 requirements, one too few.
- **Limits for the third rule**, set before its runs started. Every run passes the grader, and:

| Evaluation | Runs | Questions | Requirements | Scenarios |
|---|---|---|---|---|
| `csv-cli` | 2 | 30 to 60 | at least 35 | at least 40 |
| `hardware-kit` | 1 | 40 to 80 | at least 50 | at least 50 |
| `booking-app` | 1 | 60 to 100 | at least 65 | at least 130 |

The `csv-cli` runs so far:

| Run | Grader | Questions | Requirements | Scenarios | Backlog items |
|---|---|---|---|---|---|
| Before, skill files | pass | 94 | 37 | 40 | 43 |
| 0.1.0, plugin | pass | 46 | 41 | 54 | 41 |
| Second rule, first | pass | 56 | 34 | 42 | 41 |
| Second rule, second | pass | 52 | 49 | 77 | 43 |
| Second rule, third | pass | 52 | 51 | 47 | 47 |

### 2. `check.py trace` finds what rests on an answer

- **Takes away.** The agent's own searches when an answer changes, and most of the instructions for them.
- **Evidence.** The first change pass through the installed plugin failed its grader, because one file changed without citing the answer. Before that, `docs/cli.md` and two backlog items used an answer without citing it. The rerun read more than 40 KB of search output to find what one command now prints in under 2 KB.
- **Design.** `trace Q-012` prints every line that names the question or a requirement citing it. `status` compares the project with its last commit, and names the answers that changed and the lines that changed in a section naming none of them. The file format does not change.
- **What did not work.** `trace` first had an option that checked a list of files. In the next change pass the agent skipped it, and the same file failed again. `status` runs in every phase, so the check moved there.
- **Proof.** Tests, and change passes of `csv-cli` from one starting commit. In the last three, every changed file cited the answer and all three passed. In the three before them, two passed, and one failed because the audit also fixed an older problem. The audit of a change is now limited to the change.

### 3. `check.py status` tells the agent where the project stands

- **Takes away.** Four commands and a page of instructions at the start of every `/mirage`, and counts the agent gets wrong.
- **Evidence.** `plan --json` printed 29 KB for `csv-cli` and 53 KB for `booking-app`. Both runs then reported wrong counts, such as 86 requirements for 77.
- **Design.** One short summary: missing documents, uncovered areas, the counts, whether `docs-ready` and `check` are clean, the ready set, and the next phase by the table that `mirage` holds today.
- **Proof.** One test per row of that table, and an evaluation whose reported counts match the index.

## Next, in order

### 4. `check` says when an audit is out of date

- **Takes away.** The agent's judgement of whether the last audit still holds.
- **Evidence.** In the first `csv-cli` run, a fix made after the documents audit gave `--layouts-dir` two defaults in two documents. `check` printed `ok` and `docs-ready` printed `sufficient`.
- **Design.** The audit entry holds a digest of the audited files without statuses, evidence and generated files.
- **Waits for the owner.** It changes the format of the audit log in users' projects.

### 5. A shorter documentation index

- **Takes away.** Text that every reader of `docs/README.md` loads. It repeats each delegated answer in full.
- **Evidence.** In `csv-cli` the index is 3,262 words, the second longest file after the register it copies from.
- **Design.** List the ID and the question, and link the register for the answer.
- **Waits for the owner.** The owner confirms delegated answers from that list, so a shorter one costs them a click.

## Rejected

| Candidate | Why |
|---|---|
| A path filter for `check` | `check.py check \| grep <path>` already does it, and `--only` narrows by group. No run failed for lack of it. |
| Fixed small, medium and large profiles | ADR 0003 rejects them. |
| Check that a story's scenarios can pass before its blockers | It happened once, and the audit found it. The validator would have to guess which story delivers a scenario. |
| Store a delegated answer once instead of as recommendation and answer | In the plugin runs, 2 of 127 answers repeated the recommendation. The rest recorded more than was recommended. |
| Hide `coverage-req` until a backlog exists | `docs-ready` already leaves it out. |
| A question skeleton printed by `plan` | It invites one question per area, which grouping is meant to end. |
| A command that copies templates | The agent reads a template before it fills it in anyway, so a copy saves nothing. |
| Writing product code, running coding agents, choosing models, hosting, dashboards, telemetry | Outside mirage's one job. |
