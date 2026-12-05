# ADR-009: Identity

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Keycloak (OIDC/OAuth 2.1), realm per tenant group, MFA, SSO with hospital AD

## Options considered and rejected
Custom JWT service (v1 IAM)

## Why
Security code we should not write ourselves

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
