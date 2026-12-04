---
id: CORE-022
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:M,status:blocked
depends_on: CORE-005
title: CORE-022 API gateway
---
**Goal:** Single entry: tenant routing, rate limits, trace ids.

**Acceptance criteria**
- [ ] Spring Cloud Gateway app: route table from config, tenant from host/token, rate limiting on Valkey
- [ ] traceparent propagation; problem-details on errors

**Depends on:** CORE-005

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
