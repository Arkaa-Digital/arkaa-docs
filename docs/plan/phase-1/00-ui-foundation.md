# Phase 1 feature 0 - UI foundation: standard screens, grid, forms, history

Status: complete; decisions in section 9 recommended for the owner's approval in the DOC-008 pull request. This feature is built **first** in Phase 1: every OPD, billing and pharmacy screen is built on it.

## 1. Problem statement
- **Who:** every user of Arkaa - front office, nurses, doctors, cashiers, pharmacists, administrators - and the owner demonstrating the product to hospitals.
- **What hurts today:**
  - Screens feel oversized and empty. Controls are 40 px tall, the top bar is 56 px, and there is no compact density, so a laptop shows few rows.
  - Inputs jump to a thick orange border on focus, with no smooth focus ring.
  - Grid headers scroll away with the rows, and grids have no column chooser, no text size control and no pinned actions.
  - Every list screen places add, edit, export and delete differently.
  - Nobody can see who added or changed a record.
  - Motion is ad hoc.

  The result looks unfinished next to the established products hospitals already use.
- **Outcome wanted:** a calm, dense, consistent product that behaves the same on every screen:
  - the same CRUD template, grid, drawer forms and export
  - a History tab on every record, and an audit log for administrators
  - short, functional motion
  - one standard ([standards/04-ui-design-system.md](../../standards/04-ui-design-system.md)) that every later screen must follow

## 2. Scope
**In scope**
- **Design tokens v2:** type scale, spacing, the compact and comfortable densities, radius, elevation and motion. A Preferences dialog (density, text size).
- **Kit components v2:**
  - all form controls with designed states
  - buttons
  - the drawer, dialog, confirmation, menu, popover, tooltip and toasts with Undo
  - the data grid v2
  - the CRUD page template
  - export to CSV and Excel
  - the record footer and the History tab
- **Audit read API** (record history and audit search) and audit capture in every service that has a CRUD screen today. Export and print events.
- **Audit log screen** for administrators.
- **Refit of every Phase 0 screen** to the template: Organisation, Departments, Wards and beds, Users, Roles, Settings, Masters, Number series, Security and sign-in, Patients (list, register, details, import, selector), Workflows (library, editor, runs, My tasks), the top bar, the navigation and Home.
- **The `/kit` gallery** and Playwright visual baselines at 1440, 1280, 768 and 390 px.

**Out of scope**
- Server-side storage of grid and density preferences: they are kept on the device in Phase 1.
- Saved views and shared filters.
- Inline (spreadsheet-style) editing in grids.
- Server-side export above 50,000 rows (a report service, later phase).
- Dark theme refinements beyond keeping the existing dark tokens working.
- Mobile-first redesign: 390 px stays usable, not optimised.

## 3. Description and user roles
| Role | Can do |
|---|---|
| Every signed-in user | Choose density and text size; change grid text size, columns and page size; export what their screen's export permission allows; see the History tab and record footer of records they may view |
| Administrator (`AUD.LOG.VIEW`, `AUD.LOG.EXPORT`) | Open the Audit log, filter and export it |
| Holder of a screen's `.EXPORT` permission | Export that screen's rows |

**Main flows**
1. **Add a record:** Add → drawer opens (200 ms slide) → fill → Save. On success the drawer closes, a toast "Department Cardiology added" appears, and the new row is highlighted for 2 s. On a server field error the field shows the message and focus moves to it. On a conflict a message offers Reload.
2. **Edit:** click the row → view drawer → Edit → Save. Dirty close → "Discard changes?".
3. **Deactivate:** row menu → Deactivate → confirmation naming the record → toast with Undo (8 s).
4. **Export:**
   - Export → All matching rows → Excel. A progress bar shows the rows fetched, with Cancel; at 50,000 rows the user is asked to narrow the filters.
   - Before any row is fetched, the export is registered with the audit service, which answers an export id. If that call fails, nothing is fetched or built and the user sees "Export could not start. Try again."
   - Every page request carries the export id; the serving service records the ids of the records it returned under that export (no row data). The file downloads when all rows are in.
   - If the user lacks the permission, Export is not shown.
