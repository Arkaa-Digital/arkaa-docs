# ADR-008: Sync calls between modules

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Java interface in the owner's -api artifact; in-process bean when packed, Spring HTTP interface client when remote

## Options considered and rejected
Direct REST calls written by hand

## Why
One call site, two transports

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
