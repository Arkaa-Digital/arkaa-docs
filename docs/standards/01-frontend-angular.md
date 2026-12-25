# Arkaa HMS — Frontend Architecture Standard (Angular)

Status: **MANDATORY** for `arkaa-web` and every frontend module. Read `00-engineering-principles.md` first.

Goal: a heavy, data-dense clinical UI that never lags, works offline on a hospital intranet, and is structurally impossible to tangle.

---

## 1. Platform baseline

- **Angular, current supported major**, standalone APIs only. **No NgModules** in new code.
- **TypeScript `strict: true`**, plus `noImplicitOverride`, `noPropertyAccessFromIndexSignature`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`. Angular `strictTemplates: true`.
- **Signals-first reactivity.** RxJS only for streams that are genuinely streams (HTTP, websockets/SSE, debounced input, sync events).
- **Zoneless change detection** (`provideZonelessChangeDetection()`); every component `ChangeDetectionStrategy.OnPush`.
- **New control flow only**: `@if`, `@for` (with `track`), `@switch`, `@defer`. No `*ngIf`/`*ngFor`.
- **`inject()`** for DI; no constructor-parameter injection in new code.
- Package manager pinned (pnpm), Node LTS pinned in `.nvmrc`.
- No `any`. No `// @ts-ignore`. `unknown` + type guards instead.

## 2. Workspace layout (domain-driven, layered)

```
arkaa-web/
  src/app/
    core/                      # singletons, loaded once at bootstrap
      auth/  config/  http/  offline/  sync/  telemetry/  errors/  layout/  i18n/
    shared/                    # domain-agnostic, reusable, NO business logic
      ui/                      # design-system components (buttons, grid, dialogs)
      util/                    # pure functions, pipes, validators
      models/                  # cross-cutting types (Page<T>, ProblemDetail, AuditInfo)
    features/
      patient/
        data-access/           # API clients, store, offline repository, mappers
        feature-registration/  # routed smart (container) components
        feature-search/
        ui/                    # presentational components for this domain
        util/                  # domain-specific pure helpers
        patient.routes.ts
      emr/  billing/  pharmacy/  …
    app.config.ts  app.routes.ts
```

### 2.1 Dependency rules (enforced by ESLint boundaries — build fails)

| From \ May import → | core | shared | feature-* | data-access | ui | util |
|---|---|---|---|---|---|---|
| **feature-*** | ✅ | ✅ | ❌ (other features) | ✅ own domain | ✅ own domain | ✅ |
| **data-access** | ✅ | ✅ | ❌ | ❌ other domains | ❌ | ✅ |
| **ui** | ❌ | ✅ | ❌ | ❌ | ✅ own domain | ✅ |
| **util** | ❌ | ✅ util only | ❌ | ❌ | ❌ | ✅ |
| **shared** | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ |

- A feature **MUST NOT** import another feature. Cross-domain needs go through a published `data-access` facade (e.g. `patient/data-access` exports `PatientLookupFacade`) or through routing.
- Each library folder exposes a single `index.ts` public API. Deep imports into another folder's internals are forbidden.
- Circular dependencies fail the build (`madge --circular` or ESLint `import/no-cycle`).

## 3. Component rules

### 3.1 Smart vs presentational
- **Container (smart)** components live in `feature-*`: they inject facades/stores, handle routing, and pass data down. Minimal template logic.
- **Presentational** components live in `ui/`: inputs via `input()` / `input.required()`, outputs via `output()`, **no injected services** (except pure formatting helpers), no HTTP, no store.
- Two-way binding only via `model()` for genuine form-like controls.

### 3.2 Template rules (performance-critical)
- **No method calls in templates** except signal reads. Derive with `computed()` or a **pure** pipe.
- Every `@for` **MUST** have a stable `track` (the entity `id`, never `$index` for entity lists).
- No `async` pipe chains three levels deep; convert to signals with `toSignal()` at the container.
- Use `@defer (on viewport | on idle | on interaction)` for below-the-fold panels, charts, history tabs, attachments.
- Images: `NgOptimizedImage` with explicit width/height.
- No direct DOM access. If unavoidable, `Renderer2` inside a directive, and only `afterNextRender` for measurement.

### 3.3 Component size limits
- Component class ≤ 200 lines; template ≤ 150 lines. Exceed → split.
- One component per file. File naming: `kebab-case.component.ts`, selector prefix `ark-`.
- Styles: component-scoped SCSS using design tokens only (no hard-coded colours, spacing, font sizes).

## 4. State management

There are exactly **four kinds of state**. Each has one home. Mixing them is a review failure.

