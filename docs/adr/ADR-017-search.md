# ADR-017: Search

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
PostgreSQL full-text + pg_trgm for patient and master search

## Options considered and rejected
Elasticsearch in MVP

## Why
Enough for millions of patients; OpenSearch added only when measured

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
