# ADR-002: Architecture

- Status: Accepted (2026-12-04)
- Deciders: Pramod (Arkaa Digital)

## Context
See docs/guide/06-technology-decisions-adrs.md and the sections it references.

## Decision
Independently built and versioned modules; each can run as its own microservice or be packed with others in one runtime

## Options considered and rejected
Fixed 24 microservices; one big monolith

## Why
Customers need 5 to 30 modules; small sites cannot run 30 JVMs; large sites need independent scaling (section 8)

## Consequences
Changing this decision needs a new ADR that supersedes this one, raised as a pull request.