5. **History:** view drawer → History tab → entries newest first; "Load more" past 50.
6. **Audit log:** gear → Audit log → filter by date, module, user, action or record → open an entry to see its before and after fields.

## 4. Field-level data
**Grid preferences (device storage, IndexedDB, key `grid:<screen-id>:<user-id>`)**
| Field | Type | Default | Validation |
|---|---|---|---|
| columns | ordered list of {key, visible, width px} | screen default | width 60-600; at least the identity column visible |
| sort | {key, direction asc/desc} or none | screen default | key must be a sortable column |
| pageSize | integer | 50 | 25, 50 or 100 |
| textStep | integer | 0 | -1, 0 or +1 |

**User display preferences (device storage, key `prefs:<user-id>`)**
| Field | Type | Default | Validation |
|---|---|---|---|
| density | enum | `compact` on pointer devices, `comfortable` on touch | `compact`, `comfortable` |
| textSize | enum | `default` | `small`, `default`, `large` |
| reducedMotion | enum | `system` | `system`, `on`, `off` |

**Record history entry (API response, `GET /api/v1/audit/records/{entityType}/{entityId}/history`)**
| Field | Type | Notes |
|---|---|---|
| id | uuid | audit event id |
| occurredAt | timestamp (UTC) | shown DD-MM-YYYY HH:mm in the facility time zone |
| action | enum | CREATE, UPDATE, DELETE, PRINT, EXPORT (plus DEACTIVATE / REACTIVATE as UPDATE with a status change, labelled by the client) |
| actor | {userId, displayName, type} | type USER, SYSTEM, SERVICE; displayName resolved from the user directory, "System" or "Import" otherwise |
| changes | list of {field, label, before, after, masked} | UPDATE only; `masked=true` hides both values (Aadhaar, ABHA, mobile, identity secrets) |
| source | enum | SCREEN, IMPORT, API, SYSTEM |
| reason | text, max 500 | when the action required one (reprint, reveal) |
| Paging | cursor | 50 per page, newest first |

**Audit search (`GET /api/v1/audit/events`)**
| Filter | Type | Validation |
|---|---|---|
| from, to | date | required; range up to 92 days |
| moduleCode | string(10) | optional, known module |
| actorUserId | uuid | optional |
| action | enum list | optional |
| entityType, entityId | string(60), uuid | optional |
| Paging | cursor, 50 per page | sorted by occurredAt descending |

**Export audit (`POST /api/v1/audit/exports`)**
| Field | Type | Validation |
|---|---|---|
| screenId | string(60) | required |
| moduleCode, entityType | string | required |
| scope | enum | PAGE, SELECTED, ALL_MATCHING |
| filters | json, max 4 KB | no free-text patient identifiers |
| expectedRowCount | integer | 0-50,000 (list total when the export starts) |
| format | enum | CSV, XLSX |

Called before the first row is fetched. Answers 201 with `exportId` (UUID); 403 without the screen's `.EXPORT` permission; nothing is fetched when it fails. List requests carrying `X-Export-Id` are served only if the export id belongs to the calling user and tenant, names the same entity type and is less than 15 minutes old (otherwise 403); the serving service then writes one access audit entry per page with the export id and the ids of the records returned (standard 02 §11).

## 5. Screens
Layout, sizes and states are defined in [standards/04-ui-design-system.md](../../standards/04-ui-design-system.md):
- the CRUD template: section 6
- the grid: section 5
- form controls: section 4
- export: section 7
- history: section 8

New screens:
- **Preferences** (avatar menu): density, text size, motion.
- **Audit log** (gear → Audit log): the grid of events plus a view drawer showing the before and after fields.
- **`/kit` gallery** (development and demo builds only): every kit component, every state, both densities.

## 6. Acceptance criteria
1. **Given** a 1440 x 900 screen in compact density, **when** a user opens any refitted list screen, **then**:
   - the top bar is 48 px and rows are 32 px
   - at least 18 rows are visible without scrolling
   - the header stays visible while the grid body scrolls
