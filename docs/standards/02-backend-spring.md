# Arkaa HMS — Backend Architecture Standard (Java / Spring Boot)

Status: **MANDATORY** for `arkaa-platform`, `arkaa-module-template` and every service. Read `00-engineering-principles.md` first.

Goal: services that are boring, correct, fast, and impossible to entangle — built on core Java fundamentals, not framework magic.

---

## 1. Platform baseline

- **Java LTS** (21 minimum; move to the newest LTS once all dependencies support it). Toolchain pinned in the build.
- **Spring Boot, current supported major**; dependency versions managed only through the Spring Boot BOM + `arkaa-platform` BOM. No ad-hoc version overrides in a service.
- **Maven** (or Gradle — pick one org-wide; do not mix). Reproducible builds; `-Werror` on compiler warnings.
- **Virtual threads enabled** (`spring.threads.virtual.enabled=true`) for request handling. No `synchronized` around blocking I/O (use `ReentrantLock`) to avoid carrier pinning.
- Packaging: one executable JAR → one OCI image per service, non-root, distroless/minimal base. The **same image** runs in cloud and on-prem.

## 2. Service topology

- **One service per bounded context**: `auth-service`, `configuration-service`, `patient-service` (HIMS registration/ADT), `emr-service`, `billing-service`, `pharmacy-service`, `notification-service`, `document-service`, `audit-service`, plus `gateway`.
- Each service: its **own repository** created from `arkaa-module-template`, own DB schema, own DB role, own OpenAPI spec, own release cycle.
- A hospital deployment = core services + purchased modules. A missing module **MUST NOT** break others: callers check capability via `configuration-service` feature registry and degrade gracefully.
- Small on-prem sites MAY run all services on one node (compose profile in `arkaa-deploy`); the code does not change.

### 2.1 Inter-service communication
| Need | Mechanism |
|---|---|
| Query another service's data now | Synchronous REST via generated client, with timeout + circuit breaker |
| React to something that happened | Domain event via **transactional outbox** → broker → consumer |
| Long business process across services (admission → billing → pharmacy) | **Saga** (orchestrated by the owning service), compensating actions, all steps idempotent |

- Broker: abstracted behind a `EventPublisher` port. Default RabbitMQ or Kafka in cloud; on single-node on-prem, a PostgreSQL-backed queue adapter is acceptable. Business code never imports broker APIs.
- **No shared database tables. No cross-schema joins. No distributed transactions (XA/2PC).**
- Synchronous call chains max depth **2** (A→B→C is the limit). Deeper = redesign with events or data replication.

## 3. Package structure (hexagonal / ports & adapters, package-by-feature)

```
com.arkaa.<service>/
  <Service>Application.java
  <feature>/                         e.g. registration, admission, invoice
    api/                             inbound adapter (web)
      PatientController.java
      dto/  RegisterPatientRequest.java, PatientResponse.java   (records)
      PatientApiMapper.java          (MapStruct)
    application/                     use cases, transactions, orchestration
      RegisterPatientUseCase.java    (interface = inbound port)
      RegisterPatientService.java    (implementation, @Transactional)
      command/  query/               (records)
      port/out/ PatientRepository.java, UhidGenerator.java, EventPublisher.java
    domain/                          pure Java — the heart
      Patient.java  PatientId.java  Gender.java  PatientRegistered.java
      PatientPolicy.java  exceptions/
    infrastructure/                  outbound adapters
      persistence/ PatientEntity.java, PatientJpaRepository.java, PatientPersistenceAdapter.java, PatientEntityMapper.java
      messaging/  client/  config/
  shared/                            service-local cross-feature (only if truly shared)
```

