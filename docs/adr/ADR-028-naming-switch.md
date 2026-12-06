# ADR-028: Adopt the binding engineering standards, including naming, from 2026-12-06

- Status: Accepted (2026-12-06)
- Deciders: Pramod (Arkaa Digital)

## Decision
`docs/standards/00`–`03` are binding for all repositories. Because nothing is in production, existing work is aligned now rather than grandfathered:

| Area | Before | Now |
|---|---|---|
| Branches | `story/<ID>-<slug>` | `feature/<ID>-<slug>`, `fix/<ID>-<slug>` |
| Commits / squash titles | `<ID> <title>` | Conventional Commits: `feat(<scope>): <ID> <summary>` |
| Schemas | `<name>service` | `<name>_service` |
| Migrations | `V001__x.sql` | `V<yyyyMMddHHmm>__<verb>_<object>.sql` |
| Coverage gate | 70% | 80% on domain/application code |
| Mandatory columns | audit columns | full set in database standard §4, incl. `deleted_by`, `facility_id`, sync columns on offline tables |

## Transition
One alignment story per repository renames schemas and migrations (fresh baseline, since no environment holds data), updates CI gates and fixes violations. Until an alignment story merges, reviews apply the standards to new code and do not block on legacy names in untouched files.
