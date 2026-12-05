# Arkaa HMS — Module Specs 7: People, Engagement, Interop and Intelligence

Dec 4, 2026 · @Pramod

Staff and payroll, patient engagement and self-service, telemedicine, ABDM interoperability, quality and NABH, reporting, and ambulance operations. Specs 1 template; fields in the Data Dictionary.

## HR — HR, payroll and roster

Employee master, duty roster for 24×7 departments, attendance (biometric through HUB), leave, and payroll with Indian statutory deductions (PF, ESI, professional tax, TDS). Service hr-service, schema hrservice. Phase 2.

### Screens

| Code   | Screen           | Users                                         | What they do                                                                                                                                      |
|--------|------------------|-----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| HR-S01 | Employee Master  | HR                                            | Personal, job (department, designation, grade, reporting), qualifications and licences, documents, bank (masked), statutory ids, joining and exit |
| HR-S02 | Duty Roster      | Department in-charges, nursing superintendent | Shift patterns (M/E/N, 12-hour), weekly roster by ward, swaps, on-call; minimum staffing check                                                    |
| HR-S03 | Attendance       | HR, in-charges                                | Punches from biometric devices, regularisation requests, late/early, overtime                                                                     |
| HR-S04 | Leave Management | Employees, managers, HR                       | Leave types and balances, apply/approve, holiday calendar, compensatory off                                                                       |
| HR-S05 | Payroll          | HR, accounts                                  | Salary structure, monthly run, arrears, deductions (PF, ESI, PT, TDS, loans), payslips, bank file, statutory returns data                         |

### Workflows

**Monthly payroll**

1.  Attendance locked for the month (after regularisations).

2.  Payroll run computes earnings (basic, DA, HRA, allowances, overtime, night shift), deductions and net pay.

3.  Review and approve (HR head, finance); payslips published (employee portal) and bank file generated.

4.  Journal posted to FIN (hr.payroll.posted.v1); statutory reports (PF ECR, ESI, PT, Form 24Q data) generated.

### Business rules

- **BR-HR-01** Roster must meet minimum staffing per ward/shift (cfg:hr.min_staff); gaps flagged before publishing.

- **BR-HR-02** Clinical staff licences (nursing council, pharmacy council) tracked; expired licence blocks clinical roles in IAM.

- **BR-HR-03** Payroll cannot run on unlocked attendance; re-runs create a new version with differences shown.

- **BR-HR-04** Exit processing disables IAM access on last working day (hr.employee.exited.v1).

- **BR-HR-05** Salary data visible only to HR/payroll roles; employees see their own.

### Data and events

Tables: employee_master, roster_shift, attendance, leave_request, payslip. Publishes hr.employee.created.v1, hr.employee.exited.v1, hr.payroll.posted.v1. Consumes hub.device.reading.v1 (biometric).

### Acceptance tests

| ID       | Given / When / Then                                                                                       |
|----------|-----------------------------------------------------------------------------------------------------------|
| TC-HR-01 | Given a night shift with 2 nurses and minimum 3, when the roster is published, then the gap is flagged.   |
| TC-HR-02 | Given an employee exiting on 31st, when the day ends, then their IAM account is disabled.                 |
| TC-HR-03 | Given locked attendance, when payroll runs, then PF/ESI/PT/TDS are computed and a bank file is generated. |
| TC-HR-04 | Given an expired nursing licence, when the nurse signs in, then clinical actions are blocked.             |

## CRM — Patient engagement

Campaigns (health check-up drives, vaccination reminders), follow-up call lists, feedback surveys (NPS), and complaint management with SLA. Service crm-service, schema crmservice. Phase 3.

### Screens

| Code    | Screen                   | Users                        | What they do                                                                                                              |
|---------|--------------------------|------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| CRM-S01 | Campaigns and Follow-ups | Marketing, patient relations | Audience from filters (age, condition, last visit), consent-filtered; message via NTF; follow-up call lists with outcomes |
| CRM-S02 | Feedback and Complaints  | Patient relations, quality   | OP/IP feedback forms, NPS, complaints with category, owner, SLA, resolution, patient reply                                |

### Workflows

1.  Post-discharge: feedback link sent 24 hours after discharge (NTF); responses scored; detractors (NPS 0–6) create a follow-up task.

