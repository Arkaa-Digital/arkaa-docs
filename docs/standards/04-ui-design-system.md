# Arkaa HMS - UI Design System Standard (v2)

Status: binding for arkaa-web and every web plug-in once merged. Refines `01-frontend-angular.md` §11; where the two differ, this file wins. Phase 1 stories that build it: [phase-1/00-ui-foundation.md](../plan/phase-1/00-ui-foundation.md).

## 0. Principles
1. **Information first.** Hospital staff work long shifts on data-heavy screens. Desktop screens default to a compact density: more rows, less chrome, nothing oversized.
2. **Quiet and consistent.** One look for every screen: the same page header, toolbar, grid, drawer and buttons everywhere. A user who learns one screen knows them all.
3. **Fast to the eye and the hand.** Every action is one click or one shortcut away. Motion is short and functional, never decorative.
4. **States are designed, not left to the browser.** Hover, focus, selected, disabled, read-only, loading, empty and error look deliberate on every control.
5. **Traceable.** Every record shows who created and last changed it. History is one click away.

Benchmarks used: IBM Carbon (data table sizes, productive motion), SAP Fiori (compact density for desktop), Atlassian (focus ring), Linear and Stripe Dashboard (calm, dense, keyboard-first admin screens). We take the measured rules, not the look.

## 1. Density and size
Two densities, chosen per user in Preferences (avatar menu). Default **Compact** on desktop and laptop, **Comfortable** on touch devices. One density per page: never mix.

| Element | Compact (default) | Comfortable |
|---|---|---|
| Top bar height | 48 px | 56 px |
| Left navigation width (expanded / collapsed) | 224 / 56 px | 240 / 64 px |
| Navigation item height | 32 px | 40 px |
| Control height (input, select, button) | 32 px | 36 px |
| Small control (toolbar icon button, chip) | 28 px | 32 px |
| Grid row and header height | 32 px | 40 px |
| Page padding | 20 px | 24 px |
| Card / panel padding | 16 px | 20 px |
| Form field gap (vertical / horizontal) | 12 / 16 px | 16 / 20 px |

Spacing scale (4 px base): 2, 4, 8, 12, 16, 20, 24, 32, 40. No other values.

## 2. Typography
Font: Inter (variable), fallback Arial. Numbers in grids, amounts and IDs use tabular figures (`font-variant-numeric: tabular-nums`).

| Token | Size / line height | Weight | Use |
|---|---|---|---|
| `page` | 18 / 26 px | 600 | Page title (one per page) |
| `section` | 14 / 20 px | 600 | Section, card and drawer titles |
| `body` | 13 / 20 px | 400 | Default text, inputs, buttons |
| `dense` | 13 / 18 px | 400 | Grid cells |
| `label` | 12 / 16 px | 500 | Field labels, column headers |
| `caption` | 12 / 16 px | 400 | Hints, meta lines, counts |

Comfortable density uses the same scale +1 px for `body` and `dense` (14 px). The user's text size preference (Small / Default / Large = -1 / 0 / +1 px) applies on top. No text below 12 px. No all-capital text except codes (UHID, GSTIN). Page titles are sentence case.

## 3. Colour, radius and elevation
- Colours come only from `libs/ui/tokens.css`. The orange brand colour is for the primary action, the selected navigation item and focus; it is never a large background.
- Radius: 6 px controls and chips, 8 px cards and grids, 10 px dialogs and drawers, full for avatars and pills.
- Elevation, three levels only:
  - **Flat**: page, cards, grids. Border `--color-border`, no shadow.
  - **Raised**: menus, popovers, select lists, toasts. `0 4px 12px rgb(42 35 32 / 0.12)`.
  - **Overlay**: dialogs and drawers. `0 12px 32px rgb(42 35 32 / 0.18)`, scrim `rgb(28 23 20 / 0.32)`.
- Icons: 16 px inside controls and grids, 18 px in navigation, 20 px in empty states. One icon set.

