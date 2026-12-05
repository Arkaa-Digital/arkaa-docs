# ADR-005: Tenancy

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
tenant_id on every row + row-level security; dedicated database per tenant as an option

## Options considered and rejected
Schema per tenant

## Why
Simpler ops; isolation enforced by the database

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
