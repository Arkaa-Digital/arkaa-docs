---
id: CORE-019
repo: arkaa-platform
lane: claude
labels: phase-0,lane:claude,type:build,size:L,status:blocked,needs-human
depends_on: CORE-010,CORE-011,CORE-013
title: CORE-019 Patient master per finalised registration screen
---
**Goal:** Registration exactly as the agreed screen, on the new stack.

**Acceptance criteria**
- [ ] patient_master, patient_relation, patient_flag, patient_document, patient_registration as per Registration Screen sheet
- [ ] Aadhaar/PAN/passport encrypted + masked + blind-index search
- [ ] Duplicate check API on mobile/name/DOB
- [ ] List API: search types, filters, cursor paging; export; import via Hub pipeline

**Depends on:** CORE-010, CORE-011, CORE-013

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** human approval required (security / data / contract critical)
