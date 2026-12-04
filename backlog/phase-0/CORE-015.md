---
id: CORE-015
repo: arkaa-platform
lane: codex
labels: phase-0,lane:codex,type:build,size:S,status:blocked
depends_on: CORE-004
title: CORE-015 Notification service
---
**Goal:** SMS/WhatsApp/email from events with templates and rules.

**Acceptance criteria**
- [ ] templates, rules, log tables
- [ ] Provider SPI with a console stub provider (real providers later)

**Depends on:** CORE-004

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
