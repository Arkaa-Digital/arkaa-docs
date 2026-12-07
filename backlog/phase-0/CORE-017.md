---
id: CORE-017
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:L,status:blocked
depends_on: CORE-016
title: CORE-017 Workflow hub v0: processes and human tasks
---
**Goal:** Approvals and checklists across modules (discharge clearance later).

**Acceptance criteria**
- [ ] Steps: condition, parallel, human task, approval, wait-event, timer, notify, compensate
- [ ] Task inbox API (my tasks / role tasks)
- [ ] Sample: discount approval workflow

**Depends on:** CORE-016

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
