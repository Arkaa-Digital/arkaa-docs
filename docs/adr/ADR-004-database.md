# ADR-004: Database

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
PostgreSQL 17+; one database, one schema per service named \<name\>service (authservice, configurationservice ...); Flyway migrations; JSONB for tenant-defined fields

## Options considered and rejected
MySQL; schema per tenant

## Why
One migration run per module, not per tenant; JSONB + GIN covers custom fields

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