2.  Complaint logged (counter, portal, call); assigned to department owner; SLA by severity (e.g. 24 h acknowledge, 7 days resolve); escalation if overdue; closure communicated.

3.  Campaign: audience built only from patients with marketing consent; results tracked (bookings attributed).

### Business rules

- **BR-CRM-01** Marketing messages only to patients with active marketing consent (CON).

- **BR-CRM-02** Complaints cannot be closed without a resolution note and patient communication.

- **BR-CRM-03** Clinical complaints also create a QLT incident.

### Data and events

Tables (outline): campaign, feedback (with complaints). Consumes ipd.discharge.completed.v1, opd.visit.completed.v1, con.consent.withdrawn.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                                                |
|-----------|--------------------------------------------------------------------------------------------------------------------|
| TC-CRM-01 | Given 1,000 patients in the audience and 600 with marketing consent, when the campaign sends, then 600 receive it. |
| TC-CRM-02 | Given an NPS score of 4, when submitted, then a follow-up task is created.                                         |
| TC-CRM-03 | Given a complaint past SLA, when the job runs, then it escalates to the department head.                           |

## PRT — Patient portal and app

Patient self-service as a Next.js PWA (installable on phones): sign in by mobile OTP, book and pay for appointments, view reports and prescriptions, download bills and discharge summaries, pay dues, manage family members, consents and data requests, and join teleconsults. Service portal-service (BFF), schema portalservice. Phase 3 (report download links via WhatsApp available earlier through NTF).

### Screens

| Code    | Screen               | Users               | What they do                                                                                                                                                         |
|---------|----------------------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PRT-S01 | Patient Portal / App | Patients, guardians | Home (upcoming visits, dues), Appointments, Records (reports, prescriptions, summaries), Bills and payments, Family, Consents and privacy, Profile, Teleconsult join |

### Workflows

1.  Sign in with mobile OTP; the portal lists UHIDs registered with that mobile; patient verifies each (DOB check) before linking to the account.

2.  Book: choose doctor/slot (APT), pay online (gateway), receive confirmation.

3.  Records: verified lab reports, signed radiology reports, prescriptions and discharge summaries appear when released; download as PDF with QR.

4.  Pay: outstanding bills and deposits; receipt generated.

5.  Privacy: view consents, withdraw, see access history (AUD), raise data requests (CON).

### Business rules

- **BR-PRT-01** A mobile number can see only UHIDs it has verified; guardians manage minors; adult family members must consent to be linked.

- **BR-PRT-02** Sensitive results (HIV etc.) are not shown in the portal unless the doctor releases them to the patient.

- **BR-PRT-03** Sessions: OTP login, refresh 30 days on a trusted device; sign-out all devices.

- **BR-PRT-04** Portal calls go only through the portal BFF with patient-scoped tokens; no staff APIs exposed.

- **BR-PRT-05** Mobile-first, works on 3G; core pages under 200 KB.

### Data and events

Table (outline): portal_account (mobile, linked UHIDs, devices). Consumes lab.report.released.v1, rad.report.signed.v1, ipd.discharge.completed.v1, bill.invoice.finalised.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                                                        |
|-----------|----------------------------------------------------------------------------------------------------------------------------|
| TC-PRT-01 | Given a mobile linked to 3 UHIDs, when signing in, then each needs DOB verification before records show.                   |
| TC-PRT-02 | Given an HIV report not released to the patient, when the portal loads, then it is not listed.                             |
| TC-PRT-03 | Given an online booking with payment, when the gateway confirms, then the appointment is booked and the receipt available. |
| TC-PRT-04 | Given a 3G connection, when the home page loads, then it renders in under 3 seconds.                                       |

## TEL — Telemedicine

Video consultations booked through APT, with consent, the doctor's EMR consult screen alongside the video, and e-prescription per the Telemedicine Practice Guidelines (2020). Service tele-service, schema teleservice. Phase 3. Video uses an embedded provider (WebRTC SFU) chosen at build time.

### Screens

| Code    | Screen           | Users                       | What they do                                                                                             |
|---------|------------------|-----------------------------|----------------------------------------------------------------------------------------------------------|
| TEL-S01 | Teleconsultation | Doctors, patients (via PRT) | Waiting room, video/audio/chat, share documents, EMR consult side panel, e-prescription, end and summary |

