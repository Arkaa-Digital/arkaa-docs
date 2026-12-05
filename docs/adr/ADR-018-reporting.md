# ADR-018: Reporting

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Read replica + SQL views + materialised views; ClickHouse only for multi-facility analytics at scale

## Options considered and rejected
ClickHouse + Airflow + Metabase in MVP

## Why
Fewer systems; same SQL skills

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
