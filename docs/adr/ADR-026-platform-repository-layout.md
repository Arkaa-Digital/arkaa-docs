# ADR-026: Platform services stay in one repository until the first customer

- Status: Accepted (2026-12-06)
- Deciders: Pramod (Arkaa Digital)
- Deviates from: `docs/standards/02-backend-spring.md` §2 ("each service: its own repository")

## Context
The backend standard places each service in its own repository created from `arkaa-module-template`. Phase 0 services (audit, configuration, file, notification, document, gateway and others) live as separate Maven modules in `arkaa-platform`, each with its own schema, database role, Flyway location and container image.

## Decision
Keep the Phase 0 core services in `arkaa-platform` as independently built and deployed modules. New business modules (EMR, Billing, Pharmacy and later) are created as their own repositories from `arkaa-module-template`. Before the first customer go-live, review whether any core service must move to its own repository.

## Rules that still apply in full
- One schema and one database role per service; no cross-schema access.
- One image per service; a service can be removed without breaking the others.
- No compile-time dependency between service modules except shared platform libraries.
- ArchUnit tests enforce the module boundaries.

## Consequences
Faster Phase 0 delivery with one CI pipeline. The split, if needed, is a mechanical move because boundaries are already enforced.
