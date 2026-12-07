---
id: CORE-004
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:M,status:blocked
depends_on: CORE-003
title: CORE-004 Transactional outbox and event publishing
---
**Goal:** Events are reliable and the same code works packed or distributed.

**Acceptance criteria**
- [ ] Outbox table per schema; event envelope (CloudEvents fields)
- [ ] In-process delivery via Spring Modulith publication registry (Compact)
- [ ] Kafka relay adapter behind a profile (Distributed)
- [ ] Idempotent consumer helper (processed event ids)

**Depends on:** CORE-003

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