### 3.1 Dependency rules (ArchUnit — build fails)
- `domain` depends on **nothing** except the JDK (and tiny annotation-free libs like `jspecify`). **No Spring, no JPA, no Jackson annotations in `domain`.**
- `application` depends on `domain` and its own `port` interfaces. No web, no JPA types.
- `api` depends on `application` (use-case interfaces) only. Controllers never touch repositories or entities.
- `infrastructure` implements `application` ports; may depend on `domain`.
- Features do not import each other's `infrastructure` or `api`. Cross-feature calls go through application ports.
- No cycles between packages (`slices().should().beFreeOfCycles()`).

## 4. Core Java rules (fundamentals over magic)

### 4.1 Design
- **SOLID** is the baseline, not a slogan: one reason to change per class; depend on interfaces (ports); open for extension via strategy, not `if/else` on type.
- **Rich domain model**: invariants live in domain objects (`invoice.addLine(...)` validates), not in services. No anemic getter/setter bags in `domain`.
- **Value objects** for every meaningful primitive: `PatientId`, `Uhid`, `Money`, `Quantity(value, unit)`, `PhoneNumber`, `DateRange`. Validation in the compact constructor. No "primitive obsession".
- **Immutability by default**: `record` for DTOs, commands, queries, events, value objects. `final` fields; no setters in domain. Defensive copies (`List.copyOf`).
- **Sealed interfaces + pattern matching** for closed hierarchies (e.g. `sealed interface PaymentMode permits Cash, Card, Upi, Insurance`) with exhaustive `switch`.
- **Composition over inheritance.** Inheritance only for true is-a with sealed hierarchies; no deep base-class chains, no `BaseService<T>` god classes.
- Patterns used deliberately and named in code: Factory (aggregate creation), Strategy (pricing, tax, discount rules), Specification (eligibility), State (encounter/order lifecycle), Template Method only in platform libs, Builder only for objects with many optional params.

### 4.2 Correctness
- **Null safety**: `domain` and `application` never return `null`; use `Optional` for "may be absent" return values only (never as a field or parameter). Annotate packages with JSpecify `@NullMarked`.
- `equals`/`hashCode` consistent; entities compare by ID, value objects by value (records do this).
- Collections: return unmodifiable; never expose internal mutable state.
- **Money**: `BigDecimal` with explicit `RoundingMode` and scale via `Money` value object; `compareTo`, never `equals`, for amount comparison. No `double`.
- **Time**: `Instant` for timestamps, `LocalDate` for dates of birth/service dates, `ZoneId` from facility config. Inject a `Clock` bean; never call `Instant.now()` / `LocalDate.now()` directly (testability).
- **Exceptions**: unchecked domain exceptions with a stable error code (`PATIENT_DUPLICATE`, `INVOICE_ALREADY_FINALISED`). Never catch `Exception`/`Throwable` broadly except at the outermost boundary. Never swallow. Never use exceptions for flow control.
- **Concurrency**: no shared mutable state in singletons. Use `java.util.concurrent` types; no hand-rolled locking without review. Structured concurrency/`CompletableFuture` with explicit executors for fan-out.
- **Resources**: try-with-resources for every closeable.
- No reflection, no `static` mutable state, no service locators.

### 4.3 Spring usage
- **Constructor injection only** (single constructor, no `@Autowired`). **No field injection.**
- `@ConfigurationProperties` records with `@Validated` for config; no `@Value` sprinkled through code.
- Beans are stateless. Prototype/request scope only with justification.
- No `@Component` scanning surprises: explicit `@Configuration` for adapters.
- `spring.jpa.open-in-view=false` — **always**.
- Profiles: `cloud`, `onprem`, `local`, `test`. Profiles change **adapters and config only**, never business behaviour.

## 5. Transactions & persistence

