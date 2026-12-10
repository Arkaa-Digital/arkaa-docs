# Scope at a glance

Plain-language view of what Arkaa can do today and what comes next. Updated by the planner run whenever a story closes. Last updated: 10-12-2026.

Status words: **Built** = merged and usable; **In progress** = being built or in review; **Not started** = planned, nobody working on it yet.
Demo words: **Live** = the demo screen talks to the real service and database; **Sample data** = the screen works in the browser on local sample data and is not yet connected to a service.

## Phase 0 - foundations (now)

### Sign-in and home
- Built (Live): Sign in with a user name and password, land on the home screen in the white and orange Arkaa theme.
- Built (Live): The menu shows only what the signed-in user is allowed to see and what the hospital has bought.
- Built: Automatic sign-out after a period of no activity, keeping unsaved form drafts on the device.
- Built: Keyboard shortcuts for common actions.
- In progress: One-command demo on a laptop with only Docker installed (sample users and data, health page).

### Hospital set-up (administration)
- Built (Live service, Sample data screen): Hospital profile and facility list: add, edit and deactivate facilities (branch hospitals, clinics, pharmacies).
- Built (Sample data): Departments, wards, rooms and beds: create and edit.
- Built (Sample data): Users list and roles and permissions screens.
- Not started: Connect the organisation, users and roles screens to the live services.
- In progress: User and role service (links sign-in users to roles and facilities).

### Settings and code lists
- Built (Live service, Sample data screen): Global Indicators (code lists such as gender, blood group, payment mode): view values, rename labels for the hospital.
- Built (Sample data): Configuration Centre: view and change settings per hospital, facility or department.
- Built (service, Sample data screen): Number series: create, edit and preview series for UHID, bills and receipts per facility; invoice numbers per GST registration per financial year with no gaps.
- In progress: Settings service web interface; then connect the settings and number series screens to it.

### Documents, files and messages
- Built: Secure file storage for uploads (photos, scanned documents) with short-lived download links.
- Built: Document service: print templates, generated documents and a public QR check that a printed document is genuine.
- Built: Notification service: send messages through a provider (email in the demo).
- Built: Audit trail: every access and change is recorded and cannot be altered.

### Workflow hub
- Built (Live service, Sample data screen): Workflow library and text editor: define a pipeline, check it, dry-run it and publish it.
- Built (Sample data): Run monitor and "My Tasks" inbox.
- In progress: Running pipelines for real and human approval tasks.

### Clinical foundations
- Not started (ready to build): Doctor list (practitioner registry) without needing an HR module.
- Not started (ready to build, owner approval needed): Patient master behind the finalised registration screen.
- Not started (waiting on patient master): Visit and order "envelope" shared by all clinical modules.
- Not started (waiting on the above): Patient registration screens.

### Deployment
- Built: Local stack (database, sign-in server, file store, cache, mail catcher) with Docker Compose.
- Built: Build, test and security scan on every change; per-customer deployment manifest and charts.
- In progress: Compact single-server package; integration environment with an end-to-end smoke test.

## Phase 1 - first patient journey (specification in progress, nothing built)

Detailed specifications: [phase-1/README.md](phase-1/README.md). Development of a feature starts only after the owner approves its specification.

- **Patient registration**: register a new patient in under a minute, edit, search by name / mobile / UHID / ABHA number, duplicate check on save, Aadhaar shown as last 4 digits only, photo and documents, print registration card and slip with QR, patient banner shown on every later screen.
- **OPD queue and consultation**: create an OPD visit for a doctor, token number and waiting queue per doctor, call next patient, record vitals, doctor consultation (complaints, diagnosis, advice, follow-up date), prescription printed with QR.
- **Billing with GST**: OPD consultation and registration bills, cash / card / UPI receipts, discounts with reason and limit, GST split (CGST + SGST or IGST) with HSN/SAC codes, invoice numbers per GST registration and financial year, cancel and refund with approval, day-end cash summary.
- **Pharmacy dispensing**: medicine master with HSN and GST rate, stock by batch and expiry, dispense against a doctor's prescription or over the counter, earliest-expiry batch picked first, pharmacy bill with GST, returns.
