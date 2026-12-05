# ADR-023: Build and delivery

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Maven, GitHub Actions, container images, Helm charts, Argo CD (GitOps)

## Options considered and rejected
kubectl apply from CI

## Why
Every environment declared in Git; rollbacks are reverts

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
