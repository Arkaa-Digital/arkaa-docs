# Session schedule (IST) - edit times here, then update the scheduled tasks

| Time | Who | Job | Prompt |
|---|---|---|---|
| 19:45 | Scheduled session | PLANNER: promote issues whose dependencies closed, list tonight's queue per squad | [planner](runbooks/planner.md) |
| 20:00 | Scheduled session | BUILDER, workstream beta: top ready squad:beta issue | [builder](runbooks/builder.md) |
| 20:05 | Scheduled session | BUILDER, workstream alpha: top ready squad:alpha issue | [builder](runbooks/builder.md) |
| 01:00 | Scheduled session | BUILDER 2 (each workstream): fix review comments, then next ready issue | [builder](runbooks/builder.md) |
| 01:10 | Reviewer from the other workstream | Reviews PRs it did not open | [reviewer](runbooks/reviewer.md) |
| 05:30 | Scheduled session | REVIEWER: review open PRs, merge green auto-merge-ok PRs, fix red CI | [reviewer](runbooks/reviewer.md) |
| 07:30 | Scheduled session | REPORTER: issue "Daily report YYYY-MM-DD" with done / blocked / questions for Pramod | [reporter](runbooks/reporter.md) |
| 08:00-19:30 | Pramod | 10-minute check: answer needs-human questions, approve approval:pramod items | - |

Rules: every job is idempotent (safe to re-run), so a job cut off by a usage limit simply continues next run.

Scheduled tasks use `CRON_TZ=Asia/Kolkata` so the times above stay in IST (e.g. the 20:00 builder: `CRON_TZ=Asia/Kolkata 0 20 * * *`). Each task's prompt is the matching file in [runbooks/](runbooks/); change the file here first, then paste it into the scheduled task. Status labels and merge rules: [board.md](board.md).
