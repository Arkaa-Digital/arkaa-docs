---
id: CORE-016
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:L,status:blocked
depends_on: CORE-004,CORE-009
title: CORE-016 Workflow hub v0: pipelines
---
**Goal:** Edit-and-upload pipelines without deployment (our OGA engine pattern).

**Acceptance criteria**
- [ ] JSON Schema for definitions; versions; dry-run
- [ ] Steps: source, filter, map, lookup, aggregate, validate, write, dump-file
- [ ] CEL expressions
- [ ] Run and step persistence with resume after restart

**Depends on:** CORE-004, CORE-009

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
