# Arkaa HMS — Engineering Principles (Binding)

Status: **MANDATORY**. Every repository (`arkaa-platform`, `arkaa-web`, `arkaa-module-template`, every module repo, `arkaa-deploy`) must follow this file and the three standards it points to. A change that breaks a rule here is rejected, regardless of deadline.

| Standard | File |
|---|---|
| Frontend (Angular) | `01-frontend-angular.md` |
| Backend (Java / Spring Boot) | `02-backend-spring.md` |
| Database (PostgreSQL) | `03-database-postgres.md` |

Rule words: **MUST / MUST NOT** = hard rule, build or review fails. **SHOULD** = default; deviation needs a written reason in the PR and an ADR if it is structural.

---

## 1. Product constraints that drive every decision

1. **Clinical safety first.** A wrong value shown to a doctor is worse than a slow screen. Correctness > performance > convenience.
2. **Runs anywhere, same artifact.** The same build runs in the cloud, in a hospital data centre, and on a single on-premises server on a closed intranet with **no internet**. No code path may require public internet at runtime.
3. **Works offline.** Clinical front-line screens (registration, vitals, nursing notes, orders, dispensing, billing counter) keep working when the network or server is down, and sync safely when it returns.
4. **Modular by customer.** A hospital buys core + selected modules (HIMS, EMR, Billing, Pharmacy, …). Every module is independently deployable and removable without breaking the others.
5. **Multi-tenant by default.** Every row, cache key, log line, event and file is tenant-scoped.
6. **Auditable.** Who created, changed, viewed, printed or exported patient data, and when, is always answerable.
7. **Heavy data, no lag.** Lists of 100k+ rows, long patient timelines and busy OPD queues must stay responsive on modest hospital hardware.

## 2. Architecture at a glance

```
                ┌───────────────────────────────────────────────┐
 Browser (PWA)  │ Angular app · Service Worker · IndexedDB      │
                │ Outbox (pending writes) · Sync engine         │
                └──────────────┬────────────────────────────────┘
                               │ HTTPS (REST /api/v1, SSE for push)
                ┌──────────────▼────────────────────────────────┐
                │ Gateway (routing, auth token check, rate limit)│
                └──┬──────────┬──────────┬──────────┬───────────┘
          auth-service  patient-service  emr-service  billing-service  pharmacy-service  …
                │ each service = own Spring Boot app, own DB schema, own DB role
                └───────────────┬─────────────────────────────────┘
                     PostgreSQL (one database, one schema per service)
                     Transactional outbox → event relay → other services
                     Object storage behind a port (S3 in cloud, MinIO on-prem)
                     Identity provider: Keycloak (self-hosted, works offline on-prem)
```

## 3. Non-negotiable cross-cutting rules

### 3.1 Boundaries
- A service **MUST NOT** read or write another service's schema. Cross-service data comes from that service's API or from events it publishes.
- The frontend **MUST NOT** contain business rules that the backend does not also enforce. The server is the source of truth; the client validates for UX only.
- Shared code lives in versioned libraries (`arkaa-platform`), never copy-pasted between repos.

### 3.2 Identity, tenancy, correlation
Every request carries, and every layer propagates:

| Header | Purpose |
|---|---|
| `Authorization: Bearer <jwt>` | Identity + roles. Tenant is read from the token, **never** trusted from a body field. |
| `X-Correlation-Id` | UUID created by the client per user action; logged everywhere. |
| `Idempotency-Key` | UUID on every non-GET request; server must dedupe (see backend §8). |
| `If-Match` / `version` field | Optimistic concurrency on every update. |

### 3.3 Identifiers
- All primary keys are **UUIDv7** (time-ordered). The client may generate them while offline, so records created offline keep the same ID after sync.
- Human-facing numbers (UHID/MRN, bill no., Rx no.) are separate, tenant-scoped, server-issued business keys. Offline-created records show a provisional number until synced.

### 3.4 Time, money, units
- Store and transmit time as UTC (`timestamptz` / ISO-8601 with `Z`). Convert to the facility time zone only for display.
- Money: `BigDecimal` / `numeric(19,4)` + ISO currency code. **Never** `double`/`float`/JS `number` arithmetic for money; the frontend formats, the backend computes.
- Clinical measurements always carry a unit (UCUM). Coded data uses standard code systems (ICD-10, LOINC, SNOMED CT where licensed) and SHOULD map cleanly to HL7 FHIR R4 resources.

### 3.5 Security & privacy (PHI)
- Patient data (PHI) **MUST NOT** appear in logs, URLs, query strings, error messages, analytics or browser storage in clear text.
- TLS everywhere, including inside an on-prem LAN.
- Least privilege: role + attribute checks (facility, department, care relationship) on the server for every read and write.
- Every PHI read of a full record ("chart opened") is written to the access audit log.
- Secrets come from the environment/secret store, never from the repo.

### 3.6 Failure behaviour
- No silent failure. Every error reaches the user as a clear, actionable message and reaches operations as a structured log with correlation ID.
- No silent data loss. Unsent offline writes are visible to the user (pending badge) until acknowledged by the server.
- Clinical conflicts are **never** auto-merged. The user resolves them explicitly (see frontend §7.5).

## 4. Engineering hygiene

- **Trunk-based** with short-lived branches; branch names `feature/<ticket>-<slug>`, `fix/<ticket>-<slug>`.
- **Conventional Commits** (`feat(billing): …`, `fix(emr): …`).
- **Every PR** contains: tests, migration (if schema changed), updated API contract (OpenAPI), and no lint/arch-test violations.
- **ADRs** in `arkaa-docs/adr/NNNN-title.md` for any structural decision or deviation from a SHOULD.
- **Semantic versioning** for services, libraries and the API.
- **No dead code, no commented-out code, no `TODO` without a ticket ID.**
- Dependencies: pinned versions, licence-checked (no GPL/AGPL in shipped artifacts), scanned for CVEs in CI.

## 5. Automated enforcement (CI must fail on violation)

| Area | Tool |
|---|---|
| Java layering & boundaries | ArchUnit tests in every service |
| Java style & bugs | Spotless (google-java-format), Checkstyle, Error Prone / SpotBugs |
| Angular boundaries | ESLint with module-boundary rules (`eslint-plugin-boundaries` or Nx tags) |
| TS style | ESLint (strict) + Prettier |
| Bundle size | Angular `budgets` in `angular.json` |
| DB migrations | Flyway validate + migration lint (naming, mandatory columns) |
| API contract | OpenAPI diff — breaking changes fail without a version bump |
| Security | Dependency CVE scan, secret scan, container scan |
| Quality gate | Coverage ≥ 80% on domain/application code; zero new critical issues |

## 6. Definition of Done (every story)

- [ ] Follows all four standards; no rule exceptions without ADR.
- [ ] Unit + integration tests pass; new code covered.
- [ ] Works with the server unreachable (if the screen is in the offline scope) and syncs correctly afterwards.
- [ ] Tenant isolation tested (user of tenant A cannot see tenant B).
- [ ] Audit fields populated; PHI access logged where applicable.
- [ ] Performance budget met (frontend §6, backend §11, database §9).
- [ ] Accessible (WCAG 2.2 AA) and keyboard-operable.
- [ ] OpenAPI, migrations and user-facing docs updated.
- [ ] Runs from the same artifact in cloud and in the on-prem compose profile.