| Kind | Example | Home |
|---|---|---|
| **Server/entity state** | patient, encounter, bill | Feature store (NgRx **SignalStore**) backed by the offline repository |
| **UI state** | selected tab, open drawer, grid sort | Component `signal()` or a component-level SignalStore |
| **Form state** | registration form | Typed Reactive Forms (`FormGroup<T>`), owned by the container |
| **Session/app state** | user, tenant, facility, permissions, online status, config | `core/` singleton signal services |
| **URL state** | search filters, page, selected patient id | Router (query/path params) — always deep-linkable |

Rules:
- **One SignalStore per feature domain**, provided at the feature route (`providers: [PatientStore]`), not root, so it is destroyed when the user leaves the domain.
- Stores expose **read-only signals** and **intent methods** (`loadPatient(id)`, `saveVitals(cmd)`). Components never mutate store state directly.
- Entities are held **normalised** (`withEntities()`), keyed by `id`. No duplicated copies of the same entity across stores.
- Derived data via `computed()` inside the store, memoised.
- Side effects via `rxMethod()` with explicit cancellation strategy: `switchMap` for reads/search, `concatMap` for ordered writes, `exhaustMap` for submit buttons.
- **No global "app store" mega-object.** No `BehaviorSubject` services as ad-hoc stores in new code.
- Store state is immutable; updates via `patchState` with new objects/arrays only.

## 5. Data access layer

Every domain has the same three-part `data-access`:

```
data-access/
  patient.api.ts          # HTTP only. Returns DTOs. No caching, no state.
  patient.repository.ts   # Offline-aware: reads IndexedDB first, refreshes from API, writes via Outbox
  patient.mapper.ts       # DTO <-> view model (dates, money, codes)
  patient.store.ts        # SignalStore, talks ONLY to the repository
  patient.facade.ts       # (optional) public API for other domains
  index.ts
```

- Components → Store → Repository → (API | IndexedDB | Outbox). Never skip a layer.
- DTO types are **generated from the backend OpenAPI** (e.g. `openapi-generator` / `ng-openapi-gen`) into `shared/api-contracts`. Hand-written DTOs are forbidden.
- Dates arrive as ISO strings and are converted in the mapper; the view model never holds raw strings for dates.
- Money arrives as **string decimals**; use a decimal library (e.g. `decimal.js`/`big.js`) for any client-side display arithmetic. Totals shown to users are server-computed.

### 5.1 HTTP interceptors (order matters, all in `core/http`)
1. `correlationIdInterceptor` — adds `X-Correlation-Id`.
2. `authInterceptor` — attaches the in-memory access token; on 401 performs **one** single-flight refresh, queues concurrent requests, retries once.
3. `idempotencyInterceptor` — adds `Idempotency-Key` to every non-GET (reuses the key stored in the outbox entry on retry).
4. `offlineInterceptor` — short-circuits when known offline; routes writes to the outbox.
5. `errorInterceptor` — maps RFC 9457 `ProblemDetail` to typed `AppError`; never shows raw server text containing stack traces.
6. `loadingInterceptor` — global progress only for requests > 300 ms (avoid flicker).

Timeouts: every request has an explicit timeout (default 15 s, search 8 s, uploads per-size). Retries only on idempotent requests and network errors, with exponential backoff + jitter, max 3.

## 6. Performance — "the UI never lags"

### 6.1 Budgets (CI-enforced in `angular.json` + Lighthouse CI on the intranet profile)
| Metric | Budget |
|---|---|
| Initial JS (compressed) | ≤ 300 KB |
| Any lazy chunk | ≤ 150 KB |
| Component style | ≤ 6 KB |
| LCP on reference hospital PC | ≤ 2.0 s (cold), ≤ 1.0 s (warm, SW cache) |
| INP (interaction to next paint) | ≤ 200 ms, target ≤ 100 ms |
| CLS | ≤ 0.05 |
| Main-thread long task | none > 50 ms during typing/scrolling |

Reference hardware: 4-core, 8 GB RAM, integrated GPU, Chrome/Edge current. Test on it, not on a developer laptop.

### 6.2 Mandatory techniques
- **Lazy-load every feature route** (`loadChildren` / `loadComponent`). Preload strategy: custom — preload only modules the user's role can access, on idle.
- **Virtual scrolling** (`@angular/cdk/scrolling`) for any list that can exceed 100 rows. Data grids use a virtualised grid component from the design system; never render 1,000 DOM rows.
- **Server-side pagination, sorting and filtering** for every list backed by the server. Keyset (cursor) pagination for large/fast-growing lists (see backend §7).
- **Debounce** search inputs (250–300 ms), `distinctUntilChanged`, cancel stale requests (`switchMap`).
- **Web Workers** for CPU-heavy work: large CSV/Excel export, client-side search over cached data, PDF generation, report aggregation, encryption of offline payloads.
- **No synchronous `localStorage` reads in hot paths.** Use IndexedDB (async).
- Charts/heavy widgets inside `@defer`. Third-party libraries imported per-function (tree-shakeable), never whole.
- Avoid layout thrash: animations only on `transform`/`opacity`.
- Memory: every subscription ends via `takeUntilDestroyed()` or `toSignal`; no manual `subscribe` without teardown. Long sessions (12-hour nursing shifts) must not grow memory — verify with a soak test.

