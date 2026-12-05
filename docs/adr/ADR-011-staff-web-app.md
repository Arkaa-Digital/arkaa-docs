# ADR-011: Staff web app

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Angular 20+ with standalone components and signals; Native Federation micro-frontends, one remote per module

## Options considered and rejected
React/Vite

## Why
Opinionated structure gives consistent code across 30 modules and agents; strong forms; module UI loads only if licensed

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
