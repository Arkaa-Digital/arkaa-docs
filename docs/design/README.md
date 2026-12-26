# Screen designs for approval (DOC-007)

Static mock-ups of the app shell and the Administration screens, using the approved theme values from arkaa-web `libs/ui/tokens.css`. Screens are rebuilt (WEB-027, WEB-028) only after the owner approves these designs by merging the pull request.

- `screens/*.html`: open in a browser; `screens/build.py` regenerates them from one shared shell.
- `screenshots/<screen>-<width>.png`: 1440, 768 and 390 px.

| Screen | File |
|---|---|
| App shell, avatar menu | `01-app-shell` |
| Preferences dialog: density, text size, reduce motion (WEB-032; drafted for approval) | `01b-preferences` |
| Administration panel (gear) | `02-administration-panel` |
| Organisation, Add facility drawer | `03-organisation`, `03b-organisation-add-facility` |
| Users and roles, Invite user drawer | `04-users-and-roles`, `04b-invite-user` |
| User account actions (unlock, password reset, disable) | `04c-user-account-actions`, `04d-disable-user` |
| Settings (Configuration Centre) | `05-settings` |
| Masters: Global Indicators | `06-masters-global-indicators` |
| Empty, loading and error states, toasts | `07-table-states-and-toasts` |
| Workflows | `08-workflows` |
| Workflow editor (text view, test with sample data), Publish confirmation | `08b-workflow-editor`, `08c-workflow-publish` |
| Workflow runs, Run detail (retry, skip, cancel; personal details hidden) | `08d-workflow-runs`, `08e-workflow-run-detail` |
| My tasks, Approve task drawer | `08f-my-tasks`, `08g-my-tasks-approve` |
| Security and sign-in | `09-security-and-sign-in` |
| Identity providers list, Provider drawer (test passed and failed), Delete provider (WEB-031; drafted for approval) | `09b-security-identity-providers`, `09c-security-add-provider`, `09d-security-provider-test-failed`, `09e-security-delete-provider` |
| Licences | `10-licences` |
| Audit log | `11-audit-log` |
| Patients list, Register patient drawer, Patient details (WEB-007; fields from `docs/data-dictionary/csv/registration-screen.csv`) | `12-patients`, `12b-register-patient` (full height: `12b-register-patient-1440-full.png`), `12c-patient-details` |
| Patient import (PAT-S07), Patient selector (PAT-S09) (WEB-007; drafted for approval) | `12d-patient-import`, `12e-patient-selector` |
| Patient banner (PAT-S02) with printed documents and actions menu, print after registration, reprint with reason, ABHA number search (PAT-102; drafted for approval) | `12f-patient-banner`, `12g-registration-print`, `12h-reprint-card`, `12i-patient-search-abha` |
| OPD token console (OPD-S05), Create OPD visit (OPD-S01), Record vitals (OPD-S03) (OPD-102; drafted for approval) | `13-opd-token-console`, `13b-opd-create-visit`, `13c-opd-vitals` (full height: `13b-opd-create-visit-1440-full.png`, `13c-opd-vitals-1440-full.png`) |
| Cashier desk (BILL-S02), Collect payment (BILL-S01) (BILL-103; drafted for approval) | `14-billing-cashier-desk`, `14b-billing-collect` (full height: `-1440-full.png`) |
| Billing services and edit (BILL-S10), Tax categories and new version (BILL-S11), Tariff and bulk revise (BILL-S09), Bill search, detail and reprint (BILL-S05), Credit notes and refunds (BILL-S07), Open and close cash session, Day-end (BILL-S13), GST outward register, Request cancel, Request credit note, Request refund, Pay refund (BILL-103 part 2; drafted for approval) | `14c` to `14t` (full height: `14d`, `14n`, `14o` `-1440-full.png`) |
| Pharmacy dispense counter (PHM-S04), Counter sale (PHM-S05) (PHM-103; drafted for approval) | `15-pharmacy-dispense-counter`, `15b-pharmacy-counter-sale` (full height: `-1440-full.png`) |
| Doctor worklist (OPD-S02), Consultation with prescription (OPD-S04), signed note with addenda, Withdraw prescription (OPD-103; drafted for approval) | `13d-opd-doctor-worklist`, `13e-opd-consultation`, `13f-opd-consultation-signed`, `13g-opd-withdraw-prescription` (full height: `13e-...-1440-full.png`, `13f-...-1440-full.png`) |
| Medicines and edit (PHM-S01), Stock, batch movements and adjustment request (PHM-S02), Opening stock import (PHM-S03), Returns: approve and request (PHM-S06), Outlet (PHM-S07), Schedule H1 register (PHM-S08) (PHM-103 part 2; drafted for approval; adjustment approval uses the My Tasks drawer `08g`) | `15c` to `15l` (full height: `15d`, `15h`, `15i` `-1440-full.png`) |
| CRUD page template (Departments as the example), view drawer with History tab and record footer, Export menu, export progress (WEB-036, WEB-037; standard 04 sections 5 to 8; drafted for approval) | `16-crud-template`, `16b-crud-history`, `16c-export-menu`, `16d-export-progress` |
| Audit log on the CRUD template with date range, module, user, action and record filters, and an entry drawer with before and after (WEB-037; replaces `11-audit-log` once approved; drafted for approval) | `16e-audit-log`, `16f-audit-entry` |

Each group in the Administration panel (`02`) links to its page.
