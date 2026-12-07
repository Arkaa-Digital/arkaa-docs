# Story template

Every story is a markdown file in `backlog/<phase>/<ID>.md` and a GitHub issue in the repo named in `repo:`. The issue title is `<ID> <title>`; the body is everything below the front matter. Copy the block below.

```markdown
---
id: CORE-000
repo: arkaa-platform
squad: beta
labels: phase-0,squad:beta,type:build,size:M,status:blocked
depends_on: CORE-000, DOC-000
title: CORE-000 Short imperative title
---
**Goal:** One sentence: who gets what, and why it matters.

**Spec:** links to the spec, data-dictionary rows and ADRs the contributor must read (and nothing else).

**Acceptance criteria**
- [ ] Observable behaviour 1, testable (Given / When / Then is fine)
- [ ] Observable behaviour 2
- [ ] Contract, migration or doc change this story must include

**Depends on:** CORE-000, DOC-000   (or "none")

**Definition of done:** see conventions/definition-of-done.md

**Merge rule:** auto-merge after green CI + review by the other squad
```

## Field rules

| Field | Values |
|---|---|
| `id` | `<AREA>-<NNN>`: DOC, OPS, CORE, WEB, DEP, TPL, or a module code |
| `squad:` | `squad:alpha` (web, docs, operations) or `squad:beta` (Java platform); one squad per story |
| `type:` | `type:build`, `type:docs`, `type:ops`, `type:test` |
| `size:` | `size:S` (< 150 lines), `size:M` (< 400), `size:L` (must be split before build) |
| `status:` | `status:blocked` → `status:ready` → `status:in-progress` → `status:review` → closed |
| `needs-human` | A clinical, financial or security question is open in the issue; blocks promotion and merge |
| `approval:pramod` | Pramod must approve the result; blocks promotion and merge |
| `Depends on` | Story IDs; the story is promoted to `status:ready` only when all are closed |

## Writing good criteria

- One behaviour per line; each line becomes at least one test.
- Name the data-dictionary table or spec rule (`BR-...`, `TC-...`) instead of restating it.
- No open questions inside a criterion. Put them in the issue and add `needs-human`.
