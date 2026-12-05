# Agent schedule (IST) - edit times here, then update the scheduled tasks

| Time | Who | Job | Uses |
|---|---|---|---|
| 19:45 | Claude (scheduled) | PLANNER: unblock issues whose dependencies closed, order the night queue, tag up to 2 codex issues with "@codex" | Claude window A |
| 20:00 | Claude (scheduled) | BUILDER 1: top ready claude-lane issue | Claude window A |
| 20:05 | Codex (via @codex) | builds the tagged codex-lane issues | Codex quota |
| 01:00 | Claude (scheduled) | BUILDER 2: next claude-lane issue, then fix review comments | Claude window B |
| 01:10 | Codex (auto review) | reviews Claude PRs | Codex quota |
| 05:30 | Claude (scheduled) | REVIEWER: review Codex PRs, merge green auto-merge-ok PRs, fix red CI | Claude window C |
| 07:30 | Claude (scheduled) | REPORTER: summary issue "Daily report YYYY-MM-DD" with done / blocked / questions for you | Claude window C |
| 08:00-19:30 | You | Your own work. 10-minute check: answer needs-human questions, approve needs-human PRs | - |

Rules: every job is idempotent (safe to re-run), so a job cut off by a usage limit simply continues next run.

Scheduled tasks use `CRON_TZ=Asia/Kolkata` so the times above stay in IST (e.g. BUILDER 1: `CRON_TZ=Asia/Kolkata 0 20 * * *`). Each task's prompt is the matching file in [prompts/](prompts/); change the file here first, then paste it into the scheduled task. Status labels and merge rules: [board.md](board.md).
