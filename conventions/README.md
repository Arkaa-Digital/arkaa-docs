# Conventions

The shared rulebook for every person and scheduled session working on Arkaa. Every Arkaa repo follows these files.

| File | Use it for |
|---|---|
| [coding.md](coding.md) | Package layout, naming, API, event and database rules (guide section 12) |
| [story-template.md](story-template.md) | How to write a backlog story / GitHub issue |
| [pull-request-template.md](pull-request-template.md) | PR body with checklist; copied to `.github/pull_request_template.md` in every repo |
| [definition-of-done.md](definition-of-done.md) | When a story counts as done |
| [CONTRIBUTING.template.md](CONTRIBUTING.template.md) | The CONTRIBUTING.md every repo gets at bootstrap |

## Keeping copies in sync

`CONTRIBUTING.template.md` is the master copy of CONTRIBUTING.md, and `pull-request-template.md` the master copy of the PR template. Change the master here first, in a story that says so, then copy it into each repo (arkaa-docs, arkaa-platform, arkaa-web, arkaa-deploy, arkaa-module-template and every module repo) in a story per repo.

`scripts/check-conventions.sh` fails if this repo's `CONTRIBUTING.md` or `.github/pull_request_template.md` drifts from the master copy.
