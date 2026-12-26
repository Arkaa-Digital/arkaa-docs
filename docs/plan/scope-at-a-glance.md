# Scope at a glance

Plain-language view of what Arkaa can do today and what comes next. Updated by the planner run whenever a story closes. Last updated: 26-12-2026.

Status words: **Built** = merged and usable; **In progress** = being built or in review; **Not started** = planned, nobody working on it yet; **Blocked** = waiting on something outside the team (named in brackets).

Demo words (where a screen gets its data):
- **Live** = the screen talks to the real service and database in the one-command laptop demo.
- **Live in integration** = the screen talks to the real service in the integration environment, but the laptop demo still shows sample data because its settings do not switch this screen to the service yet.
- **Ready, not switched on** = the screen can talk to the real service, but no demo switches it on yet, so it shows sample data everywhere.
- **Sample data** = the screen works only on sample data in the browser; it has no connection to a service yet.

Note for the owner: today the laptop demo switches on the live service only for sign-in and the session (user, hospital, facility, menu). Every other screen in the laptop demo shows sample data, even where the service is built and running in the same demo. The integration environment switches on organisation and patients as well.

## Phase 0 - foundations (complete, closed 24-12-2026)

### Sign-in and home
- Built (Live): Sign in with a user name and password on Arkaa-branded sign-in pages, land on the home screen in the white and orange Arkaa theme.
- Built (Live): The menu shows only what the signed-in user is allowed to see and what the hospital has bought; user name, hospital and facility names come from the live session.
- Built: Top bar, Administration panel under the gear icon and avatar menu, all on one shared set of screen components.
- Built: Automatic sign-out after a period of no activity, keeping unsaved form drafts on the device; keyboard shortcuts for common actions.
- Built: One-command demo on a laptop with only Docker installed (sample users and data, health check), checked every night.
- Built (Ready, not switched on): Sign-in and single sign-on settings: password rules, users and passwords or single sign-on as a hospital setting, list, add, test and delete identity providers.
- Built (Ready, not switched on): Users list and account actions (disable, enable, reset password) on the live user directory.

### Hospital set-up (administration)
- Built (Live in integration): Hospital profile and facility list: add, edit and deactivate facilities (branch hospitals, clinics, pharmacies); switch facility.
- Built (Sample data): Departments, wards, rooms and beds: create and edit.
- Built (Sample data): Roles and permissions screen.
- Built: User and role service (links sign-in users to roles and facilities).
- Not started: Connect the departments and roles screens to the live services.

### Settings and code lists
- Built (Ready, not switched on): Global Indicators (code lists such as gender, blood group, payment mode): view values, rename labels for the hospital.
- Built (Ready, not switched on): Configuration Centre: view and change settings per hospital, facility or department.
- Built (service; screen on Sample data): Number series: create, edit and preview series for UHID, bills and receipts per facility; invoice, bill of supply and credit note numbers per GST registration per financial year with no gaps.

### Documents, files, messages and audit
- Built: Secure file storage for uploads (photos, scanned documents) with short-lived download links.
- Built: Document service, running inside the demo and server packages: print templates, generated PDFs and a public QR check that a printed document is genuine.
- Built: Notification service: send messages through a provider (email in the demo).
- Built: Audit trail: every access and change is recorded and cannot be altered; services read the history of any record and search the trail.
- Built: Services call each other with their own credentials, not a user's.

### Workflow hub
- Built (Ready, not switched on): Workflow library and text editor: define a pipeline, check it, dry-run it and publish it.
- Built (Ready, not switched on): Run monitor (pipelines running for real, with their history) and "My Tasks" inbox where a person approves or rejects a task.
- Built: Approval steps (a person approves or rejects in "My Tasks") that later modules use for discounts, refunds and stock adjustments.
- Not started: Authoring new approval processes on screen (built-in templates only for now).

