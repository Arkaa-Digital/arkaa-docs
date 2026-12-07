---
id: CORE-012
repo: arkaa-platform
squad: beta
labels: phase-0,squad:beta,type:build,size:S,status:blocked
depends_on: CORE-003
title: CORE-012 Audit service
---
**Goal:** Every write and sensitive read is traceable.

**Acceptance criteria**
- [ ] audit_log monthly partitions, hash chain
- [ ] JPA listener + read-audit annotation
- [ ] Tamper check job

**Depends on:** CORE-003

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
