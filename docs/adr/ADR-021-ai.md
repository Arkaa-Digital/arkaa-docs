# ADR-021: AI

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
AI Gateway service, model-agnostic; models hosted in an Indian region or on-premise; every output grounded to source records and signed by a clinician

## Options considered and rejected
Direct model calls from modules

## Why
Residency, cost control, one place for safety checks

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
