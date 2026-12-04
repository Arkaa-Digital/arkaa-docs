---
id: CORE-009
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:M,status:blocked
depends_on: CORE-004
title: CORE-009 Configuration service: settings and custom fields
---
**Goal:** Hospital differences live in config, not code.

**Acceptance criteria**
- [ ] config_key_master/config_value with tenant > facility > department inheritance
- [ ] custom_field_master + ext JSONB validation helper

**Depends on:** CORE-004

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
