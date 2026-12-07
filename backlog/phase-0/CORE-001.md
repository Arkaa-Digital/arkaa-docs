---
id: CORE-001
repo: arkaa-platform
squad: alpha
labels: phase-0,squad:alpha,type:build,size:M,status:blocked
depends_on: DOC-002
title: CORE-001 Maven multi-module skeleton and CI
---
**Goal:** Repo builds green from day one with the quality gates every later story relies on.

**Acceptance criteria**
- [ ] Java 25, Spring Boot 4 parent, arkaa-bom module
- [ ] Modules: shared-kernel, platform-starter, services/* placeholders, apps/compact
- [ ] Spotless, Checkstyle, ArchUnit, JaCoCo (80% on domain), OWASP check wired
- [ ] GitHub Actions: build + test on PR, cache Maven, publish test report
- [ ] `./mvnw verify` passes locally and in CI

**Depends on:** DOC-002

**Definition of done:** CI green; tests written first from the criteria above; docs/context.md updated; PR links this issue; no change outside this repo.

**Merge rule:** auto-merge after green CI + review by the other squad