### Clinical foundations
- Built: Doctor list (practitioner registry): register doctors, nurses and pharmacists with council registration, map them to facilities and departments, search by department, link a doctor to a sign-in user (no screen yet).
- Built (Live in integration): Patient registration: register a patient with a UHID from the facility series, edit, list, search and filter by name, mobile, UHID or ABHA, duplicate check on save, photo and documents, import from a spreadsheet.
- Built: Visit and order "envelope" shared by all clinical modules, filled automatically from patient events.

### Deployment
- Built: Local stack (database, sign-in server, file store, cache, mail catcher) with Docker Compose.
- Built: Build, test and security scan on every change; per-customer deployment manifest and charts; compact single-server package.
- Built: Integration environment with an end-to-end check (sign-in, choose facility, add facility, register a patient) that says why a step failed.

## Phase 1 - first patient journey (specification approved and merged; building)

Detailed specifications: [phase-1/README.md](phase-1/README.md). Decisions taken under owner delegation are listed for the owner's review in the Owner actions issue.

- **Screen foundation** (in progress): one standard look for every list and form screen.
  - Built: colour and spacing rules, compact or comfortable layout and larger text as a personal preference (Preferences dialog), a gallery of all screen parts (`/kit`, demo only).
  - Built: form fields (text, number, date, select, checkbox, switch, buttons) with Indian formats; drawers, dialogs, confirmations, menus, tooltips and messages with Undo.
  - Built: data grid with sticky header, pinned columns, resizing, choosing columns, selecting rows and fast scrolling through long lists.
  - Built (service): history of every record and audit search, with change capture in organisation, settings, workflow, patient, doctor list and sign-in.
  - In progress: standard list-and-form page with export to CSV and Excel (all matching rows, every export audited); History tab, record footer (created and changed by whom and when) and Audit log screen; services check and audit what an export returns.
  - Blocked (owner approval of the designs, arkaa-docs#75): move the administration, patient, workflow and home screens onto the standard page.
- **Patient registration** (built): everything in Phase 0 above, plus a patient banner on every patient screen, printed registration card and slip with QR, reprint with a reason that is audited, search by ABHA. Laptop demo shows sample data (see note above).
- **OPD queue and consultation** (blocked: the owner to create the `arkaa-opd` repository; designs approved): create an OPD visit for a doctor, token number per doctor per day with priority for senior citizens and emergencies, call next / skip / recall / transfer, record vitals (warnings for dangerous values after the medical director signs off the ranges), doctor worklist with live updates, consultation (complaints, examination, ICD-10 diagnosis, advice, follow-up date), prescription by generic name printed with QR, free follow-up within 7 days flagged for billing. Built so far: doctor search by department and the link from a doctor to a sign-in user.
- **Billing with GST** (blocked: the owner to create the `arkaa-billing` repository; designs approved): keep prices per service and per doctor with dates; registration and consultation fees appear on their own (free follow-ups at zero); add other services by hand; one bill per patient with the right GST treatment (exempt bill of supply or tax invoice with CGST + SGST and SAC/HSN per line); bill numbers without gaps per GST registration and financial year; cash / card / UPI receipts in one go with the legal cash limit; discounts above a limit need a supervisor's approval; same-day cancel, credit notes and refunds with approval; open and close the cash counter with a note count and day-end summary; GST outward register for the tax adviser. Built so far: gap-free number series for bills of supply and credit notes. GST rates and place of supply need the tax adviser's sign-off before go-live.
- **Pharmacy dispensing** (blocked: the owner to create the `arkaa-pharmacy` repository; designs approved): set up the pharmacy with its drug licences; medicine list with generic name, schedule and GST; load opening stock from a spreadsheet; the doctor's prescription appears at the counter; the earliest-expiry batch is picked and expired stock is blocked; partial dispensing; counter sales to walk-in buyers with prescriber details for Schedule H and H1 medicines; bill at MRP with GST shown inside it and payment at the counter; stock never goes below zero; returns within 7 days with approval and refund; the Schedule H1 register fills itself.
