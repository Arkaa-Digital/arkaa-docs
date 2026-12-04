---
id: CORE-002
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:M,status:blocked
depends_on: CORE-001
title: CORE-002 Shared kernel types
---
**Goal:** Common types so modules never redefine basics.

**Acceptance criteria**
- [ ] TenantContext, FacilityContext, UUID v7 generator
- [ ] Money (NUMERIC 14,2 + currency), Quantity, PatientRef, EncounterRef, PractitionerRef
- [ ] Error model as RFC 9457 problem details with stable codes
- [ ] Unit tests >= 90% on kernel

**Depends on:** CORE-001

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
