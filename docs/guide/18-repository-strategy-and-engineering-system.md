# 18. Repository strategy and the AI-agent engineering system

We use one repository per module plus four shared repositories, so each module is independently deployable and each contributor session loads only one small, self-describing repo. Cross-module changes go through versioned contracts, the same way large companies keep teams independent.

### 18.1 Repositories

| Repo                                   | Holds                                                                                            | Released as                                   |
|----------------------------------------|--------------------------------------------------------------------------------------------------|-----------------------------------------------|
| arkaa-platform                         | Shared kernel, Core services, Hub engine, AI Gateway, module SDK, Angular shell, Keycloak themes | Core release train (Maven BOM + images + npm) |
| arkaa-module-\<code\> (one per module) | Everything in 12.1                                                                               | Module version (Maven + image + npm remote)   |
| arkaa-module-template                  | Generator for new module repos                                                                   | Template                                      |
| arkaa-deploy                           | Helm charts, per-customer manifests, environment config                                          | GitOps source for Argo CD                     |
| arkaa-docs                             | This guide (exported), ADRs, backlog, research briefs, run logs                                | Markdown                                      |

Versioning: semantic versions; -api artifacts follow strict compatibility (no breaking change without a new major and a migration window); a compatibility matrix in arkaa-deploy lists which module versions run with which Core version.

### 18.2 What every repo gives an contributor

- CONTRIBUTING.md (read by every contributor) under 150 lines: what the module is, commands to build and test, layer rules, naming, definition of done, forbidden actions.

- spec/ with one file per feature: screens, fields, validations, rules, acceptance criteria. Contributors implement from spec/, never from this guide directly.

- contracts/ with OpenAPI and AsyncAPI for this module, and pinned copies of the dependencies' contracts.

- docs/decisions.md for module-level decisions; docs/context.md a 1-page summary kept current by the contributor at the end of each story.

### 18.3 Rules that keep contributor output consistent and cheap

1.  One story per session, one pull request per story. A story fits in about 400 changed lines.

2.  Tests first from the acceptance criteria; the story is done when CI is green, not when code compiles.

3.  Contributors never change contracts, migrations of released versions, CI, CONTRIBUTING.md or another repo without a story that says so.

4.  Contributors read only the files the story lists plus CONTRIBUTING.md and docs/context.md; they search, not browse.

5.  Unclear requirement → the contributor writes a question to docs/questions.md, marks the story blocked and stops. No guessing on clinical or financial rules.

6.  Every session ends by appending a 5-line entry to arkaa-docs/ops/run-log.md: story, result, PR link, time, open questions.

7.  Humans merge. An contributor may approve its own work only on documentation-only changes.

8.  The two squads are interchangeable because rules live in the repo. Assign each squad to different repos or roles on a given day so they never edit the same branch.