## 4. Form controls
| Control | Rule |
|---|---|
| Text input, textarea, select, date | 1 px `--color-border` border, `--color-surface` background, 6 px radius. Hover: `--color-border-strong`. **Focus: border `--color-primary` plus a 3 px ring `rgb(primary / 0.18)` drawn with `box-shadow`, animated 120 ms; never the browser outline, never a thicker border that shifts the layout. The primary border is the focus indicator and must reach 3:1 against the surface and against the unfocused border in both themes; the soft ring is supplementary.** |
| Error | Border `--color-error`, ring `rgb(error / 0.16)`, message under the field: 12 px, error colour, with an icon, linked by `aria-describedby`. Validation on blur and on save, not on every keystroke. |
| Disabled | Muted background, subtle text, no ring, `not-allowed` cursor. Use rarely: prefer hiding or explaining. |
| Read-only (view mode) | No border, plain value text; the same layout as edit mode so nothing jumps when switching. |
| Label | Above the field, 12 px / 500. Required: a red `*` after the label. Optional fields are not marked. Hint below the field in caption style. |
| Select | CDK overlay list, 32 px options, up to 8 visible, type-ahead; a search box inside when more than 10 options. |
| Date | Shown as DD-MM-YYYY; typing allowed; calendar popover; Today shortcut. |
| Checkbox / radio | 16 px box, 4 px radius (checkbox), checked fill `--color-primary` with a white tick, indeterminate dash, 32 px click area including the label. |
| Switch | 32 x 18 px. Only for settings that apply immediately. Fields saved with a form use checkboxes. |
| Buttons | Primary (filled orange, one per area), Secondary (outlined), Tertiary (text), Danger (filled red, only in confirmations), Icon (square 32 px, tooltip required). Hover darkens 6 %, pressed 10 %. Focus-visible: 2 px outline offset 2 px (keyboard only). Busy state keeps the width and shows a 14 px spinner. |
| Placeholder | Example format only (`98765 43210`), never the label. |

## 5. Data grid
The grid is the most used surface in the product; every list uses the one kit grid.

- **Header:** sticky at the top of the grid's scroll area, same height as rows, `label` style, muted colour, sentence case, sort indicator on hover and when sorted. The page scrolls only inside the grid body; page header and toolbar stay visible.
- **Rows:** 32 px (compact) or 40 px (comfortable). No zebra stripes. Hover tint `--color-row-hover`. Selected: tint plus a 2 px left accent. One line per cell with ellipsis and a tooltip; a secondary line only in the identity column (for example name with UHID below), which raises that grid's rows to 44 px.
- **Columns:** numbers and amounts right-aligned with tabular figures; dates DD-MM-YYYY; status as a chip. The identity column (first) and the actions column (last) are pinned. Columns resize by dragging; double-click fits content. A column chooser shows and hides columns. Widths, visibility, sort and page size are remembered per user per grid on that device.
- **Selection:** a 36 px checkbox column when the grid has bulk actions. Header checkbox selects the page; a banner offers "Select all 1,234 matching".
- **Row actions:** the most common action as an icon button, the rest in a `...` menu. Shown on row hover and focus; always shown on touch. Clicking the row opens the record (view drawer).
- **Text size:** `A-` and `A+` buttons in the grid toolbar change the grid's text and row height one step (12 / 13 / 14 px with 28 / 32 / 36 px rows), remembered per user per grid.
- **Large data:** server-side paging, sorting and filtering. Footer: "1-50 of 1,234", page size 25 / 50 / 100. Virtual scrolling when a page shows more than 100 rows.
- **States:** loading shows 8 skeleton rows at row height (no spinner over data); empty state names what is missing and offers the add action; filtered-to-nothing offers "Clear filters"; error keeps the toolbar and shows a retry.
- **Keyboard:** arrow keys move the focused row, Enter opens, Space selects, Ctrl+A selects the page, Escape clears the selection.

## 6. List and edit pages (CRUD template)
Every master and register screen follows one template.

```
Breadcrumb
Title  (count)                                   [Primary: + Add <thing>]
[Search........]  [Filter chips v]        [Export v] [Columns] [A- A+] [Refresh]
+---------------------------------------------------------------------------+
| [ ] | Name            | Code | Status | Updated          | Actions        |
| ... grid as in section 5                                                  |
+---------------------------------------------------------------------------+
1-50 of 1,234                                         Rows per page [50 v]
```

- **Toolbar:** search (debounced 300 ms, searches the columns named in its placeholder), filter chips, then on the right Export, Columns, text size and Refresh. When rows are selected, a bulk bar replaces the toolbar: "3 selected", bulk actions, Export selected, Clear.
- **Add and Edit:** a right-side drawer 560 px wide (720 px for forms with sections). Sticky header with title and close; sticky footer with Cancel and Save, plus "Save and add another" on Add. Forms with more than about 16 fields or with tabs use a full page instead. Enter in the last field does not submit; Ctrl+S saves.
- **View:** the same drawer in read-only mode, with tabs Details and History, and Edit in the header when the user may edit.
- **Delete:** prefer Deactivate (reversible). A confirmation dialog names the record and the effect; Danger button. After a reversible action, a toast offers Undo for 8 seconds.
- **Unsaved changes:** closing a dirty drawer or leaving the page asks to Discard or Keep editing.
- **Feedback:** toasts at the bottom right. Success 4 s, warning 6 s, errors stay until closed. Inline errors beat toasts for field problems.
- **Record footer:** every view drawer ends with "Created by <name> on DD-MM-YYYY HH:mm · Last changed by <name> on DD-MM-YYYY HH:mm".

