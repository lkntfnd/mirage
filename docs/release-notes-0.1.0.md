# Mirage 0.1.0

Draft for the GitHub release. Publish it only after the two open checks below are closed, and update them first.

Mirage questions you about what you are building, then writes the documentation and the tasks that coding agents need to build it without guessing. Everything is a file in your repository, and a bundled validator checks it in your CI.

## Install

```
/plugin marketplace add anthropics/claude-plugins-official
/plugin marketplace add lkntfnd/mirage
/plugin install mirage@mirage
```

Then run `/mirage` in your project. For Codex and other agents, see the README.

If you installed mirage before this release, uninstall and install it once. The earlier copy also called itself 0.1.0, so an update finds nothing new.

## What to expect

- Expect many questions. A small command-line tool took 94. You can answer "use your recommendations" and review the list later.
- Mirage leaves prices, dates and target numbers open for you. It does not make them up.
- Review the documents. The validator checks structure, links and coverage, not whether a decision is right.

## Open checks

- [ ] The evaluations through the installed plugin and `/mirage`
- [ ] A sync against live GitHub Issues. Plane, Jira and Linear are written from the vendors' documentation and are not proven.
