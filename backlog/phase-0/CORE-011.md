---
id: CORE-011
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:S,status:blocked
depends_on: CORE-009
title: CORE-011 Configuration service: number series
---
**Goal:** UHID, IP no, invoice no with gap-free option.

**Acceptance criteria**
- [ ] Patterns {FAC}{FY}{SEQ:n}; resets; row-lock allocation
- [ ] Concurrency test: 1,000 parallel allocations, no duplicates, no gaps

**Depends on:** CORE-009

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
