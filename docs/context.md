# Context - arkaa-docs

State (2026-12-05):
- DOC-001 (merged #5): Master Guide v2 (20 sections), ADR-001..025, build documents, 7 module spec files covering all 50 modules, delivery plan, operations runbook, data dictionary (xlsx + 12 CSVs), Phase 0 backlog workbook.
- DOC-002 (merged #6): conventions/ holds the shared rulebook: coding.md (layout, naming, API, events, DB from guide 12), story-template.md, pull-request-template.md (also .github/), definition-of-done.md, AGENTS.template.md (master copy of AGENTS.md). `scripts/check-conventions.sh` verifies these and fails on AGENTS.md / PR template drift.

- OPS-001: ops/ documents the nightly loop: README, schedule.md (IST, CRON_TZ=Asia/Kolkata), board.md (label state machine, transitions, merge rules, REST recipes), standalone prompts for planner/builder/reviewer/reporter (squad labels, label-only claiming), agent-log format. `scripts/check-ops.sh` verifies them.

Decisions since the guide: Node.js 24 LTS (ADR-025). GitHub GraphQL is not available to scheduled sessions, so status lives in issue labels via the REST API (ops/board.md). Work is split by squad: squad:alpha (web, docs, operations), squad:beta (Java platform); approval:pramod blocks merge like needs-human.

Known gap: three guide sections reference media/imageN.png files that were not exported; images render broken.

Next: WEB-001 and DEP-001 are merged. CORE-001 (squad:beta) is blocked + needs-human: the scheduled-session environment cannot reach Maven Central or a JDK 25 source (see arkaa-platform#1). OPS-002 waits on DEP-004 and CORE-018. Copy the prompts in ops/prompts into the scheduled tasks after this merges.
