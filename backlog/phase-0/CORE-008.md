---
id: CORE-008
repo: arkaa-platform
squad: beta
labels: phase-0,squad:beta,type:build,size:S,status:blocked
depends_on: CORE-006
title: CORE-008 Licence service and feature flags
---
**Goal:** Only licensed modules are reachable.

**Acceptance criteria**
- [ ] module_master, tenant_licence, feature_flag
- [ ] Entitlement check API + Spring filter
- [ ] Dependency check on licence change

**Depends on:** CORE-006

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
