---
id: CORE-013
repo: arkaa-platform
squad: beta
labels: phase-0,squad:beta,type:build,size:S,status:blocked
depends_on: CORE-003
title: CORE-013 File service
---
**Goal:** Uploads go to object storage, never base64 in the database.

**Acceptance criteria**
- [ ] file_store metadata, MinIO/S3 adapter, signed URLs 15 min
- [ ] MIME allow-list and size limits per owner module

**Depends on:** CORE-003

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
