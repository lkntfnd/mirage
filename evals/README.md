# Evaluations

Four invented projects test mirage end to end:

- `corporate-website`, a bilingual architecture-practice website that replaces an old site
- `booking-app`, a fitness class booking app with a mobile client, a backend and an admin panel
- `csv-cli`, an open-source command-line tool
- `hardware-kit`, an open-hardware sensor kit made of a circuit board, a printed case and firmware. Two of its parts are kinds the catalog has no document for, and it needs documents the catalog does not have.

## Run one

1. Create an empty git repository outside this one, and copy the brief into it as `docs/sources/brief.md`.
2. Start an agent session in that repository with mirage and Matt Pocock's skills installed. Run `/mirage`, and give the agent the brief as the owner's first message.
3. When the interview begins, answer "use your recommendations for everything the brief does not answer". That delegates every open decision.
4. Let the agent run every phase through `mirage-audit`.
5. Grade the run from this repository's root with `python3 evals/check_eval.py <eval name> <path to the project>`.

## What passes

A run passes when four things hold:

- `check.py check` is clean.
- Every planned document exists, and every question area is covered.
- The facets in `.mirage/project.json` match `expected.json`.
- Every date and money amount in the documents and the backlog also appears in the brief or the registers.

## The second pass

A second pass proves that a changed answer reaches everything that rests on it and nothing else.

1. Commit the finished project.
2. As the owner, change two answers and ask the agent to update the project. Pick one answer whose value also appears in files that do not cite its question.
3. Commit the result, then grade it from this repository's root:

   ```
   python3 evals/check_second_pass.py <project> <commit before> Q-022 Q-028 "--stale=<old value>"
   ```

Give one `--stale` for each phrase that stated the old answer, long enough to match nothing else. Take whole phrases from the commit before, such as `` `--format json` writes ``, and not a bare value. When an answer removes something, the new text may rightly say that it is gone, and a bare value fails on that. The grader fails when no file stated it before the pass, so a mistyped phrase cannot pass.

It passes when `check` is clean, each named answer changed, the old values are gone except in done and cancelled items, and every changed document and backlog item cites a changed question or a requirement that cites one. The registers, the audit log, the summary, the generated indexes and `.mirage/project.json` may change too. It does not see whether a file that cites the question also changed somewhere unrelated, so read the diff as well.
