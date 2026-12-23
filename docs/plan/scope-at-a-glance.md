# Scope at a glance

Plain-language view of what Arkaa can do today and what comes next. Updated by the planner run whenever a story closes. Last updated: 23-12-2026.

Status words: **Built** = merged and usable; **In progress** = being built or in review; **Not started** = planned, nobody working on it yet.
Demo words: **Live** = the demo screen talks to the real service and database; **Sample data** = the screen works in the browser on local sample data and is not yet connected to a service.

## Phase 0 - foundations (now)

### Sign-in and home
- Built (Live): Sign in with a user name and password on Arkaa-branded sign-in pages, land on the home screen in the white and orange Arkaa theme.
- Built (Live): The menu shows only what the signed-in user is allowed to see and what the hospital has bought; user name, hospital and facility come from the live session.
- Built: Top bar, Administration panel under the gear icon and avatar menu, all on one shared set of screen components.
- Built: Automatic sign-out after a period of no activity, keeping unsaved form drafts on the device; keyboard shortcuts for common actions.
- Built: One-command demo on a laptop with only Docker installed (sample users and data, health check), checked every night.
- Built (Sample data): Security and sign-in settings screen (password rules shown read only).
- In progress: Users and passwords and single sign-on as a hospital setting (service ready to build).
- Not started (designs approved, waiting on that service): Sign-in and single sign-on settings screen and user password actions on live data.

### Hospital set-up (administration)
- Built (Live): Hospital profile and facility list: add, edit and deactivate facilities (branch hospitals, clinics, pharmacies).
- Built (Sample data): Departments, wards, rooms and beds: create and edit.
- Built (Sample data): Users list, invite user, account actions (disable, reset), roles and permissions.
- Built: User and role service (links sign-in users to roles and facilities).
- Not started: Connect departments, users and roles screens to the live services.

### Settings and code lists
- Built (Live): Global Indicators (code lists such as gender, blood group, payment mode): view values, rename labels for the hospital.
- Built (Live): Configuration Centre: view and change settings per hospital, facility or department.
- Built (service, Sample data screen): Number series: create, edit and preview series for UHID, bills and receipts per facility; invoice numbers per GST registration per financial year with no gaps.

### Documents, files and messages
- Built: Secure file storage for uploads (photos, scanned documents) with short-lived download links.
- Built: Document service: print templates, generated documents and a public QR check that a printed document is genuine.
- Built: Notification service: send messages through a provider (email in the demo).
- Built: Audit trail: every access and change is recorded and cannot be altered.

### Workflow hub
- Built (Live): Workflow library and text editor: define a pipeline, check it, dry-run it and publish it.
- Built (Sample data): Run monitor and "My Tasks" inbox.
- In progress: Running pipelines for real and human approval tasks.
- Not started (designs approved, waiting on running pipelines): New workflow library, editor and run monitor screens.

### Clinical foundations
- Built: Doctor list (practitioner registry): register doctors, nurses and pharmacists with council registration and map them to facilities and departments (no screen yet).
- In progress (owner approval needed on the pull request): Patient master behind the approved registration screen.
- Not started (waiting on patient master): Visit and order "envelope" shared by all clinical modules.
- Not started (designs approved, waiting on patient master): Patient registration screens: register, list, details.

### Deployment
- Built: Local stack (database, sign-in server, file store, cache, mail catcher) with Docker Compose.
- Built: Build, test and security scan on every change; per-customer deployment manifest and charts; compact single-server package.
- Built: Integration environment with an end-to-end check (sign-in, choose facility, add facility); patient registration step added once it exists.

## Phase 1 - first patient journey (specification complete, waiting for owner answers; nothing built)

Detailed specifications: [phase-1/README.md](phase-1/README.md). Development of a feature starts only after the owner approves its specification.

- **Patient registration** (specification complete, waiting for owner answers): register a new patient in under a minute, edit, search by name / mobile / UHID / ABHA number, duplicate check on save, Aadhaar shown as last 4 digits only, photo and documents, print registration card and slip with QR, patient banner shown on every later screen.
- **OPD queue and consultation** (specification complete, waiting for owner answers): create an OPD visit for a doctor, token number per doctor per day with priority for senior citizens and emergencies, call next / skip / recall / transfer, record vitals with warnings for dangerous values, doctor worklist with live updates, consultation (complaints, examination, ICD-10 diagnosis, advice, follow-up date), prescription by generic name printed with QR, free follow-up within 7 days flagged for billing.
- **Billing with GST** (specification complete, waiting for owner answers): keep prices per service and per doctor with dates; registration and consultation fees appear on their own (free follow-ups at zero); add other services by hand; one bill per patient with the right GST treatment (exempt bill of supply or tax invoice with CGST + SGST and SAC/HSN per line); bill numbers without gaps per GST registration and financial year; cash / card / UPI receipts in one go with the legal cash limit; discounts above a limit need a supervisor's approval; same-day cancel, credit notes and refunds with approval; open and close the cash counter with a note count and day-end summary; GST outward register for the tax adviser.
- **Pharmacy dispensing** (specification complete, waiting for owner answers): set up the pharmacy with its drug licences; medicine list with generic name, schedule and GST; load opening stock from a spreadsheet; the doctor's prescription appears at the counter; the earliest-expiry batch is picked and expired stock is blocked; partial dispensing; counter sales to walk-in buyers with prescriber details for Schedule H and H1 medicines; bill at MRP with GST shown inside it and payment at the counter; stock never goes below zero; returns within 7 days with approval and refund; the Schedule H1 register fills itself.
