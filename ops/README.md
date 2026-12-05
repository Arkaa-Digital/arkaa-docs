# Agent operations

How the nightly loop of scheduled sessions runs without people. Change a rule here first (in a PR), then update the scheduled tasks to match.

| File | Use it for |
|---|---|
| [schedule.md](schedule.md) | Who runs when (IST) |
| [board.md](board.md) | Status labels, transitions, merge rules, REST recipes |
| [prompts/planner.md](prompts/planner.md) | Promote unblocked issues, list the queue per squad |
| [prompts/builder.md](prompts/builder.md) | Build the next ready story for one squad |
| [prompts/reviewer.md](prompts/reviewer.md) | Review and merge PRs from other sessions, fix red CI |
| [prompts/reporter.md](prompts/reporter.md) | Daily report issue for Pramod |
| [agent-log.md](agent-log.md) | One 5-line entry per agent run |

`scripts/check-ops.sh` checks that these files exist and agree with AGENTS.md and the REST-only setup.
