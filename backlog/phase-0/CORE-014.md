---
id: CORE-014
repo: arkaa-platform
lane: codex
labels: phase-0,lane:codex,type:build,size:M,status:blocked
depends_on: CORE-013
title: CORE-014 Document service
---
**Goal:** Prints and PDFs from tenant-editable templates.

**Acceptance criteria**
- [ ] document_template_master + generated_document
- [ ] HTML template render + PDF, QR verification endpoint

**Depends on:** CORE-013

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other agent
