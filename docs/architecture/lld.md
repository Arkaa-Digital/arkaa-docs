# Arkaa HMS — Low-Level Design (LLD)

Status: baseline, 7 Dec 2026. Follows `docs/standards/01–03`. Per-service details grow in each story's PR; this file holds the shared shapes every service follows.

## 1. Service template (every backend service)
Layout per guide 12.1 (binding; the platform repository follows ADR-026):
```
<service>-api/                    released interfaces + DTOs other modules may use (versioned, never broken)
<service>-core/src/main/java/com/arkaa/<service>/<feature>/
  domain/                         aggregates, value objects, events, policies (no Spring/JPA)
  application/                    use cases, ports (in/out), @Transactional services
  adapter/in/web/                 REST controllers, request/response records, mappers (ProblemDetail, `/api/v1/<resource>` per backend standard §7)
  adapter/in/event/               event listeners
  adapter/out/persistence/        repositories, SQL, entity mappers
  adapter/out/client/             calls to other modules through their -api artifact
```
Released interfaces live only in `-api` and change through the contract rules; everything under `adapter/` is internal and may change freely.
Request path: Gateway → JWT filter → TenantContext (`SET LOCAL app.tenant_id`) → controller → use case → domain → port → adapter → PostgreSQL (RLS) → outbox row in the same transaction → relay publishes after commit.

## 2. Core services (Phase 0)
| Service (schema) | Owns | Key APIs | Events out |
|---|---|---|---|
| auth (`auth_service`) | Users, roles, permissions, facility grants (with Keycloak) | `GET /me`, user and role admin | UserCreated, UserDisabled |
| organisation (`organisation_service`) | Tenant profile, facilities, departments, wards, rooms, beds | CRUD for own tenant; tenant onboarding only via platform operations | FacilityCreated, BedStatusChanged |
| configuration (`configuration_service`) | Settings, custom fields, global indicators, number series | `GET /settings/effective`, indicator and series admin, `POST /number-series/{id}/allocate` | SettingChanged |
| licence (`licence_service`) | Purchased modules, feature flags | `GET /licences/current` | LicenceChanged |
| audit (`audit_service`) | Access events (hash chain), change log | append-only internal API | — |
| file (`file_service`) | Object metadata, signed URLs (upload 5 min, download 60 s) | presign, finalise | FileStored |
| document (`document_service`) | Templates, generated documents, public QR verification (rate-limited) | render, verify | DocumentIssued |
| notification (`notification_service`) | Templates, rules, delivery log | send via provider port | NotificationSent |
| workflow (`workflow_service`) | Pipelines, processes, human tasks | define, dry run, publish (`HUB.PIPELINE.PUBLISH`) | TaskAssigned |
| gateway | Routing, token check, host allow-list, rate limit | — | — |

## 3. Shared data conventions
Every business table: `id uuid (v7)`, `tenant_id`, `facility_id` (clinical/financial), audit columns, `version`, soft delete, RLS policy `rls_<table>__tenant_isolation`. Shared reference rows use the platform tenant `00000000-0000-0000-0000-000000000001` and are written only by platform operations. Offline tables add `client_created_at`, `source_device_id`, `sync_seq`.

## 4. Session and sign-in flow (first demo slice)
1. Browser → Keycloak (code + PKCE, realm `arkaa-dev`, client `arkaa-web`).
2. Shell keeps the access token in memory only. Target per frontend standard §9: refresh through a Secure, HttpOnly, SameSite=Strict cookie. Phase 0 (owner decision on Arkaa-Digital/arkaa-web#47, option A): access, ID and refresh tokens in memory only, PKCE verifier, state and nonce in `sessionStorage` until the code exchange, and a reload signs in again silently.
3. Shell → `GET /api/v1/me` (CORE-034): tenant and user from the token; account status, facility grants and licensed modules from tenant-scoped lookups; missing data = deny.
4. Shell builds the menu from permissions + licences, loads only permitted plug-ins, shows the facility switcher.

## 5. Web plug-in template
```
src/app/core/      auth, config (/assets/config.json), http interceptors, offline, sync, errors, layout
src/app/shared/ui  design system on theme tokens (WEB-024 white + orange theme)
src/app/features/<domain>/{data-access,feature-*,ui,util}
```
Data path: component → SignalStore → repository (IndexedDB first, API refresh, outbox for writes) → generated API client.

## 6. Permission naming
`<MODULE>.<RESOURCE>.<ACTION>` with tenant/facility scope, e.g. `MDM.MASTER.VIEW`, `MDM.MASTER.EDIT`, `HUB.PIPELINE.PUBLISH`, `BILL.INVOICE.REFUND`. Settings that need a second approver are refused with `APPROVAL_REQUIRED` until the approval flow exists.

## 7. Error codes
Stable `<DOMAIN>_<REASON>` codes in ProblemDetail (`PATIENT_DUPLICATE`, `INVOICE_ALREADY_FINALISED`, `APPROVAL_REQUIRED`); the web maps codes to translated messages.