- `@Transactional` **only** on application-service methods (use-case boundary). Never on controllers, never on repositories' callers in `api`, never on private methods.
- Queries: `@Transactional(readOnly = true)`. Commands: default propagation, explicit `rollbackFor` not needed for unchecked exceptions — do not catch them inside the transaction.
- **One aggregate per transaction** as the default. Multiple aggregates → domain events.
- **No remote calls (HTTP, broker publish) inside a DB transaction.** Write to the outbox table in the same transaction; a relay publishes after commit.
- JPA entities live only in `infrastructure/persistence`; mapped to/from domain via MapStruct. **Entities never leave infrastructure** and are never serialised to JSON.
- Optimistic locking: `@Version long version` on every aggregate root entity. Clients send the version; mismatch → `409 Conflict` with current state.
- Fetching:
  - All associations `LAZY`. No `EAGER`. No bidirectional associations unless required.
  - Prevent N+1 with fetch joins / `@EntityGraph` / DTO projections. Hibernate statistics + a test assertion on query count for list endpoints.
  - Read-heavy list screens use **DTO projections or JDBC/jOOQ queries**, not entity graphs.
  - Batch writes: `hibernate.jdbc.batch_size=50`, `order_inserts/updates=true`.
- IDs: UUIDv7 assigned in the domain (client-supplied IDs accepted for offline-created records after validation). No DB sequences for PKs.
- Soft delete via `deleted_at` + Hibernate `@SoftDelete` or `@SQLRestriction`; hard delete only through data-retention jobs.
- Schema changes **only** via Flyway migrations in the service repo (see database standard). `ddl-auto=validate` in all environments.

## 6. Multi-tenancy

- Tenant resolved from the JWT claim by a filter → `TenantContext` (scoped value / request-scoped holder, cleared in `finally`).
- Three layers of defence, all mandatory:
  1. **Application**: repository adapters always filter by `tenant_id` (Hibernate `@TenantId` discriminator or `@Filter`).
  2. **Database**: PostgreSQL **Row-Level Security** policies on every tenant table using `current_setting('app.tenant_id')`, set per transaction (`SET LOCAL`) by a connection customiser.
  3. **Tests**: every repository has a cross-tenant leakage test.
- Caches, idempotency keys, outbox events, file paths and log MDC all include tenant ID.
- Background jobs iterate tenants explicitly and set context per tenant.

## 7. REST API standard

- Base path `/api/v1/<resource>`; plural kebab-case nouns (`/api/v1/patients/{patientId}/encounters`). JSON fields `camelCase`.
- Verbs: `GET` read, `POST` create/command, `PUT` full replace (rare), `PATCH` partial (JSON Merge Patch), `DELETE` soft delete. State transitions as sub-resource commands: `POST /invoices/{id}/finalise`.
- Status codes: 200, 201 (+`Location`), 202 (async), 204, 400 (validation), 401, 403, 404, 409 (version/state conflict), 412 (If-Match failed), 422 (business rule), 429, 503.
- **Errors: RFC 9457 `ProblemDetail`** everywhere via one `@RestControllerAdvice`: `type`, `title`, `status`, `detail`, `instance`, plus `code`, `correlationId`, `errors[]` (field, code, message). Never return stack traces or SQL.
- **Pagination**:
  - Keyset/cursor for large or growing collections: `?limit=50&cursor=<opaque>` → `{ items, nextCursor }`.
  - Offset (`page`, `size`) only for small admin lists; `size` max 200.
- Filtering/sorting via whitelisted parameters only; never pass user strings into ORDER BY.
- **Delta sync endpoints** for offline domains: `GET /api/v1/<domain>/changes?since=<cursor>&limit=` returning upserts + tombstones in commit order.
- Request validation: Jakarta Bean Validation on request DTOs + domain invariants in value objects. Validate at the edge, enforce in the domain.
- **OpenAPI** generated from code (springdoc) and committed; contract diffed in CI. Breaking change = new version (`/api/v2`), old version supported for a documented window.
- Large payloads (documents, images, DICOM refs) never inline in JSON; upload via `document-service` with pre-signed URLs/streaming.
- Server push: **SSE** endpoints for live queues/results, tenant- and permission-filtered.