2. **Given** an input, **when** it receives focus, **then** the border turns primary and a 3 px soft ring fades in within 120 ms, with no layout shift and no browser outline.
3. **Given** a grid, **when** the user clicks A+ twice and reloads the page, **then** the grid shows 14 px text with 36 px rows, and the other grids are unchanged.
4. **Given** a grid, **when** the user hides a column and resizes another, **then** both are remembered for that user on that device.
5. **Given** 1,234 matching rows, **when** the user exports All matching rows as Excel, **then**:
   - the file has 1,234 data rows, in the visible columns and order
   - dates are in DD-MM-YYYY
   - Aadhaar is shown masked
   - one EXPORT audit event, written before the first row was fetched, records the screen, the filters and 1,234 expected rows
   - the serving service has recorded the ids of the 1,234 records returned under that export id
6. **Given** a user without the screen's export permission, **then** no Export control is shown, the export audit API answers 403, and a list request with an export id that is not theirs answers 403.
   - **Given** the export audit call fails, **when** the user starts an export, **then** no list request is sent, no file is built, and an error toast says the export could not start.
7. **Given** a department created by user A and renamed by user B, **when** anyone allowed to view it opens its History tab, **then** they see:
   - "Created by A"
   - "Changed by B", with Name old → new
   - the record footer showing A and B with dates
8. **Given** a patient whose mobile number was changed, **then** the History entry shows "Mobile changed" without either value.
9. **Given** an administrator with `AUD.LOG.VIEW`, **when** they filter the Audit log by user B and the last 7 days, **then** only B's events are listed, newest first, 50 per page.
10. **Given** an Add drawer with unsaved input, **when** the user presses Escape, **then** a "Discard changes?" dialog appears and Keep editing returns focus to the field.
11. **Given** a department is deactivated, **when** the user clicks Undo within 8 s, **then** it is active again, and both changes appear in History.
12. **Given** `prefers-reduced-motion: reduce`, **then** drawers and menus appear without sliding.
13. **Given** a pull request that changes a refitted screen, **then** the Playwright baselines at 1440, 1280, 768 and 390 px run in CI, and any visible difference fails until approved.
14. **Given** the dark theme, **then** every kit state meets WCAG 2.2 AA contrast.

## 7. Technical evaluation and architecture
- **Web (arkaa-web, `libs/ui`):**
  - Tokens stay in `libs/ui/tokens.css` (Tailwind theme variables). Density is a class on `<html>` (`arkaa-compact` or `arkaa-comfortable`) that switches the size variables, so components carry no density logic.
  - Motion tokens are CSS variables, plus one `prefers-reduced-motion` block.
  - Overlays use Angular CDK Overlay and Portal; the drawer is one component with a size input.
  - The grid stays one component (`libs/ui/table`). The header becomes sticky inside its own scroll container; the CDK virtual scroll viewport is used above 100 rows; column state comes from a small store persisted to IndexedDB.
  - Export moves to a Web Worker that pages the existing list port, reusing `table/export.ts` for CSV and XLSX.
  - No new component library (frontend standard §11).
- **Ports:**
  - The `RecordHistoryApi` port has an HTTP adapter and an in-memory adapter, so screens can ship before CORE-047.
  - The `AuditLogApi` port does the same for the Audit log screen.
  - The `ExportAuditApi` port is called before each export starts and returns the export id; the worker sends it as `X-Export-Id` on every page request.
- **Platform:**
  - The audit module (`services/audit`) already holds the append-only, hash-chained `audit_service.audit_log` table and the `AuditWriteListener` / `AuditSubject` capture. Today only encounter and order use it.
  - CORE-047 adds the read side: history by record, search, the export registration endpoint and the shared `X-Export-Id` check that records the ids served under an export. Contract first in `services/audit/contracts/openapi.yaml`.
  - CORE-048 adopts capture in organisation, configuration, workflow, patient and practitioner. Auth already writes its own identity audit table; it adds a bridge that forwards those rows to the central log, so the History tab and the Audit log see one stream.
  - Masked fields are declared once per entity (`AuditSubject.maskedFields()`); values are masked when written, not when read.
  - Display names come from the CORE-042 user directory, cached for 5 minutes.
