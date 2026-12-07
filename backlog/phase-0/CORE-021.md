---
id: CORE-021
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:M,status:blocked
depends_on: CORE-019,DEP-001
title: CORE-021 Compact profile assembly
---
**Goal:** One runtime per small customer, built from a manifest.

**Acceptance criteria**
- [ ] apps/compact selects services by manifest
- [ ] Single docker image; boots against dev stack
- [ ] Smoke test: create tenant > user > patient

**Depends on:** CORE-019, DEP-001

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
