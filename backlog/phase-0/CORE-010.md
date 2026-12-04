---
id: CORE-010
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:M,status:blocked
depends_on: CORE-009
title: CORE-010 Configuration service: Global Indicators
---
**Goal:** Every dropdown served from one master.

**Acceptance criteria**
- [ ] global_indicator + detail tables (v1 model kept)
- [ ] Seed GI-0001..GI-0041 from data dictionary
- [ ] Cached lookup API; tenant overrides; deprecate

**Depends on:** CORE-009

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
