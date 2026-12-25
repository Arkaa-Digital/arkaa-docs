# Context - arkaa-docs

State (2026-12-05):
- DOC-001 (merged #5): Master Guide v2 (20 sections), ADR-001..025, build documents, 7 module spec files covering all 50 modules, delivery plan, operations runbook, data dictionary (xlsx + 12 CSVs), Phase 0 backlog workbook.
- DOC-002 (merged #6): conventions/ holds the shared rulebook: coding.md (layout, naming, API, events, DB from guide 12), story-template.md, pull-request-template.md (also .github/), definition-of-done.md, CONTRIBUTING.template.md (master copy of CONTRIBUTING.md). `scripts/check-conventions.sh` verifies these and fails on CONTRIBUTING.md / PR template drift.

- OPS-001: ops/ documents the nightly loop: README, schedule.md (IST, CRON_TZ=Asia/Kolkata), board.md (label state machine, transitions, merge rules, REST recipes), standalone runbooks for planner/builder/reviewer/reporter (squad labels, label-only claiming), run-log format. `scripts/check-ops.sh` verifies them.

Decisions since the guide: Node.js 24 LTS (ADR-025). GitHub GraphQL is not available to scheduled sessions, so status lives in issue labels via the REST API (ops/board.md). Work is split by squad: squad:alpha (web, docs, operations), squad:beta (Java platform); approval:pramod blocks merge like needs-human.

- DOC-003: data dictionary (xlsx and CSV) records what CORE-010 shipped: table `global_indicator_label` (tenant display-text override, RLS by tenant, audit columns), column `global_indicator_detail.demo_only`, and Phase 0 shared-only indicator rows (owner answer on arkaa-platform#10). Tables 216, Fields 3123.

- WEB-022 (docs part): build documents §2.2 shows the arkaa-web folder layout after the move to core/features (apps/shell core and feature domains, apps/template-remote); libs/remote-template and libs/features are gone.

Known gap: three guide sections reference media/imageN.png files that were not exported; images render broken.

Next: Merged so far: DOC-001/002, OPS-001, WEB-001, WEB-002, DEP-001, CORE-001/002/003. In review: WEB-004 (arkaa-web #12-#15), CORE-004/005/012/013, DEP-002, TPL-001. Ready: WEB-003. OPS-002 waits on DEP-004 (CORE-018 done).
- DEP-015: docs/plan/local-demo.md lists only Docker Desktop and Git, the clone layout, demo.ps1 / demo.sh commands, first-run time and a "What you can demo" table.
- DOC-007: screen designs for approval in docs/design (app shell, Administration panel, Organisation, Users and roles, Settings, Masters, table states).
- OPS-002: docs/plan/phase-0-exit-review.md holds the Phase 0 exit checklist, the Phase 1 backlog (the 13 stories of docs/plan/phase-1 with their issues), open risks, the exit demo and the go / no-go recommendation.

- DOC-008: `docs/standards/04-ui-design-system.md` (binding UI standard v2: compact density, 13 px body, 32 px controls and grid rows, focus ring, grid, list and edit template, export, record history, motion) and Phase 1 feature 0 `docs/plan/phase-1/00-ui-foundation.md` with its 12 stories, built before the journey features.