### 6.3 Perceived performance
- Skeleton loaders, not spinners, for content areas.
- **Optimistic UI** for low-risk writes (notes draft, preferences) with rollback; **pessimistic** (wait for server) for orders, dispensing, payments, discharge.
- Stale-while-revalidate: show cached data instantly with a "last updated" indicator, refresh in background.

## 7. Offline-first & intranet architecture

### 7.1 Deployment-agnostic runtime
- **No external CDN, font, map tile, analytics or script URL at runtime.** All assets (fonts, icons, i18n files) are self-hosted in the build.
- **Runtime configuration**: `GET /assets/config.json` (served by the deployment) loaded via `provideAppInitializer` before bootstrap. Holds API base URL, identity provider URL, tenant branding, feature flags. **No environment-specific values compiled into the bundle** — one build for cloud and on-prem.
- Works over plain intranet hostnames and private CAs.

### 7.2 Service Worker
- Angular Service Worker (`@angular/service-worker`) or Workbox with:
  - App shell + all lazy chunks: **prefetch** for role-accessible modules.
  - Reference data GET endpoints (drug master, tariff, ICD lists): `freshness` with fallback.
  - Patient data endpoints: **not** cached by SW; handled by the repository + IndexedDB under app control (so it can be encrypted and purged).
- Version updates: `SwUpdate` → non-blocking "New version available — reload" banner. **Never auto-reload** during data entry.

### 7.3 Local database (IndexedDB)
- Single wrapper in `core/offline` (Dexie.js recommended). Schema versioned with explicit upgrade functions.
- Stores: `entities_<domain>`, `reference_<name>`, `outbox`, `sync_meta`, `conflicts`.
- **PHI at rest is encrypted** with AES-GCM via WebCrypto, using a non-extractable key held for the session; key is re-derived/re-issued at login and destroyed at logout.
- **Offline scope is explicit per role**: e.g. a ward nurse caches only patients admitted to her ward; a registration clerk caches today's appointments. No "download everything".
- Retention: cached PHI purged on logout, on user switch, and after a configurable max age (default 24 h).
- Quota handling: request `navigator.storage.persist()`; monitor `estimate()`; warn admin at 80%.

### 7.4 Outbox & sync engine (`core/sync`)
```
User action → Store → Repository
   → write local entity (status = PENDING)
   → append Outbox entry { id, idempotencyKey, method, url, body, entityRef, baseVersion, createdAt, attempts }
   → Sync engine drains outbox FIFO per entity, concatMap order
       online + 2xx  → mark SYNCED, replace local entity with server response (new version)
       409 conflict  → move to `conflicts`, surface to user
       4xx (validation) → mark FAILED, surface with ProblemDetail field errors
       5xx / network → backoff, keep PENDING
```
- Connectivity is determined by a **heartbeat to the API** (`/api/health/ping` every 15 s + on `online` event), not by `navigator.onLine` alone.
- Pull sync: delta endpoint per domain (`GET /api/v1/<domain>/changes?since=<cursor>`) using server cursors, never client clocks.
- Server push when online via **Server-Sent Events** (queue updates, new lab results, bed status), falling back to polling.
- Sync runs in a Web Worker or on idle; it never blocks the UI thread.
- Global UI indicator: Online / Offline / Syncing (n pending) / Attention needed (n conflicts). Pending records show a badge.

### 7.5 Conflict resolution (clinical safety rule)
- Every update sends the `version` it was based on. Server rejects mismatches with 409 + current server copy.
- **Clinical data (orders, medications, allergies, diagnoses, vitals, notes): never auto-merge, never last-write-wins.** Show side-by-side diff; user chooses keep-mine / keep-theirs / edit-and-resubmit. Resolution is audited.
- Append-only clinical facts (a new vitals reading, a new nursing note) are modelled as inserts, so they rarely conflict.
- Non-clinical preferences may use last-write-wins.

### 7.6 Actions that are online-only
Some operations **MUST** be disabled offline with a clear explanation: payment capture/refunds, insurance pre-auth, controlled-drug dispensing confirmation, discharge finalisation, anything needing a server-issued sequence number in final form. The list is maintained in `core/offline/online-only.ts` and checked by a route/action guard.

