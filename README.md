# Mirage

Mirage questions you about what you are building, then writes the documentation and the tasks that coding agents need to build it without guessing.

- **It asks first.** Every question comes with a recommended answer. Accept them one by one, or say "use your recommendations" and review the list later.
- **It writes what the project needs.** Requirements with stable IDs, architecture, tests, operations, agent rules, and a specification for each part, for any kind of project.
- **It plans only from sufficient documents.** Then it writes milestones, epics, stories and tasks as files in your repository.
- **It keeps them honest.** A bundled validator fails your CI when the documents and the plan drift apart.

## From a decision to a task

This comes from [an evaluation run](evals/README.md) on an invented command-line tool that matches bank payments to invoices. It is shortened, not reworded. The interview recorded a decision:

> **Q-029 How are ties, duplicates and near misses handled?**
> If more than one candidate remains, mark the invoice and the payments ambiguous and list them; never pick one. … Reason: a wrong paid mark is worse than asking the user to look.

The decision became rules and requirements, and the requirements became a story an agent can pick up and someone else can check:

> **M1-E04-S02 Match by date and never guess**
> req: REQ-MAT-003, REQ-MAT-004, REQ-MAT-006 · blocked by: M1-E04-S01 · lane: core
> - [ ] Two equal invoices and one payment are all ambiguous and nothing is paid.
> - [ ] A payment naming any ledger reference is never a date candidate.
> - [ ] Shuffling transactions and invoices does not change the result.

## Install in Claude Code

```
/plugin marketplace add anthropics/claude-plugins-official
/plugin marketplace add lkntfnd/mirage
/plugin install mirage@mirage
```

