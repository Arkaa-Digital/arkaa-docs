---
id: CORE-006
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:M,status:blocked
depends_on: CORE-004,CORE-005
title: CORE-006 Organisation service
---
**Goal:** Tenants, facilities, departments, wards, rooms, beds.

**Acceptance criteria**
- [ ] Tables per data dictionary (organisationservice.*)
- [ ] OpenAPI contract first, then CRUD + search APIs
- [ ] Events organisation.facility.created.v1 etc.
- [ ] Contract + integration tests

**Depends on:** CORE-004, CORE-005

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