### Workflows

1.  Patient books a teleconsult slot and pays; receives a join link.

2.  At start: patient identity confirmed (name, age, verified mobile), consent for teleconsultation recorded (implied when the patient initiates, explicit otherwise).

3.  Doctor consults with EMR panel; prescribes within telemedicine limits; prescription signed digitally and sent.

4.  Session ends; recording only if both agree and policy allows; encounter closed.

### Business rules

- **BR-TEL-01** Prescriptions follow Telemedicine Practice Guidelines lists (List O, A, B); Schedule X/NDPS drugs cannot be prescribed via teleconsultation.

- **BR-TEL-02** Doctor's registration number shown on the consult screen and prescription.

- **BR-TEL-03** Poor connection fallback: audio-only, then phone call; the encounter remains the same.

### Data and events

Table (outline): tele_session. Uses ENC type TELE, EMR prescription. Publishes tel.session.completed.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                                          |
|-----------|--------------------------------------------------------------------------------------------------------------|
| TC-TEL-01 | Given a teleconsult, when the doctor prescribes a Schedule X drug, then it is blocked.                       |
| TC-TEL-02 | Given video fails, when fallback triggers, then the call continues as audio on the same encounter.           |
| TC-TEL-03 | Given a completed teleconsult, when the patient opens the portal, then the signed prescription is available. |

## ABDM — HIP/HIU (M2, M3) and DHIS

Ayushman Bharat Digital Mission integration beyond ABHA (M1 is in PAT/APT): as a Health Information Provider (M2) Arkaa links care contexts to a patient's ABHA and shares records on consent; as a Health Information User (M3) doctors fetch records from other providers. Also tracks Digital Health Incentive Scheme (DHIS) transactions. Service abdm-service, schema abdmservice. Phase 2. Needs ABDM sandbox certification and production approval per facility (HFR registered).

### Screens

| Code     | Screen                            | Users                  | What they do                                                                                                             |
|----------|-----------------------------------|------------------------|--------------------------------------------------------------------------------------------------------------------------|
| ABDM-S01 | Care Context Linking              | Front office, MRD      | See care contexts (encounters) linked/unlinked per patient; link manually or automatically on discharge/visit completion |
| ABDM-S02 | Health Information Requests (HIP) | MRD, integration admin | Incoming consent-based requests; status of data packaging, encryption and transfer                                       |
| ABDM-S03 | Fetch External Records (HIU)      | Doctors                | Request patient consent for records from other facilities; view received FHIR records (read-only, tagged external)       |
| ABDM-S04 | DHIS Transaction Report           | Management             | Eligible transactions (records linked/shared) by month for incentive claims                                              |

### Workflows

**HIP (M2)**

1.  When an encounter finishes, ABDM creates a care context (e.g. "OP visit 04-Dec-2026, General Medicine") and links it to the patient's ABHA (with notification to the patient).

2.  Patient discovers and links records from their PHR app (user-initiated linking) — Arkaa matches by ABHA/mobile/demographics.

3.  On a consent request from an HIU, ABDM receives the consent artefact (via CON), fetches the records (OPConsultation, Prescription, DiagnosticReport, DischargeSummary as FHIR bundles per NRCeS profiles), encrypts (ECDH key exchange as per ABDM spec) and pushes to the HIU's data push URL.

4.  Transfer status notified to the gateway.

**HIU (M3)**

1.  Doctor requests consent (purpose, HI types, date range); patient approves in PHR app.

2.  Records arrive encrypted; decrypted and stored as external records linked to the artefact.

3.  Records shown read-only with source facility; hidden after artefact expiry (CON rule).

### Business rules

- **BR-ABDM-01** Only signed/verified clinical data is shared.

- **BR-ABDM-02** Sharing happens only within a valid consent artefact (purpose, HI types, date range, expiry).

- **BR-ABDM-03** All ABDM API calls are logged with request ids for audit and DHIS claims.

- **BR-ABDM-04** Gateway callbacks are idempotent; retries never duplicate links or transfers.

- **BR-ABDM-05** Sandbox and production credentials are separate per environment; facility HFR ID required before go-live.

### Data and events