Then run `/mirage` in your project. [Installation details](#install) cover Codex and other agents.

> **Status: 0.1.0, the first version.** What has been proven, and what has not, is in [docs/design.md](docs/design.md) section 11. Sync has run against live GitHub Issues. The Plane, Jira and Linear adapters follow each vendor's documentation and have not run against a live tracker, so try them on a test project first.

## Everything is local first

Mirage writes every document and every backlog item as a file in your repository before anything else. Your tracker is only a view of those files. Plane, Jira, GitHub Issues and Linear are supported as board views.

- The files are the source of truth. Pull requests review them, and CI validates them.
- The tracker is a board for people who prefer one. Mirage pushes the plan there, and only status comes back.
- Each tracker item's title starts with its backlog ID, such as `M1-E02-S03`, so the board, the branches and the files all use the same name.
- Mirage reports an edit someone made on the board before it pushes. You choose whether to copy the edit into the file or let the push replace it.
- Comments, attachments and assignees on the board are yours. Mirage never changes them, and it never deletes a tracker item.
- You can plan without any tracker, and without tracker credentials.

## How it works

1. **Interview.** Mirage first settles what you are building: the parts it consists of, whatever kind each one is, and what the project involves, such as accounts, payments, outside systems or regulations. It shows you the documents that calls for and asks what else this project must write down. Then it asks every question those documents need, a round at a time, and each question comes with a recommended answer.
2. **Delegate when you are busy.** Say "use your recommendations" for one question, a round, a document or everything left. Mirage records those answers as delegated. They unblock work at once, and you can confirm them later in one pass.
3. **Inputs.** Mirage tells you what it cannot finish without and how to get each item:
   - information, such as legal texts
   - assets, such as logos and designs
   - accounts, such as a cloud provider or a payment provider
   - access to existing systems
   - tools
4. **Documents.** Mirage writes only the documents your project needs. A catalog of 43 document kinds covers common ground, such as APIs, data models, payments, privacy and integrations. A part of a kind the catalog does not know gets a component specification, and the project can declare documents of its own. Unknowns become tracked questions instead of invented facts.
5. **Audit.** A fresh-context review looks for contradictions, unsupported claims and requirements nobody could test. Each pass is logged in `docs/audit-log.md`.
6. **Sufficiency check.** No task is written until `check.py docs-ready` says the documentation is sufficient. When it is not, mirage comes back to you with the interview, scoped to exactly what is missing.
7. **Backlog.** Milestones, epics, stories and tasks become one Markdown file each, with IDs like `M1-E02-S03-T01`. Every story and task has:
   - its context, with requirement links
   - acceptance criteria
   - how it is verified
   - what is out of scope
   - its blockers
   - an area label that tells agents whose lane it is in
8. **Sync.** Optionally, mirage projects the backlog into your tracker.

## Skills

| Skill | What it does |
|---|---|
| [`/mirage`](skills/mirage/SKILL.md) | Sets up the project, reports where it stands and runs the next phase. Start here. |
| [`mirage-interview`](skills/mirage-interview/SKILL.md) | Settles every decision the documents need, with a recommendation per question. |
| [`mirage-docs`](skills/mirage-docs/SKILL.md) | Writes each required document from its template. |
| [`mirage-audit`](skills/mirage-audit/SKILL.md) | Validates and reviews the documents and the backlog, and logs each pass. |
| [`mirage-backlog`](skills/mirage-backlog/SKILL.md) | Checks that the documentation is sufficient, plans milestones, epics, stories and tasks locally, and lists what can start now. |
| [`mirage-sync`](skills/mirage-sync/SKILL.md) | Projects the backlog into Plane, Jira, GitHub Issues or Linear, and pulls status back. |

## What it writes into your project

```
README.md, AGENTS.md, CLAUDE.md, GLOSSARY.md  entry points, agent rules and glossary
docs/summary.md                               one page for someone who reads nothing else
docs/questions.md, docs/inputs.md             every decision, and everything still needed
docs/prd.md, docs/*.md                        the documents your project needs
docs/delivery.md                              how work is written, tracked and finished
docs/adr/, docs/audit-log.md                  decision records and the audit trail
backlog/                                      one file per milestone, epic, story and task
.mirage/                                      project facets and the validator your CI runs
```

Your project stays usable without mirage installed. `docs/delivery.md` explains the item format and the tracker rules, and `.mirage/check.py` needs only Python.

## Requirements

- Python 3.9 or newer, for the validator.
- [Matt Pocock's skills](https://github.com/mattpocock/skills). Mirage uses his `grilling` skill, the engine behind `/grill-me`, for the interview, and his `domain-modeling` skill for the glossary and decision records.

## Install

### Claude Code

Run the three commands [above](#install-in-claude-code).

Installing mirage also installs `mattpocock-skills` from the official Claude Code marketplace, which the first command adds. Claude Code usually has that marketplace already, and then the first command changes nothing. Without it, mirage installs but does not load, and `claude plugin list` reports that its dependency is not installed. Did you already copy Matt Pocock's skills into `~/.claude/skills` with `npx skills`? Then remove those copies, or you will have every skill twice.

### Codex and other agents

```bash
npx skills@latest add mattpocock/skills
npx skills@latest add lkntfnd/mirage
```

When the first installer asks which skills to take, select at least `grilling`, `grill-me`, `domain-modeling` and `to-questionnaire`. In Codex, start with `$mirage`.

## Usage

Run `/mirage` in your project. The first time, Claude Code asks you to approve copying the validator from the plugin's folder into `.mirage/`. Then mirage finds what already exists and runs the next step. Run it again at any time to continue, or after a change in scope. Run `/grill-me` when you want to stress-test one decision in depth, then `/mirage` again to record what you decided.

## Contributing

- [GLOSSARY.md](GLOSSARY.md) holds the vocabulary.
- [docs/design.md](docs/design.md) covers the design, and [docs/adr/](docs/adr/) the decisions behind it.
- [docs/validator.md](docs/validator.md) is the validator's contract.
- [docs/catalog.md](docs/catalog.md) lists every document kind.

Run the tests with `python3 -m unittest discover tests`. After editing `skills/mirage/scripts/catalog.json`, run `python3 scripts/render_catalog.py`.

## License

MIT
