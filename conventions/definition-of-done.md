# Definition of done

A story is done when every line below is true. "It compiles" is not done. Source: [delivery plan](../docs/plan/delivery-plan.md) (quality gates, definition of done) and guide 18.3.

## Every story

1. Tests written first from the acceptance criteria; every criterion is demonstrated by at least one test.
2. CI green on the pull request: all quality gates that apply to the repo (build, unit, integration, architecture, contracts, security, tenancy, migrations, UI). A repo without CI yet runs its local checks and says so in the PR.
3. One issue, one branch `story/<ID>-<slug>`, one PR titled `<ID> <title>` using the [PR template](pull-request-template.md), with `Closes #n`.
4. Demo steps for Pramod in the PR (2-5 steps a human can follow).
5. Diff under ~400 changed lines, generated files excluded; otherwise split and say so in the issue.
6. No change outside this repo, and no change to CI config, CONTRIBUTING.md, released migrations or published contracts unless the issue says so.
7. Code follows [coding conventions](coding.md); spec and data dictionary updated in arkaa-docs if anything changed.
8. docs/context.md updated (max one page: what exists now, what is next).
9. 5-line entry in arkaa-docs/ops/run-log.md: date, story, PR, result, open questions.
10. Reviewed by the other squad, and by Pramod when the issue carries `needs-human`.
11. Merged to main and deployed to dev automatically (once deploy exists).

## Quality gates (automated, from the delivery plan)

| Gate | Fails when |
|---|---|
| Build (mvn verify / pnpm build) | Any compile or lint error |
| Unit tests | Failing test, or domain + application coverage on new code below 80% |
| Integration tests (Testcontainers) | Any failure |
| Architecture (ArchUnit, Modulith) | Layer rule breach, cross-schema access, non -api dependency |
| Contracts (OpenAPI/AsyncAPI diff) | Unversioned breaking change |
| Security (dependency, secret, SAST scans) | High or critical finding |
| Tenancy | Missing or failing cross-tenant test for a new table |
| Migrations (Flyway validate) | Edit of an applied migration |
| UI (Playwright smoke, axe) | Failure or WCAG AA violation |

## Not done, and what to do instead

- Clinical, financial or security rule unclear: write the question in the issue, label `status:blocked` + `needs-human`, stop.
- Two red CI runs with the same cause: paste the error in the issue, label `status:blocked`, stop.
- Documentation-only PRs may be approved by the authoring squad (guide 18.3 rule 7); all others need the other squad.
