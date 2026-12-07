# Squad operations

How the nightly loop of scheduled sessions runs without people. Change a rule here first (in a PR), then update the scheduled tasks to match.

| File | Use it for |
|---|---|
| [schedule.md](schedule.md) | Who runs when (IST) |
| [board.md](board.md) | Status labels, transitions, merge rules, REST recipes |
| [runbooks/planner.md](runbooks/planner.md) | Promote unblocked issues, list the queue per squad |
| [runbooks/builder.md](runbooks/builder.md) | Build the next ready story for one squad |
| [runbooks/reviewer.md](runbooks/reviewer.md) | Review and merge PRs from other sessions, fix red CI |
| [runbooks/reporter.md](runbooks/reporter.md) | Daily report issue for Pramod |
| [run-log.md](run-log.md) | One 5-line entry per contributor run |

`scripts/check-ops.sh` checks that these files exist and agree with CONTRIBUTING.md and the REST-only setup.