## 8. Idempotency (pattern used by major payment platforms)
- Every non-GET endpoint requires `Idempotency-Key`.
- Store `(tenant_id, idempotency_key, request_hash, response_status, response_body, created_at)` in the service schema; unique on `(tenant_id, idempotency_key)`.
- Same key + same hash → return stored response. Same key + different hash → `422`. Keys retained ≥ 7 days (longer than max offline window).
- Event consumers are idempotent via an `inbox`/processed-message table keyed by event ID.

## 9. Events & outbox
- Event = immutable `record`, past tense (`PatientRegistered`, `InvoiceFinalised`), with `eventId` (UUIDv7), `tenantId`, `occurredAt`, `aggregateId`, `aggregateVersion`, `schemaVersion`, payload.
- Written to `<schema>.outbox_event` in the same transaction as the state change. Relay (polling with `FOR UPDATE SKIP LOCKED`, or CDC) publishes and marks sent.
- Events carry IDs and minimal data; **no full PHI dumps** in events. Consumers fetch details through APIs if authorised.
- Event schemas versioned and documented in `arkaa-docs/events/`. Backward-compatible evolution only.

## 10. Security
- **Keycloak** (self-hosted, OIDC) as identity provider in both cloud and on-prem. Services are OAuth2 resource servers validating JWT locally (JWKS cached for offline resilience).
- Authorisation: method-level (`@PreAuthorize`) for role checks + domain policy objects for attribute checks (facility, department, treating-team relationship, break-the-glass with reason + audit).
- Service-to-service: client-credentials tokens; never forward user tokens blindly to privileged endpoints.
- Input: validate everything; parameterised queries only; no string-built SQL/JPQL.
- Secrets via environment/secret store (Vault/K8s secrets/on-prem env files with restricted permissions). Never in Git, never logged.
- Encryption: TLS in transit; DB/storage encryption at rest; field-level encryption for highly sensitive fields (e.g. national ID, HIV status) via a `FieldEncryptor` port.
- Rate limiting at gateway; account lockout and audit on auth failures.
- Dependency and container CVE scanning in CI; no critical/high CVEs shipped.

## 11. Performance & resilience
| Target (p95, reference on-prem server) | Budget |
|---|---|
| Single-entity GET | ≤ 100 ms |
| List/search GET | ≤ 300 ms |
| Command (POST/PATCH) | ≤ 400 ms |
| Report/export | async job (202 + status endpoint) if > 2 s |

- **HikariCP** sized from measurement (start: `(cores * 2) + 1` per instance; total across services below Postgres `max_connections` minus headroom). Connection timeout 3 s; leak detection on in non-prod.
- **Timeouts on everything**: HTTP clients (connect 2 s, read 5 s default), DB statement timeout (`SET statement_timeout`) 5 s default, longer only for named report queries.
- **Resilience4j**: circuit breaker + retry (idempotent calls only, exponential backoff + jitter) + bulkhead on every outbound call. Fallbacks return a clear degraded response, never fake data.
- Caching: Caffeine (local) for reference data with explicit TTL and tenant-scoped keys; Redis only when multiple instances must share cache. **Never cache PHI responses** in shared caches without encryption and tenant key. Cache invalidation via events.
- Long-running work (reports, bulk import, claims batch) → job table + scheduled workers (`@Scheduled` with ShedLock / `FOR UPDATE SKIP LOCKED` queue). Never block a request thread.
- Graceful shutdown enabled; readiness flips to DOWN before stop.

## 12. Auditing
- **Row audit** (who/when) via JPA auditing → `created_by`, `created_at`, `updated_by`, `updated_at`, `version` (see database standard).
- **Change history** for clinical and financial aggregates: Hibernate Envers or explicit `*_history` tables capturing before/after.
- **Access audit** (who viewed/printed/exported which patient record, from where, why) published as events to `audit-service`; append-only, tamper-evident (hash chain), retained per regulation.
- Audit writes cannot be disabled by configuration.

