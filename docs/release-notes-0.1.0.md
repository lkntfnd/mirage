# Mirage 0.1.0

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

- Expect many questions. A small command-line tool took 46 in one run and 94 in another, and a booking app took 81. You can answer "use your recommendations" and review the list later.
- Mirage leaves prices, dates and target numbers open for you. It does not make them up.
- The first time, Claude Code asks you to approve copying the validator into your project.
- Sync is proven against GitHub Issues for creating, updating and linking items, for reporting edits made on the board and for pulling status back. The Plane, Jira and Linear adapters are written from the vendors' documentation and are not proven, so try them on a test project first.
- Review the documents. The validator checks structure, links and coverage, not whether a decision is right.
