# Additions considered for 0.1.0

Status: recommendation of 2026-12-22, waiting for the owner. Nothing here is implemented. Accepted items go after 0.1.0.

A candidate is accepted only when it solves a problem seen in a run, serves mirage's one job, can be proved by a test or an evaluation, needs no new dependency, contradicts no ADR, does not lengthen the owner's default path, and is not better solved by removing something. The evidence is the `csv-cli` and `booking-app` runs of 2026-12-22. Section 11 of the [design](design.md) describes the runs. The counts below come from their registers and audit logs, which are not kept in this repository.

## Recommended, in order

### 1. Group questions the same way in every run

- **Problem.** The same brief can cost the owner twice as many questions from one run to the next.
- **Evidence.** Two `csv-cli` runs passed the same grader. One asked 94 questions for 79 areas, and only one question covered more than one area. The other asked 46 for 85 areas, and 22 covered several. In the first, 12 answers were "none", "nothing" or "not applicable", and the owner was left 88 delegated answers to confirm instead of 42.
- **Smallest design.** One rule in `mirage-interview`: when one decision settles several areas, or several areas of a document do not apply for the same reason, record one question that covers them all. The register already lets one question cover several areas, so the validator and the file format stay as they are.
- **Cost to the user.** None. The register and the confirmation list get shorter.
- **Proof.** Run `csv-cli` three times. Each run passes the grader and stays under 60 questions, and no document has two "not applicable" questions with the same reason.

This is the answer to "a smaller path for small projects". ADR 0003 rejects fixed profiles, and this needs none. `docs-ready` asks for the same coverage as before.

### 2. `check` says when the documents or the backlog changed since the last audit

- **Problem.** `docs-ready` accepts any documents audit, however old. Whether an audit still holds is the agent's judgement.
- **Evidence.** Design section 11 recorded this on 2026-10-08. In the first `csv-cli` run, a fix made after the documents audit gave `--layouts-dir` two different defaults in two documents. `check` printed `ok` and `docs-ready` printed `sufficient`. Only the later backlog audit found it.
- **Smallest design.** `mirage-audit` ends by running a command that writes a digest of the audited files into the audit log entry. The digest leaves out item statuses, evidence and generated files, so daily work does not make an audit stale. `check` reports `audit-stale` when the digest no longer matches.
- **Cost to the user.** One more line in each audit entry. This changes a file format in users' projects, so it needs the owner's decision and a rule for entries without a digest.
- **Proof.** Tests: a changed requirement reports `audit-stale`, a changed status does not, and an entry without a digest is accepted.

## Rejected

| Candidate | Why |
|---|---|
| A path filter for `check` | `check.py check \| grep <path>` already does it, and `--only` narrows by group. No run failed for lack of it. |
| Fixed small, medium and large profiles | ADR 0003 rejects them. |
| Check that a story's scenarios can pass before its blockers | It happened once, and the audit found it. The validator would have to guess which story delivers a scenario. |
| Store a delegated answer once instead of as recommendation and answer | It shortens the register, but it changes a file format and hides what was recommended when the owner later changes the answer. |
| Hide `coverage-req` until a backlog exists | `docs-ready` already leaves it out. |
| A question skeleton printed by `plan` | It saves the agent typing and invites one question per area, which candidate 1 is meant to reduce. |
| Writing product code, running coding agents, choosing models, hosting, dashboards, telemetry | Outside mirage's one job. |
