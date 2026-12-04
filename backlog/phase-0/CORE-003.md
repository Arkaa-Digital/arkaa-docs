---
id: CORE-003
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:M,status:blocked,needs-human
depends_on: CORE-002,DEP-001
title: CORE-003 Persistence base, auditing and row-level security
---
**Goal:** Tenant isolation enforced by PostgreSQL, audit columns automatic.

**Acceptance criteria**
- [ ] Base entity with created/updated by/at, version (optimistic lock)
- [ ] Per-transaction `SET app.tenant_id`; RLS policy helper in Flyway
- [ ] Schema-per-service convention + Flyway per service, Testcontainers base test
- [ ] Test proves tenant A cannot read tenant B rows even with a raw SQL query

**Depends on:** CORE-002, DEP-001

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** human approval required (security / data / contract critical)
