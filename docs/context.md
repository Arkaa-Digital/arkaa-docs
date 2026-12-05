# Context - arkaa-docs

State (2026-12-05):
- DOC-001 (merged #5): Master Guide v2 (20 sections), ADR-001..025, build documents, 7 module spec files covering all 50 modules, delivery plan, operations runbook, data dictionary (xlsx + 12 CSVs), Phase 0 backlog workbook.
- DOC-002: conventions/ holds the shared rulebook: coding.md (layout, naming, API, events, DB from guide 12), story-template.md, pull-request-template.md (also .github/), definition-of-done.md, AGENTS.template.md (master copy of AGENTS.md). `scripts/check-conventions.sh` verifies these and fails on AGENTS.md / PR template drift.

Decisions since the guide: Node.js 24 LTS (ADR-025). GitHub GraphQL is not available to Claude cloud sessions, so agents track status with issue labels via the REST API; the Projects board is updated by humans or Codex only.

Known gap: three guide sections reference media/imageN.png files that were not exported; images render broken.

Next: OPS-001 (agent operations), which unblocks once DOC-002 merges; DOC-002 also unblocks CORE-001, WEB-001 and DEP-001.
