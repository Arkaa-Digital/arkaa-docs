---
id: CORE-007
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:M,status:blocked
depends_on: CORE-006
title: CORE-007 Auth service adapter
---
**Goal:** Users, roles, permissions and data scope inside HMS.

**Acceptance criteria**
- [ ] user_master synced with Keycloak (admin API)
- [ ] role_master, permission_master (from module.yaml), role_permission_map, user_role_map
- [ ] Effective-permission API used by shell menus

**Depends on:** CORE-006

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