## 13. Observability
- **Structured JSON logs** (Logback + encoder) with MDC: `correlationId`, `tenantId`, `userId` (opaque), `service`, `traceId`, `spanId`. **No PHI, tokens or secrets in logs** — a log scrubber is part of `arkaa-platform`.
- Log levels: ERROR = needs human action; WARN = degraded; INFO = business milestones; DEBUG off in prod.
- **Micrometer** metrics + **OpenTelemetry** tracing (OTLP), exportable to a self-hosted stack on-prem (Prometheus/Grafana/Tempo/Loki) and to cloud equivalents.
- Actuator: `health` (liveness/readiness groups with DB and broker checks), `info`, `prometheus`; all other endpoints disabled or secured.
- RED metrics per endpoint; business metrics (registrations/hour, sync backlog, outbox lag) on dashboards with alerts.

## 14. Configuration & deployment parity
- 12-factor: all environment differences via env vars / mounted config; no rebuilds per customer.
- Cloud-specific services hidden behind ports: object storage (S3 ↔ MinIO), email/SMS (provider ↔ local SMTP/gateway), KMS (cloud KMS ↔ Vault). Business code never imports cloud SDKs.
- Feature flags and module enablement come from `configuration-service`, per tenant.
- Health of the whole site viewable from one admin page, also on a disconnected intranet.

## 15. Testing
| Level | Tool | Rule |
|---|---|---|
| Domain | JUnit 5 + AssertJ, no Spring | All invariants and state transitions; fast (< 1 s per class) |
| Application | JUnit + mocks of ports | Every use case incl. failure paths |
| Persistence | `@DataJpaTest` + **Testcontainers PostgreSQL** (never H2) | Queries, RLS, tenant leakage, migrations |
| Web | `@WebMvcTest` / MockMvc | Validation, status codes, ProblemDetail shape |
| Architecture | **ArchUnit** | Layering, naming, forbidden deps (§3.1, §16) |
| Contract | OpenAPI diff + consumer-driven contracts (Spring Cloud Contract or Pact) | Between services and with the web app |
| Integration/E2E | Testcontainers compose | Saga flows, outbox → consumer idempotency |
| Performance | Gatling/k6 | Budgets in §11 before each release |

Test naming: `methodOrBehaviour_condition_expectedResult`. Test data builders, not giant fixtures. No `Thread.sleep` — use Awaitility.

## 16. Naming conventions (Java)
| Element | Convention | Example |
|---|---|---|
| Use-case port | `<Verb><Noun>UseCase` | `AdmitPatientUseCase` |
| Use-case impl | `<Verb><Noun>Service` | `AdmitPatientService` |
| Outbound port | `<Noun>Repository` / `<Noun>Gateway` | `BedRepository`, `PaymentGateway` |
| Adapter | `<Noun><Tech>Adapter` | `BedPersistenceAdapter` |
| JPA entity | `<Noun>Entity` | `AdmissionEntity` |
| DTO | `<Action><Noun>Request` / `<Noun>Response` | `AdmitPatientRequest` |
| Event | `<Noun><PastVerb>` | `PatientAdmitted` |
| Exception | `<Reason>Exception` | `BedNotAvailableException` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_PAGE_SIZE` |
| Packages | lowercase, singular feature names | `com.arkaa.billing.invoice.domain` |

## 17. Forbidden list (instant review rejection)
- Field injection; `@Autowired` on fields; static service access.
- Entities in controllers or JSON; Spring/JPA annotations in `domain`.
- `@Transactional` on controllers; remote calls inside transactions.
- `open-in-view=true`; `EAGER` fetching; `ddl-auto` other than `validate`.
- Cross-schema SQL, shared tables, XA transactions.
- `double`/`float` for money or dosage; `Instant.now()` without `Clock`.
- `catch (Exception e) {}` or logging-and-rethrowing at every layer.
- String-concatenated SQL/JPQL; user input in ORDER BY.
- PHI, tokens or secrets in logs, exceptions, URLs or events.
- H2 or in-memory DB in tests that verify SQL behaviour.
- Cloud SDK imports outside an adapter.