## 7. Export
- Menu: **Current page**, **Selected rows** (when any), **All matching rows** - each as CSV or Excel (.xlsx).
- "All matching" fetches through the list API page by page in a Web Worker, with progress and Cancel, up to 50,000 rows. Above that, the user is asked to narrow the filters.
- Exports use the visible columns in their current order and the user's formatting (DD-MM-YYYY, INR grouping). Masked values (Aadhaar, partial mobile) stay masked. Text starting with `=`, `+`, `-`, `@`, a tab or a carriage return is neutralised.
- Exports need the screen's export permission (`<MODULE>.<THING>.EXPORT`). Patient exports skip restricted patients. The export is registered with the audit service before any row is fetched (action EXPORT, screen, filters, expected row count; no row data); if that fails, nothing is fetched. Every page request carries the export id, and the serving service records the ids of the records it returned under it.

## 8. Record history and audit log
- **History tab** (view drawer): newest first; each entry shows when, who, the action (Created, Changed, Deactivated, Reactivated, Deleted, Printed, Exported) and for changes the fields as "old -> new". Sensitive fields show "changed" without values. Entries from imports and the system are labelled as such.
- **Audit log screen** (gear -> Audit log, permission `AUD.LOG.VIEW`): grid of all audit events with filters for date range, module, user, action and record; export with `AUD.LOG.EXPORT`.
- Times are shown in the facility time zone as DD-MM-YYYY HH:mm.

## 9. Motion
Motion only explains a change of state. Productive timing throughout.

| Token | Duration | Use |
|---|---|---|
| `--motion-instant` | 70 ms | Hover and press colour changes |
| `--motion-fast` | 120 ms | Focus ring, checkbox, radio, switch, chip |
| `--motion-base` | 160 ms | Menus, popovers, select lists, tooltips (fade + 4 px slide) |
| `--motion-panel` | 200 ms | Drawers (slide in from the right), dialogs (fade + scale 0.98 to 1) |

- Easing: standard `cubic-bezier(0.2, 0, 0.38, 0.9)`, entrance `cubic-bezier(0, 0, 0.38, 0.9)`, exit `cubic-bezier(0.2, 0, 1, 0.9)`. Exits take about 70 % of the entrance time.
- Animate only `opacity`, `transform`, and for small controls `color`, `background-color`, `border-color` and `box-shadow`. Never width, height, top or left.
- Not allowed: page or route transitions, bouncing or springy effects, animated counters, parallax, shimmer that moves across the page, anything longer than 240 ms.
- `prefers-reduced-motion: reduce` sets every duration to 0 except opacity fades, which drop to 70 ms.

## 10. Layout and responsiveness
- Breakpoints checked in every screen pull request: 1440, 1280, 768 and 390 px, with screenshots in compact density.
- List pages use the full content width. Forms and details are limited to 1080 px. Two form columns from 1024 px, three from 1440 px for short fields.
- At 768 px the navigation collapses to icons; at 390 px it becomes a drawer, and grids show the identity column plus two chosen columns with the rest in the row's view.
- Nothing on a page scrolls horizontally except the inside of a grid.

## 11. Accessibility and quality gates
- WCAG 2.2 AA: contrast 4.5:1 for text, 3:1 for control borders and the focus indicator (the primary border; the soft ring is supplementary); every control labelled; focus always visible for keyboard users; colour never the only signal.
- Each kit component has a gallery entry (`/kit`, available in development and demo builds only) showing every state in both densities and both themes. The high-contrast theme (frontend standard §11) follows after Phase 1; Phase 1 gates cover light and dark.
- Playwright visual baselines for the gallery and for each template-based screen at the four widths; a visible difference from the approved baseline fails the build until the baseline is approved in the pull request.
- Review rejects: hard-coded sizes or colours outside tokens, a second grid or drawer implementation, browser default focus outlines on inputs, motion outside section 9, raw HTML tables for data, buttons styled as plain text links.
