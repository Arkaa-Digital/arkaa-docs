# ADR-006: Data access

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Spring Data JPA for aggregates; plain SQL (JdbcClient) for lists and reports

## Options considered and rejected
Prisma; jOOQ everywhere

## Why
Fewer libraries; SQL stays readable for reviewers and agents

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
