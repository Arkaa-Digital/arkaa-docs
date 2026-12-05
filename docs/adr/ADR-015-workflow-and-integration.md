# ADR-015: Workflow and integration

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Arkaa Hub: own JSON/YAML DSL, steps executed by a Java engine with state in PostgreSQL; expressions in CEL

## Options considered and rejected
Camunda/Temporal as the core

## Why
Admin-editable, no deploy, matches our OGA engine; CEL is sandboxed and cannot loop forever

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
