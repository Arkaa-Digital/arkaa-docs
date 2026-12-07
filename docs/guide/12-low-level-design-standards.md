# 12. Low-level design standards

Every module repo looks the same inside, so a developer or an contributor who knows one module can work in any other. The module template enforces this layout; ArchUnit tests fail the build if a layer rule is broken.

### 12.1 Repository and package layout

arkaa-module-pharmacy/  
module.yaml \# manifest (section 8.2)  
CONTRIBUTING.md \# contributor rules (section 18)  
spec/ \# screens, fields, rules, acceptance criteria  
contracts/  
openapi.yaml \# HTTP API, versioned  
asyncapi.yaml \# events produced and consumed  
pharmacy-api/ \# public: interfaces + DTOs other modules may use  
pharmacy-core/  
src/main/java/com/arkaa/pharmacy/  
domain/ \# entities, value objects, domain services, domain events (no Spring)  
application/ \# use cases, ports (in/out), transactions  
adapter/in/web/ \# REST controllers  
adapter/in/event/ \# event listeners  
adapter/out/persistence/# JPA repositories, SQL queries  
adapter/out/client/ \# calls to other modules via their -api  
src/main/resources/db/migration/ \# Flyway, pharmacy schema only  
pharmacy-boot/ \# runnable service  
pharmacy-ui/ \# Angular Native Federation remote  
seed/ \# masters, templates, Hub workflows, roles

Layer rules: domain imports nothing outside the JDK and our shared kernel types; application imports domain; adapters import application; nothing imports another module except through its -api artifact.

### 12.2 API standards

- REST, JSON, resource names in plural kebab-case: /api/pharmacy/v1/dispensations/{id}.

- Version in the path; breaking changes need a new version and a deprecation window of two releases.

- Every request carries Authorization, X-Tenant-Id (validated against the token), X-Facility-Id, Idempotency-Key on POST, traceparent.

- Errors as RFC 9457 problem details with a stable code (for example PHR-STOCK-INSUFFICIENT).

- Lists: cursor pagination, sort and filter parameters declared in OpenAPI; maximum page size 200.

- Optimistic locking with ETag / If-Match on updates to clinical and financial records.

- State changes are commands, not field edits: POST /invoices/{id}:finalise, not PATCH status.

### 12.3 Event standards

- Name: \<module\>.\<entity\>.\<past-tense-verb\>.v\<n\> where the module part is the module code in lower case, for example lab.result.verified.v1.

- Envelope: eventId, type, occurredAt, tenantId, facilityId, actorId, traceId, subject (entity id), data. CloudEvents-compatible.

- Payload: identifiers plus the facts consumers need; no full patient demographics. Consumers that need more call the owner's API.

- Ordering per subject id (Kafka key = subject); consumers are idempotent by eventId.

- Every event is listed in the module's asyncapi.yaml and in the catalogue in section 13; additive changes keep the version, breaking ones bump it and both are published during migration.

### 12.4 Database conventions

| Rule                        | Standard                                                                                                                                                                                                                                                                                        |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Schema                      | One per service, named \<name\>service (authservice, configurationservice, billingservice); tables in meaningful snake_case, masters end in \_master, link tables in \_map (e.g. authservice.role_master). Created only when the module is licensed. Full list in the Data Dictionary workbook. |
| Keys                        | UUID v7 primary keys (time-ordered); human numbers come from Number Series                                                                                                                                                                                                                      |
| Mandatory columns           | tenant_id, facility_id where applicable, created_at, created_by, updated_at, updated_by, version (optimistic lock)                                                                                                                                                                              |
| Tenancy                     | Row-level security policy on every table using current_setting('app.tenant_id'), set per transaction                                                                                                                                                                                            |
| Deletes                     | Soft delete (deleted_at) for masters; transactional and clinical rows are never deleted, only cancelled or superseded                                                                                                                                                                           |
| Money                       | NUMERIC(14,2) with currency code; tax stored per line                                                                                                                                                                                                                                           |
| Time                        | TIMESTAMPTZ in UTC; display in facility time zone                                                                                                                                                                                                                                               |
| References to other modules | Store the id only, no foreign key across schemas; snapshot the display values needed for print                                                                                                                                                                                                  |
| Custom fields               | ext JSONB with a GIN index where searched                                                                                                                                                                                                                                                       |
| Status                      | Text with a CHECK constraint, plus a \<entity\>\_status_history table for regulated lifecycles                                                                                                                                                                                                  |
| Indexes                     | Every foreign key and every worklist filter indexed; reviewed with EXPLAIN in the PR for new queries                                                                                                                                                                                            |
| Migrations                  | Flyway, forward-only, backward-compatible across one release (expand, migrate, contract)                                                                                                                                                                                                        |

### 12.5 Shared kernel (the only shared code)

A small library in arkaa-platform that every module uses: tenant context, Money, Quantity, PatientRef, EncounterRef, PractitionerRef, error model, event envelope, outbox, audit hooks, security annotations, test fixtures. It contains no business logic of any module. Changes to it are rare and go through an ADR.
