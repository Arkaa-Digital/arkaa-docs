# ADR-007: Events

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Transactional outbox. Packed mode: in-process delivery via Spring Modulith event registry. Distributed mode: relay to Kafka (or Redpanda)

## Options considered and rejected
Kafka mandatory everywhere

## Why
Same producer code; no broker for small sites

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
