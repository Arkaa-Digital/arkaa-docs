# Architecture Decision Records

| ADR | Area | Decision |
|---|---|---|
| [001](ADR-001-backend-language.md) | Backend language | Java 25 LTS, Spring Boot 4 |
| [002](ADR-002-architecture.md) | Architecture | Independently built and versioned modules; each can run as its own microservice or be pack |
| [003](ADR-003-module-boundaries-in-code.md) | Module boundaries in code | Spring Modulith verification + ArchUnit tests in every repo |
| [004](ADR-004-database.md) | Database | PostgreSQL 17+; one database, one schema per service named \<name\>service (authservice, c |
| [005](ADR-005-tenancy.md) | Tenancy | tenant_id on every row + row-level security; dedicated database per tenant as an option |
| [006](ADR-006-data-access.md) | Data access | Spring Data JPA for aggregates; plain SQL (JdbcClient) for lists and reports |
| [007](ADR-007-events.md) | Events | Transactional outbox. Packed mode: in-process delivery via Spring Modulith event registry. |
| [008](ADR-008-sync-calls-between-modules.md) | Sync calls between modules | Java interface in the owner's -api artifact; in-process bean when packed, Spring HTTP inte |
| [009](ADR-009-identity.md) | Identity | Keycloak (OIDC/OAuth 2.1), realm per tenant group, MFA, SSO with hospital AD |
| [010](ADR-010-api-gateway.md) | API gateway | Spring Cloud Gateway |
| [011](ADR-011-staff-web-app.md) | Staff web app | Angular 20+ with standalone components and signals; Native Federation micro-frontends, one |
| [012](ADR-012-patient-portal-marketing.md) | Patient portal, marketing | Next.js |
| [013](ADR-013-mobile.md) | Mobile | PWA first; native app only when a use case needs device features |
| [014](ADR-014-ui-kit.md) | UI kit | Arkaa design system on Angular CDK + PrimeNG, Tailwind tokens |
| [015](ADR-015-workflow-and-integration.md) | Workflow and integration | Arkaa Hub: own JSON/YAML DSL, steps executed by a Java engine with state in PostgreSQL; ex |
| [016](ADR-016-cache-locks-rate-limits.md) | Cache, locks, rate limits | Valkey (Redis-compatible) |
| [017](ADR-017-search.md) | Search | PostgreSQL full-text + pg_trgm for patient and master search |
| [018](ADR-018-reporting.md) | Reporting | Read replica + SQL views + materialised views; ClickHouse only for multi-facility analytic |
| [019](ADR-019-files-and-documents.md) | Files and documents | S3-compatible storage (MinIO on-premise); PDFs from HTML templates via a document service |
| [020](ADR-020-interop.md) | Interop | HAPI FHIR for ABDM and NHCX bundles; HL7 v2 and ASTM for lab analysers; DICOM via an exter |
| [021](ADR-021-ai.md) | AI | AI Gateway service, model-agnostic; models hosted in an Indian region or on-premise; every |
| [022](ADR-022-observability.md) | Observability | OpenTelemetry → Prometheus, Loki, Tempo, Grafana |
| [023](ADR-023-build-and-delivery.md) | Build and delivery | Maven, GitHub Actions, container images, Helm charts, Argo CD (GitOps) |
| [024](ADR-024-code-quality.md) | Code quality | Spotless, Checkstyle, SpotBugs, ArchUnit, JaCoCo, OWASP dependency check, Trivy image scan |
| [025](ADR-025-node-runtime.md) | Node.js runtime | Node.js 24 LTS with pnpm via corepack |
| [029](ADR-029-branded-sign-in.md) | Sign-in pages | Bundled login server with an Arkaa theme on every page; SSO per tenant; documented security defaults |

Template for new ADRs: [TEMPLATE.md](TEMPLATE.md)