Tables: care_context, data_transfer, dhis_transaction. Consumes enc.encounter.finished.v1, con.abdm-artefact.granted.v1, ipd.discharge.completed.v1. Publishes abdm.context.linked.v1, abdm.data.transferred.v1.

### Acceptance tests (sandbox)

| ID         | Given / When / Then                                                                                                                  |
|------------|--------------------------------------------------------------------------------------------------------------------------------------|
| TC-ABDM-01 | Given an OP visit completed for an ABHA-linked patient, when finished, then a care context is linked and the patient notified.       |
| TC-ABDM-02 | Given a consent request for prescriptions in a date range, when processed, then only prescriptions in that range are sent encrypted. |
| TC-ABDM-03 | Given an expired artefact, when an HIU requests data, then nothing is sent.                                                          |
| TC-ABDM-04 | Given the same gateway callback twice, when processed, then one link exists.                                                         |
| TC-ABDM-05 | Given month end, when the DHIS report runs, then eligible transactions are counted per facility.                                     |

## QLT — Quality and NABH

Incident reporting (including near misses and sentinel events), investigation with root cause analysis and CAPA, and the quality indicator dashboard that NABH (6th edition) expects hospitals to monitor. Most indicators compute automatically from other modules. Service quality-service, schema qualityservice. Phase 2.

### Screens

| Code    | Screen                          | Users                             | What they do                                                                                                                      |
|---------|---------------------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| QLT-S01 | Incident Reporting              | Any staff                         | Quick, non-punitive report: type, location, time, patient (optional), description, harm level, immediate action; anonymous option |
| QLT-S02 | Incident Investigation and CAPA | Quality manager, department heads | Triage, assign investigator, RCA (5 whys, fishbone), corrective and preventive actions with owners and dates, effectiveness check |
| QLT-S03 | Quality Indicator Dashboard     | Quality manager, management       | Monthly indicators with numerator/denominator, trend, target, benchmark; drill-down to cases                                      |

### Workflows

1.  Incident reported (manual or auto from other modules: medication error from eMAR override, transfusion reaction, adverse anaesthesia event, fall, return to OT).

2.  Quality manager triages severity; sentinel events trigger RCA within cfg:qlt.rca_days (default 7) and management alert.

3.  Investigation and CAPA; actions tracked to closure; effectiveness review after 30–90 days.

4.  Indicators computed monthly; quality committee reviews; data exported for NABH assessments.

### Indicators computed automatically (examples)

Medication errors per 1,000 patient-days, patient falls, pressure ulcers, HAI rates (CLABSI, CAUTI, VAP, SSI), return to ICU within 48 h, return to OT, reintubation within 48 h, mortality rate, OP waiting time, discharge TAT, time for initial assessment of IP, transfusion reactions, needle-stick injuries, LAMA rate, appropriate handovers, critical result reporting time, incomplete medical records.

### Business rules

- **BR-QLT-01** Reporter identity is hidden from investigators when anonymous is chosen.

- **BR-QLT-02** Sentinel events cannot be closed without RCA and CAPA.

- **BR-QLT-03** Indicator definitions are versioned (numerator, denominator, exclusions); changes noted on charts.

### Data and events

Tables: incident, quality_indicator_value. Consumes nur.\*, bbk.reaction.reported.v1, ot.\*, icu.\*, ipd.\*, lab.result.critical.v1. Publishes qlt.incident.reported.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                                                          |
|-----------|------------------------------------------------------------------------------------------------------------------------------|
| TC-QLT-01 | Given a transfusion reaction recorded in BBK, when saved, then an incident exists in QLT with patient and details.           |
| TC-QLT-02 | Given a sentinel event, when closure is attempted without RCA, then it is refused.                                           |
| TC-QLT-03 | Given month end, when indicators compute, then falls per 1,000 patient-days shows with numerator and denominator drill-down. |

## RPT — Reports and dashboards

A report library of standard operational, clinical and financial reports, role dashboards, and a report builder for hospital analysts. Reads from a reporting store fed by events (CQRS read models), never from service databases directly. Service report-service, schema reportservice (plus a read replica/analytics schema). Phase 1 (standard reports), Phase 3 (builder and profitability).

### Screens