## 8. Forms (heavy clinical forms)
- **Typed Reactive Forms only.** No template-driven forms.
- Validators mirror server rules but the server is authoritative; server field errors (`ProblemDetail.errors[]`) map back onto controls.
- Large forms split into sections with `@defer`; validation runs on blur/submit, not every keystroke, for expensive validators.
- **Auto-save drafts** to IndexedDB every few seconds for long notes and assessments; restore on reopen.
- Unsaved-changes guard (`CanDeactivateFn`) on every editable route.
- Keyboard-first: logical tab order, Enter-to-next where clinically expected, shortcuts documented in a help overlay.
- Units displayed next to every numeric clinical field; out-of-range values highlighted, critical values require confirmation.

## 9. Routing, auth & permissions
- Functional guards only (`CanActivateFn`, `CanMatchFn`). Use `canMatch` so unauthorised modules are never even downloaded.
- Permissions come from the token + `/api/v1/me/permissions`, held in `core/auth` as signals. Structural directive `*arkCan="'billing.refund'"` hides UI; the server still enforces.
- **Tokens:** OIDC Authorization Code + PKCE with Keycloak. Access token in memory only; refresh via `httpOnly`, `Secure`, `SameSite=Strict` cookie. **No tokens in `localStorage`/`sessionStorage`.**
- Offline login: allowed only for a user who logged in online on this device within the configured window; unlocks the encrypted local store via a PIN-derived key; full session re-validation on reconnect.
- Idle timeout with warning (configurable per role, e.g. 15 min); screen lock rather than logout for clinical stations to preserve drafts.
- Route titles via `TitleStrategy`; patient context (name, UHID, age/sex, allergies banner) always visible on patient-scoped routes.

## 10. Error handling & observability
- Global `ErrorHandler` in `core/errors`: logs to the backend telemetry endpoint (batched, PHI-scrubbed) with correlation ID, route, app version, tenant.
- User-facing messages come from an error-code catalogue (i18n), not raw server messages.
- Web Vitals (LCP, INP, CLS) reported to the same telemetry endpoint — no third-party analytics.

## 11. Design system & accessibility
- Sizes, type scale, controls, grid, list and edit template, export, record history and motion are defined in [04-ui-design-system.md](04-ui-design-system.md), which wins where it is more specific than this section.
- One design system in `shared/ui` built on Angular CDK (and Angular Material only where themed through tokens). No second component library.
- Design tokens (CSS custom properties) for colour, spacing, typography, elevation, density. **Compact density** available for data-heavy screens.
- Light/dark and high-contrast themes.
- **WCAG 2.2 AA**: labels on every control, focus visible, colour never the only signal (critical values use icon + text + colour), live regions for async status.
- Print styles for prescriptions, bills, discharge summaries; print layouts use dedicated print components, not screen layouts.

## 12. Internationalisation
- All user-visible text externalised (Angular i18n or Transloco with lazy-loaded, self-hosted language files). RTL-safe layout (logical CSS properties).
- Dates, numbers, currency via locale-aware pipes using the facility locale from config.

## 13. Security
- Angular's built-in sanitisation only; `bypassSecurityTrust*` is forbidden except in a reviewed, single sanitiser directive.
- Strict **Content Security Policy** (no `unsafe-inline` scripts; nonce/hash where required), `Trusted Types` enabled.
- No PHI in URLs — use opaque IDs; no PHI in page titles or browser history.
- File uploads: type/size validated client-side, re-validated and virus-scanned server-side.

## 14. Testing
| Level | Tool | Rule |
|---|---|---|
| Unit (pure functions, mappers, stores) | Vitest/Jest | Every store method and mapper |
| Component | Angular Testing Library | Behaviour, not implementation |
| Offline/sync | Unit + Playwright with network throttling/offline | Every offline-scope screen: create offline → reconnect → verify sync and conflict path |
| E2E | Playwright | Critical clinical journeys per module |
| Accessibility | axe in component + E2E tests | Zero serious/critical violations |
| Performance | Lighthouse CI + soak test | Budgets in §6.1 |

## 15. Forbidden list (instant review rejection)
- NgModules in new code; `Default` change detection; `*ngIf`/`*ngFor`.
- `any`, `@ts-ignore`, non-null `!` on possibly-null API data.
- Function calls in templates; `@for` without entity `track`.
- Feature-to-feature imports; deep imports bypassing `index.ts`.
- HTTP calls from components or presentational components.
- Tokens or unencrypted PHI in browser storage.
- External runtime URLs (CDNs, Google Fonts, analytics).
- Floating-point money arithmetic.
- Auto-merge or last-write-wins on clinical data.
- `setTimeout` for change detection hacks; manual `subscribe` without teardown.