- **Permissions (new):**
  - `AUD.LOG.VIEW` and `AUD.LOG.EXPORT`
  - `.EXPORT` per screen, beside the existing VIEW code: `TEN.ORG.EXPORT`, `IAM.USER.EXPORT`, `CFG.SETTINGS.EXPORT`, `CFG.NUM.EXPORT`, `MDM.MASTER.EXPORT`, `HUB.S03.EXPORT`, `PAT.PATIENT.EXPORT`

  None of them is granted to any role by default; only the demo realm and seed grant them (DEP-018). Reading the Audit log or a record's History is itself access-audited.
- **Performance:**
  - History and search use the existing `(tenant_id, id)` index plus a new index on `(tenant_id, entity_type, entity_id, occurred_at DESC)`, on each monthly partition.
  - The search range is capped at 92 days.
  - Export paging runs in a worker at 500 rows per request.
- **Risks and alternatives:**
  - Ag-Grid or a similar commercial grid was rejected: licence cost, a second design system, and frontend §11.
  - History per service (each service storing its own history) was rejected: the Audit log screen would need fan-out across services.
  - Refitting every screen at once is the main risk, so the refit is split by area (admin and patients/workflows), and the template ships first with the gallery and baselines for the owner to approve the look before the refit starts.

## 8. Stories
| ID | Repo | Title | Size | Squad | Depends on |
|---|---|---|---|---|---|
| DOC-008 | arkaa-docs | UI design system standard v2 and this feature specification | S | alpha | - |
| WEB-032 | arkaa-web | Design tokens v2, density and text size preferences, `/kit` gallery and visual baselines | M | alpha | DOC-008 |
| WEB-033 | arkaa-web | Form controls v2: inputs, select, date, checkbox, radio, switch, buttons, field layout | L | alpha | WEB-032 |
| WEB-034 | arkaa-web | Overlays and feedback: drawer, dialog, confirmation, menu, tooltip, toasts with Undo, motion | M | alpha | WEB-032 |
| WEB-035 | arkaa-web | Data grid v2: sticky header, pinned columns, resize, column chooser, text size, selection, virtual scroll | L | alpha | WEB-033 |
| WEB-036 | arkaa-web | CRUD page template, export (CSV, Excel, all matching), record footer and History tab | M | alpha | WEB-034, WEB-035 |
| CORE-047 | arkaa-platform | Audit read API: record history, audit search, export events | L | beta | DOC-008 |
| CORE-048 | arkaa-platform | Audit capture in organisation, configuration, workflow, patient, practitioner and identity | L | beta | DOC-008 |
| DEP-018 | arkaa-deploy | Demo grants for audit and export permissions | S | alpha | CORE-047 |
| WEB-037 | arkaa-web | History tab, record footer and Audit log screen on the live audit service | M | alpha | WEB-036, CORE-047 |
| WEB-038 | arkaa-web | Refit administration screens to the CRUD template | L | alpha | WEB-036 |
| WEB-039 | arkaa-web | Refit Patients, Workflows, top bar, navigation and Home | L | alpha | WEB-036 |

Build order: DOC-008 → WEB-032 (owner checks the `/kit` screenshots) → WEB-033, WEB-034, CORE-047 and CORE-048 in parallel → WEB-035 → WEB-036 → WEB-037, WEB-038, WEB-039 and DEP-018. The OPD, billing and pharmacy screen stories (OPD-102, OPD-103, BILL-103, PHM-103) depend on WEB-036.

## 9. Decisions (recommended; the owner confirms by merging DOC-008)
1. **Default density:** Compact on desktop and laptop, Comfortable on touch. *Recommended: yes*, as SAP Fiori recommends for mouse and keyboard use.
2. **Body text 13 px** (grid 13 px, labels 12 px, page title 18 px). *Recommended: yes*. Users who need larger text pick Large in Preferences.
3. **Preferences on the device only in Phase 1.** *Recommended: yes*. Server sync comes with the user profile service later.
4. **Export limit 50,000 rows in the browser.** *Recommended: yes*. Larger exports wait for the report service. This deviates from backend standard 02 §5 (async job above 2 s): the browser pages the list API in a worker, with progress and Cancel, and every page is audited under the export id.
5. **Masters are deactivated, not deleted.** Hard delete is only for drafts that were never used. *Recommended: yes*, so history and references stay intact.
6. **Undo window 8 s** for reversible actions. *Recommended: yes*.