| Code    | Screen                       | Users               | What they do                                                                                               |
|---------|------------------------------|---------------------|------------------------------------------------------------------------------------------------------------|
| RPT-S01 | Report Library               | All by permission   | Standard reports by module with filters, schedule (email daily/weekly), export                             |
| RPT-S02 | Management Dashboard         | Management          | Census, admissions, discharges, OP footfall, revenue, collections, occupancy — today vs yesterday vs month |
| RPT-S03 | Report Builder               | Analysts            | Pick dataset (e.g. visits, bills, orders), fields, filters, grouping, charts; save and share               |
| RPT-S04 | Administrative KPI Dashboard | Administrators      | ALOS, bed turnover, discharge TAT, waiting times, TAT for lab/radiology, NABH indicators summary           |
| RPT-S05 | Financial Dashboard          | Finance             | Revenue by department/payer, ARPOB, collections vs billing, outstanding ageing, discounts                  |
| RPT-S06 | Profitability Analysis       | Finance, management | Contribution by department, doctor, package, payer (revenue minus direct costs from INV/PHR/HR allocation) |

### Workflows

1.  Events from all modules feed read models (denormalised tables) within 1 minute (near real time).

2.  Reports query read models; heavy reports run asynchronously and notify when ready.

3.  Scheduled reports run at set times and email/WhatsApp a PDF/Excel link to subscribers.

### Business rules

- **BR-RPT-01** Every report applies the user's data scope (facility, department) and masks fields the user cannot see.

- **BR-RPT-02** Exports are permission-checked, watermarked with user and time, and audited.

- **BR-RPT-03** Report numbers must reconcile to source (e.g. revenue report equals sum of finalised invoices); a nightly reconciliation job flags differences.

- **BR-RPT-04** Builder datasets expose only curated, documented fields (no raw tables).

### Data and events

Table (outline): report_definition; read models per dataset. Consumes events from all modules.

### Acceptance tests

| ID        | Given / When / Then                                                                                                       |
|-----------|---------------------------------------------------------------------------------------------------------------------------|
| TC-RPT-01 | Given 120 finalised invoices today, when the revenue report runs, then its total equals the invoices' total to the rupee. |
| TC-RPT-02 | Given a user scoped to Facility A, when any report runs, then only Facility A data appears.                               |
| TC-RPT-03 | Given a scheduled daily census, when 07:00 arrives, then subscribers receive it.                                          |
| TC-RPT-04 | Given an event published, when 60 seconds pass, then the dashboard reflects it.                                           |

## AMB — Ambulance and transport

Fleet register, dispatch of ambulances for emergency pickups and inter-facility transfers, crew assignment, trip log with times and distance, pre-alerts to the emergency department, and trip billing. Service ambulance-service, schema ambulanceservice. Phase 4. Requires ER.

### Screens

| Code    | Screen             | Users             | What they do                                                                                                                                                                             |
|---------|--------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| AMB-S01 | Ambulance Dispatch | Dispatch desk, ER | Call intake (caller, location, complaint), assign vehicle and crew by availability, track status (dispatched, at scene, en route, arrived), pre-alert ER, trip close with km and charges |

### Workflows

1.  Call received; location and complaint recorded; nearest available vehicle (BLS/ALS by need) assigned.

2.  Status updates from crew (mobile app or desk); pre-alert to ER with ETA and patient details (amb.prealert.created.v1).

3.  On arrival, ER registers the patient linked to the trip.

4.  Trip closed with odometer, times, consumables; bill created per tariff.

### Business rules

- **BR-AMB-01** Vehicles with expired fitness, insurance or permit cannot be dispatched.

- **BR-AMB-02** ALS calls require an ALS vehicle and trained crew.

- **BR-AMB-03** Response time (call → at scene) recorded for every trip.

### Data and events

Tables (outline): vehicle, trip. Publishes amb.prealert.created.v1, amb.trip.completed.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                                    |
|-----------|--------------------------------------------------------------------------------------------------------|
| TC-AMB-01 | Given a vehicle with expired fitness certificate, when dispatching, then it is not selectable.         |
| TC-AMB-02 | Given a dispatched trip, when the crew marks en route, then the ER board shows the pre-alert with ETA. |
| TC-AMB-03 | Given a closed trip of 18 km, when billed, then charges follow the distance tariff.                    |
