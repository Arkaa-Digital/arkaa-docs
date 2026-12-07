---
id: CORE-005
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:M,status:blocked,needs-human
depends_on: CORE-002,DEP-001
title: CORE-005 Security: Keycloak resource server and permissions
---
**Goal:** Every endpoint authenticated, tenant and data scope enforced.

**Acceptance criteria**
- [ ] JWT validation, tenant/facility claims mapped to context
- [ ] @RequiresPermission("MODULE.SCREEN.ACTION") annotation + data-scope filter
- [ ] Break-glass hook interface
- [ ] Integration tests with Keycloak Testcontainer

**Depends on:** CORE-002, DEP-001

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** human approval required (security / data / contract critical)
