# Coding conventions

Source: [guide section 12](../docs/guide/12-low-level-design-standards.md) (and 18.3 for agent rules). If this file and the guide disagree, the guide wins; fix this file in a PR. Changing a rule needs an ADR.

## Package layout (hexagonal)

Every module repo (and every Core service in arkaa-platform) has the same shape:

```
arkaa-module-<name>/
  module.yaml                  manifest (guide 8.2)
  AGENTS.md, CLAUDE.md         agent rules; CLAUDE.md only imports AGENTS.md
  spec/                        one file per feature: screens, fields, rules, acceptance criteria
  contracts/openapi.yaml       HTTP API, versioned
  contracts/asyncapi.yaml      events produced and consumed
  <name>-api/                  public interfaces + DTOs other modules may use
  <name>-core/src/main/java/com/arkaa/<name>/
    domain/                    entities, value objects, domain services, domain events (no Spring)
    application/               use cases, ports (in/out), transactions
    adapter/in/web/            REST controllers
    adapter/in/event/          event listeners
    adapter/out/persistence/   JPA repositories, SQL queries
    adapter/out/client/        calls to other modules via their -api
  <name>-core/src/main/resources/db/migration/   Flyway, this module's schema only
  <name>-boot/                 runnable service
  <name>-ui/                   Angular Native Federation remote
  seed/                        masters, templates, Hub workflows, roles
```

Layer rules (enforced by ArchUnit and Spring Modulith verify; the build fails on a breach):

- `domain` imports only the JDK and the shared kernel. No Spring, JPA or Jackson annotations.
- `application` imports `domain`. `adapter` imports `application`.
- Nothing imports another module except through its `-api` artifact. No reads of another module's schema.

## Naming

| Thing | Rule | Example |
|---|---|---|
| Java package | `com.arkaa.<module>.<layer>` | `com.arkaa.pharmacy.application` |
| Maven artifacts | `<module>-api`, `<module>-core`, `<module>-boot` | `pharmacy-api` |
| Use case | verb + noun, one public method | `FinaliseInvoice` |
| Port | `...Port` in `application.port.in` / `.out` | `LoadInvoicePort` |
| REST path segment | plural kebab-case | `/dispensations` |
| Error code | `<MODULE>-<SUBJECT>-<PROBLEM>` upper case | `PHR-STOCK-INSUFFICIENT` |
| Event type | `<module>.<entity>.<past-tense-verb>.v<n>`, lower case | `lab.result.verified.v1` |
| DB schema | `<name>service` | `configurationservice` |
| DB table | snake_case; masters end `_master`, link tables `_map` | `authservice.role_master` |
| Git branch | `story/<ID>-<short-slug>` | `story/CORE-001-maven-skeleton` |
| PR title | `<ID> <title>` | `CORE-001 Maven multi-module skeleton and CI` |

Table and column names come from the data dictionary (`docs/data-dictionary/csv/tables.csv`, `fields.csv`). Do not invent names that are already defined there.

## API

- REST + JSON. Path: `/api/<module>/v<n>/<resources>/{id}`, e.g. `/api/pharmacy/v1/dispensations/{id}`.
- Version in the path. A breaking change needs a new version and a deprecation window of two releases.
- Headers on every request: `Authorization`, `X-Tenant-Id` (validated against the token), `X-Facility-Id`, `traceparent`; `Idempotency-Key` on every POST.
- Errors: RFC 9457 problem details with a stable `code` (see naming).
- Lists: cursor pagination; sort and filter parameters declared in OpenAPI; maximum page size 200.
- Updates to clinical and financial records use optimistic locking: `ETag` on read, `If-Match` on write.
- State changes are commands, not field edits: `POST /invoices/{id}:finalise`, never `PATCH status`.
- Contract first: change `contracts/openapi.yaml` in the same PR, before the code. Never break a published contract.

## Events

- Type name: `<module>.<entity>.<past-tense-verb>.v<n>` (module code in lower case).
- Envelope (CloudEvents-compatible): `eventId`, `type`, `occurredAt`, `tenantId`, `facilityId`, `actorId`, `traceId`, `subject` (entity id), `data`.
- Payload: identifiers plus the facts consumers need. No full patient demographics; consumers call the owner's API for more.
- Publish through the transactional outbox, in the same transaction as the state change (ADR-007).
- Ordering per subject (Kafka key = `subject`). Consumers are idempotent by `eventId`.
- Every event is in the module's `asyncapi.yaml` and the catalogue (guide section 13, `events.csv`). Additive change keeps the version; breaking change bumps it and both versions are published during migration.

## Database

| Rule | Standard |
|---|---|
| Schema | One per service, `<name>service`; created only when the module is licensed |
| Keys | UUID v7 primary keys; human-readable numbers come from Number Series |
| Audit columns (always) | `tenant_id`, `facility_id` where applicable, `created_at`, `created_by`, `updated_at`, `updated_by`, `version` |
| Tenancy | Row-level security policy on every table using `current_setting('app.tenant_id')`, set per transaction; one cross-tenant test per new table |
| Deletes | Soft delete (`deleted_at`) for masters; transactional and clinical rows are never deleted, only cancelled or superseded |
| Money | `NUMERIC(14,2)` plus currency code; tax stored per line |
| Time | `TIMESTAMPTZ` in UTC; display in the facility time zone |
| Cross-module references | Store the id only, no foreign key across schemas; snapshot display values needed for print |
| Custom fields | `ext JSONB`, GIN index where searched |
| Status | Text with a CHECK constraint; `<entity>_status_history` table for regulated lifecycles |
| Indexes | Every foreign key and every worklist filter; EXPLAIN in the PR for new queries |
| Migrations | Flyway, forward-only, backward-compatible across one release (expand, migrate, contract). Never edit a released migration |

## Shared kernel

The only shared code, in arkaa-platform: tenant context, Money, Quantity, PatientRef, EncounterRef, PractitionerRef, error model, event envelope, outbox, audit hooks, security annotations, test fixtures. No business logic of any module. Changes are rare and go through an ADR.

## Data and secrets

- No secrets in code or config committed to git.
- No real personal data in logs, fixtures, tests or prompts; use synthetic data.
- Never guess clinical, financial or security rules: ask in the issue and label it `status:blocked` + `needs-human`.
