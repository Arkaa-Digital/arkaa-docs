# Arkaa HMS — Module Specs 2: Clinical Core and Front Office

Dec 4, 2026 · @Pramod

These eight modules carry a patient from first contact to discharge: who the clinicians are, who the patient is, each visit, every order, appointments, OPD, inpatient care and emergency. They use the template described in Specs 1; field-level detail is in the Data Dictionary workbook.

## PRC — Practitioner registry

The list of doctors and other clinicians with their qualifications, council registration, specialties, facilities and clinical privileges. Notes, prescriptions, orders and surgery can only be signed by a valid practitioner. Service practitioner-service, schema practitionerservice. Phase 1.

### Screens

| Code    | Screen                              | Users                      | What they do                                                                                                                                              |
|---------|-------------------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| PRC-S01 | Practitioner List                   | Medical administration, HR | Search by name, specialty, department, status; credential expiry warnings                                                                                 |
| PRC-S02 | Practitioner Profile and Privileges | Medical administration     | Qualifications, council and number, HPR ID, specialties, consultation fees per type, facilities, privileges, signature, schedule link, revenue-share rule |

### Workflows

**Credential a new doctor**

1.  Medical administration creates the profile: name, gender, qualifications, council (NMC or state council), registration number and validity, HPR ID (ABDM Healthcare Professionals Registry) if available.

2.  Uploads certificates (FIL); credentialing committee approval recorded (HUB task).

3.  Grants privileges: general (admit, prescribe, order, discharge) and procedural (named procedures/OT grades), each with an expiry.

4.  Links to IAM user and HR employee (or marks as visiting consultant).

5.  Sets consultation fees per visit type and payer (used by BILL) and revenue-share rule (BILL-S14).

6.  Status ACTIVE; appears in appointment and order screens.

### Business rules

- **BR-PRC-01** Council registration number and council are mandatory for doctors; uniqueness per council.

- **BR-PRC-02** Expired registration or privilege blocks the related actions (signing, admitting, operating) and alerts medical administration 30 days before expiry.

- **BR-PRC-03** Prescriptions print the doctor's name, qualification and registration number (statutory).

- **BR-PRC-04** A surgeon can only be booked as primary surgeon for procedures within their privileges (OT).

- **BR-PRC-05** Visiting consultants have the same credential checks; their payouts follow the revenue-share rule.

- **BR-PRC-06** Practitioners are deactivated, never deleted; signed records keep their name.

### Data and events

Tables: practitioner_master, practitioner_facility_map (department, privileges, fees reference). Publishes prc.practitioner.activated.v1, prc.practitioner.deactivated.v1, prc.credential.expiring.v1. Consumes hr.employee.created.v1.

### Reports

Credential expiry report, practitioners by specialty and facility, privileges matrix (for NABH HRM standard).

### Edge cases

- Doctor works in two departments: one practitioner, two facility/department mappings, separate fees.

- Junior resident: can write notes and orders that need co-signature by a consultant (requires_cosign).

- Registration renewal pending: temporary 30-day extension by medical superintendent, audited.

### Acceptance tests

| ID        | Given / When / Then                                                                                                     |
|-----------|-------------------------------------------------------------------------------------------------------------------------|
| TC-PRC-01 | Given a doctor whose registration expired yesterday, when they sign a prescription, then it is blocked with the reason. |
| TC-PRC-02 | Given a resident marked requires_cosign, when they sign a note, then it stays pending until a consultant co-signs.      |
| TC-PRC-03 | Given a surgeon without privilege for "Total knee replacement", when booked as primary surgeon, then OT refuses.        |
| TC-PRC-04 | Given registration expiring in 30 days, when the daily job runs, then medical administration is alerted.                |

## PAT — Patient master (MPI), registration, duplicates and merge

One record per person, identified by UHID: demographics, contacts, address, identifiers (ABHA, Aadhaar, passport, PAN), flags, relations and documents. Registration is the first screen most hospitals judge Arkaa by, so it must finish in under 60 seconds. Service patient-service, schema patientservice. Phase 1.

### Screens

| Code    | Screen                         | Users                          | What they do                                                                                                                 |
|---------|--------------------------------|--------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| PAT-S01 | Patient Registration Drawer    | Front office                   | New / edit patient with the finalised field set; duplicate check; optional fee and visit creation                            |
| PAT-S02 | Patient Banner                 | All clinical and billing users | Name, UHID, age/sex, encounter, bed, payer, flags                                                                            |
| PAT-S03 | Patient Search                 | All staff                      | Search by UHID, mobile, name + DOB/age, Aadhaar (last 4 + blind index), ABHA, IP number                                      |
| PAT-S04 | Duplicate Review and Merge     | MRD                            | Review suspected duplicates; merge with approval                                                                             |
| PAT-S05 | Patient List                   | Front office                   | All / UHID / Mobile / Aadhaar search, filters (date, gender, VIP, MLC, emergency), import, export; Ctrl+N new, Ctrl+K search |
| PAT-S06 | Patient Details Drawer         | Front office, MRD              | Full profile, visits, documents, relations, change history                                                                   |
| PAT-S07 | Patient Bulk Import            | Tenant admin                   | CSV import from legacy system with validation report and duplicate check                                                     |
| PAT-S08 | Registration Card / Slip Print | Front office                   | Card with UHID barcode/QR; slip with fee and visit                                                                           |
| PAT-S09 | Patient Selector               | All modules                    | Shared lookup component used by every module                                                                                 |
| PAT-S10 | Self-registration Kiosk        | Patients                       | Mobile OTP, ABHA Scan & Share or form; prints token                                                                          |

### Registration fields (finalised)

| Section             | Fields                                                                                                                                                           | Key rules                                                                                        |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Identity            | Title, first name\*, middle name, last name, date of birth or age (years/months/days), gender\*, marital status, relation type and relation name (S/o, D/o, W/o) | Age computes DOB as estimated (dob_estimated = true); gender has no default                      |
| Contact             | Primary mobile\* (10 digits, starts 6–9), secondary mobile, email, guardian name/relation/mobile                                                                 | Primary mobile triggers duplicate check; guardian mandatory if age \< 18                         |
| Present address     | House no., street, area, village, taluk, district, state, pincode, country                                                                                       | Pincode auto-fills district/state; country default India                                         |
| Permanent address   | Same fields, "same as present" checkbox                                                                                                                          | Copies present address when ticked                                                               |
| Identifiers         | Aadhaar, passport, PAN, ABHA number/address                                                                                                                      | Aadhaar Verhoeff check, stored encrypted, shown masked; passport mandatory for foreign nationals |
| Demographics        | Blood group, mother tongue, nationality, religion, caste category (optional, sensitive), occupation, employer, corporate id, employee id                         | Corporate id links to a payer/corporate tariff                                                   |
| Clinical flags      | VIP, MLC, emergency, allergies, medical history                                                                                                                  | Allergies seed EMR allergy list; MLC needs photo                                                 |
| Photo and documents | Photo (JPEG ≤ 200 KB, mandatory if MLC), documents repeater (PDF/JPG/PNG ≤ 2 MB each)                                                                            | Stored through FIL                                                                               |
| Fee                 | Registration fee, discount % or amount, reason, payment mode, approved by                                                                                        | Discount above cashier limit goes to the approval queue                                          |
| Visit               | Create visit, consultation type, department, doctor, priority                                                                                                    | Creates OPD visit and token in the same step                                                     |

### Workflows

**Register a new patient (target \< 60 s)**

1.  Front office presses Ctrl+N; cursor starts at mobile number.

2.  On mobile entry the system searches existing patients with that mobile and shows matches (name, age, UHID). User picks one or continues.

3.  Optionally scan ABHA QR (Scan & Share) or verify ABHA by OTP: demographics fill from ABHA.

4.  Fill required fields; pincode fills district and state.

5.  On save, the duplicate check runs (below). If clean, NUM issues the UHID, the record is saved, consent captured (CON), and pat.patient.registered.v1 published.

6.  If fee applies, BILL creates the registration charge and receipt; if "create visit" is ticked, OPD visit and APT token are created.

7.  Card and slip print.

**Duplicate check**

Score candidates on: same mobile (+30), same ABHA or Aadhaar hash (+100), same normalised name (phonetic, +30), same DOB (+25) or age ± 1 year (+10), same gender (+5), same pincode (+10). Score ≥ 100 blocks save and offers "Use existing"; 60–99 warns and asks for a reason to create anyway; the pair is then queued for MRD review.

**Merge duplicates (PAT-S04)**

1.  MRD compares two records side by side and chooses the survivor and field values.

2.  Approval by a second MRD user (HUB task).

3.  Merge: survivor keeps both UHIDs (old one as alias), all modules remap references on pat.patient.merged.v1, the merged record becomes MERGED (read-only, redirects).

4.  Unmerge is possible within 30 days from the merge log.

### Business rules

- **BR-PAT-01** UHID is unique per tenant, never reused, never changes.

- **BR-PAT-02** Required: first name, gender, DOB or age, primary mobile (or guardian mobile for minors; "no mobile" allowed with reason for emergency/unknown patients).

- **BR-PAT-03** Aadhaar is optional, never mandatory for treatment; stored encrypted with a blind index; display last 4 digits only; full view only for privacy officer with reason.

- **BR-PAT-04** Unknown patients (ER) are registered as "Unknown Male/Female, approx. age" with an MLC flag option; identity updated later with audit.

- **BR-PAT-05** Name changes keep history (old names searchable).

- **BR-PAT-06** VIP and restricted flags limit visibility per IAM rules.

- **BR-PAT-07** Deceased patients: deceased_at set by IPD/ER death record; new visits blocked; records remain.

- **BR-PAT-08** Patients are never deleted; inactive status only for test records created by mistake, with approval.

### Data and events

Tables: patient_master, patient_relation, patient_flag, patient_document, patient_registration (each registration event with fee and facility), patient_duplicate_candidate, patient_merge_log. Publishes pat.patient.registered.v1, pat.patient.updated.v1, pat.patient.merged.v1. Consumes ipd.death.recorded.v1, er.death.recorded.v1.

### Reports

New registrations by day/facility/source, duplicate rate, merges, demographic profile, ABHA linkage rate (for DHIS).

### Edge cases

- Family sharing one mobile: duplicate check shows all family members; staff selects or creates new with relation.

- Newborn: registered from IPD birth with mother as guardian, name "Baby of \<mother\>"; name updated later.

- Foreign national: passport and nationality required; ABHA not offered.

- Patient refuses to share DOB: age only, estimated flag.

### Acceptance tests

| ID        | Given / When / Then                                                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| TC-PAT-01 | Given a returning patient's mobile, when typed, then their record appears before any other field is filled.                      |
| TC-PAT-02 | Given the same ABHA as an existing patient, when saving a new record, then save is blocked and the existing UHID offered.        |
| TC-PAT-03 | Given a name/DOB match score 70, when saving, then a reason is required and a review item is created.                            |
| TC-PAT-04 | Given Aadhaar 1234 5678 9012, when saved, then the list shows XXXX XXXX 9012 and the DB column is encrypted.                     |
| TC-PAT-05 | Given an MLC patient without a photo, when saving, then validation requires the photo.                                           |
| TC-PAT-06 | Given two merged records, when an old UHID is searched, then the survivor opens with all past visits.                            |
| TC-PAT-07 | Given a trained user, when registering a new patient with visit, then median time is under 60 seconds (usability test, 20 runs). |

## ENC — Encounter

Every contact between a patient and the hospital is an encounter: OP visit, IP admission, emergency visit, day care, teleconsult, home collection. Clinical and billing records point to the encounter, so it is the shared key across modules. Care episodes group encounters for long treatments (chemotherapy, dialysis, pregnancy). Service encounter-service, schema encounterservice. Phase 1. No screens of its own; OPD, IPD, ER, DCU and TEL create and close encounters.

### Workflows

**Encounter lifecycle**

1.  A module creates the encounter with type (OP, IP, ER, DAYCARE, TELE, HOME), patient, facility, department, attending practitioner, payer class.

2.  Status PLANNED (booked) → ARRIVED → IN_PROGRESS → FINISHED or CANCELLED.

3.  Conversions: an ER or OP encounter that leads to admission links to the new IP encounter (parent_encounter_id), so orders and charges can be carried over.

4.  Encounters are closed by the owning module (OP: consult completed; IP: discharge completed).

### Business rules

- **BR-ENC-01** Every order, note, charge and result references exactly one encounter.

- **BR-ENC-02** Only one open IP encounter per patient at a time; any number of OP encounters.

- **BR-ENC-03** Encounter payer class (cash, insurance, corporate, scheme) is set at start and can change with audit; BILL reprices unbilled charges.

- **BR-ENC-04** A finished encounter accepts late results and notes as addenda but not new orders (except via "reopen" with permission, within cfg:enc.reopen_hours, default 72).

- **BR-ENC-05** OP encounters with no activity are auto-closed at day end per cfg:enc.op_autoclose.

### Data and events

Tables: encounter, care_episode. Publishes enc.encounter.started.v1, enc.encounter.finished.v1, enc.encounter.payer-changed.v1. Consumed by EMR, ORD, BILL, ABDM (care context), RPT.

### Edge cases

- Patient admitted from OPD: OP encounter finishes, IP encounter opens with link; OP charges stay on the OP bill unless policy moves them to IP (cfg:bill.carry_op_to_ip).

- Duplicate patients merged: encounters move to survivor on merge event.

### Acceptance tests

| ID        | Given / When / Then                                                                                                   |
|-----------|-----------------------------------------------------------------------------------------------------------------------|
| TC-ENC-01 | Given an open IP encounter, when a second admission is attempted, then it is refused.                                 |
| TC-ENC-02 | Given an ER visit converted to admission, when the IP chart opens, then ER orders and notes show via the link.        |
| TC-ENC-03 | Given payer changed from cash to insurance, when saved, then unbilled charges are repriced and the change is audited. |
| TC-ENC-04 | Given a finished OP encounter, when a result arrives the next day, then it attaches and the doctor is notified.       |

## ORD — Orders contract

The common order envelope used by every module that fulfils orders (lab, radiology, procedures, diet, physiotherapy, consults, nursing). EMR places orders; fulfilling modules accept, perform and complete them; BILL charges them. Service order-service, schema orderservice. Phase 1.

### Screens

| Code    | Screen          | Users                          | What they do                                                                                                                                                 |
|---------|-----------------|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ORD-S01 | Orderable Items | Tenant admin, department heads | Catalogue of everything that can be ordered: code, name, type, fulfilling department, specimen/modality, linked service (price), instructions, prerequisites |

### Workflows

**Order lifecycle**

1.  Doctor or nurse (by protocol) places an order in EMR-S05 against the encounter: items, priority (ROUTINE, URGENT, STAT), clinical notes, scheduled time.

2.  ORD validates (patient, encounter open, item active, duplicates within cfg:ord.duplicate_window_hours), stores service_order + items, and publishes ord.order.placed.v1.

3.  BILL creates charges (charge on order or charge on completion per item setting); for cash OP patients payment may be required before performing (cfg:ord.prepay_required_op).

4.  Fulfilling module accepts the item (ACCEPTED), performs (IN_PROGRESS), completes (COMPLETED) and attaches results.

5.  Cancel: before performing, by orderer or department with reason; BILL reverses charges.

### Item status

ORDERED → ACCEPTED → IN_PROGRESS → COMPLETED; or CANCELLED / REJECTED (with reason, e.g. sample not received). Module-specific detail (sample collected, received) lives in the fulfilling module.

### Business rules

- **BR-ORD-01** Each orderable item maps to one fulfilling department and one billable service.

- **BR-ORD-02** Duplicate check warns for the same item within the window; STAT orders skip the prompt but are logged.

- **BR-ORD-03** Orders by non-prescribers (nurse protocol, verbal orders) need co-sign by a doctor within 24 hours; overdue co-signs show on the doctor worklist.

- **BR-ORD-04** Completed items cannot be cancelled; corrections are done by the fulfilling module (amend result) or BILL (credit).

- **BR-ORD-05** Order sets (EMR) expand into individual items, each with its own status.

- **BR-ORD-06** Turnaround time is measured from order to completion per priority and shown on dashboards.

### Data and events

Tables: orderable_item_master, service_order, service_order_item. Publishes ord.order.placed.v1, ord.item.status-changed.v1, ord.order.cancelled.v1. Consumes status events from LAB, RAD, OT and others.

### Edge cases

- Order placed for a discharged patient (late): refused; reopen the encounter or order on a new OP encounter.

- Item deactivated after ordering: existing orders proceed; new orders cannot select it.

- External lab (outsourced): item fulfils through a HUB connector; status updates come back by integration.

### Acceptance tests

| ID        | Given / When / Then                                                                                                  |
|-----------|----------------------------------------------------------------------------------------------------------------------|
| TC-ORD-01 | Given CBC ordered 2 hours ago, when ordered again, then a duplicate warning shows and can be overridden with reason. |
| TC-ORD-02 | Given an order cancelled before sample collection, when cancelled, then the charge is reversed.                      |
| TC-ORD-03 | Given a nurse protocol order, when 24 hours pass without co-sign, then it is overdue on the doctor worklist.         |
| TC-ORD-04 | Given an order set of 5 tests, when placed, then 5 items exist each with its own status.                             |

## APT — Appointments and queue

Doctor schedules, slot booking from counter, phone, portal and WhatsApp, token queues per doctor or counter, ABDM Scan & Share check-in, and TV display boards. Service appointment-service, schema appointmentservice. Phase 1.

### Screens

| Code    | Screen               | Users                     | What they do                                                                                                                        |
|---------|----------------------|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| APT-S01 | Doctor Schedules     | Front office lead, admin  | Weekly templates per doctor and location: sessions, slot length, max patients, overbooking, teleconsult slots; leave and exceptions |
| APT-S02 | Appointment Booking  | Front office, call centre | Find slot by doctor/department/date; book, reschedule, cancel; new vs follow-up                                                     |
| APT-S03 | Appointment Day List | Front office, doctors     | Today's appointments by doctor with status; check-in; no-show marking                                                               |
| APT-S04 | Token Console        | Front office, nurse       | Call next, skip, recall, transfer token; counter or cabin selection                                                                 |
| APT-S05 | Queue Display Board  | Waiting area TV           | Current and next tokens per doctor/counter with audio call (configurable language)                                                  |

### Workflows

**Book and check in**

1.  Staff or patient chooses doctor and date; available slots shown (schedule minus bookings, leave, holidays).

2.  Booking captures patient (existing or quick-create with name + mobile), visit type (new, follow-up, review), source (counter, phone, portal, WhatsApp, kiosk).

3.  Confirmation via NTF; reminder 24 h and 2 h before (rules).

4.  On arrival: check-in at counter or kiosk, or Scan & Share (patient scans hospital QR in ABHA app; demographics arrive; token issued).

5.  Check-in creates the OPD visit (and fee if not prepaid) and a token number for the doctor's queue.

6.  Doctor or nurse calls tokens from the console; display board and audio announce.

### Business rules

- **BR-APT-01** No double booking of a slot unless overbooking is enabled for that session (max overbook_count).

- **BR-APT-02** Follow-up free window: if the last paid consultation with the same doctor is within cfg:apt.free_followup_days (default 7), the fee is waived automatically.

- **BR-APT-03** Doctor leave added after bookings: affected patients are listed for rescheduling and notified.

- **BR-APT-04** No-show is marked automatically cfg:apt.noshow_minutes (default 60) after the slot if not checked in.

- **BR-APT-05** Token numbering per doctor per session starts at 1; priority tokens (senior citizen, emergency, VIP) can jump the queue with a reason.

- **BR-APT-06** Online booking can require prepayment (cfg:apt.online_prepay); cancellations refund per policy.

- **BR-APT-07** Display boards show token numbers and first names only (privacy setting may hide names fully).

### Data and events

Tables: doctor_schedule, doctor_schedule_exception, appointment_slot, appointment, queue_token, queue_counter_master. Lifecycle: appointment BOOKED → CHECKED_IN → IN_CONSULT → COMPLETED; BOOKED → NO_SHOW / CANCELLED / RESCHEDULED. Publishes apt.appointment.booked.v1, apt.appointment.checked-in.v1, apt.appointment.cancelled.v1, apt.token.called.v1.

### Reports

Bookings by source, no-show rate per doctor, average waiting time (check-in to call), slot utilisation, follow-up compliance.

### Edge cases

- Doctor runs late: "Doctor delayed by N minutes" banner on board and optional SMS to waiting patients.

- Walk-in without appointment: token in the walk-in queue, interleaved by rule (e.g. 1 walk-in after every 3 appointments).

- Same patient booked twice same day same doctor: blocked with the existing booking shown.

### Acceptance tests

| ID        | Given / When / Then                                                                                                        |
|-----------|----------------------------------------------------------------------------------------------------------------------------|
| TC-APT-01 | Given a fully booked session without overbooking, when another booking is attempted, then it is refused.                   |
| TC-APT-02 | Given a paid consult 5 days ago, when a follow-up is booked with the same doctor, then the fee is zero.                    |
| TC-APT-03 | Given Scan & Share at the entrance, when the patient shares, then a token prints and the patient is matched or registered. |
| TC-APT-04 | Given a slot at 10:00 with no check-in, when 11:00 passes, then it is marked No-show.                                      |
| TC-APT-05 | Given doctor leave added for tomorrow, when saved, then the 8 affected patients are listed and notified.                   |

## OPD — Outpatient

The outpatient visit from creation to completion: visit and fee, vitals at the nursing station, doctor worklist, consultation (EMR), orders, prescription, referral and follow-up. Service opd-service, schema opdservice. Phase 1.

### Screens

| Code    | Screen              | Users                 | What they do                                                                                                       |
|---------|---------------------|-----------------------|--------------------------------------------------------------------------------------------------------------------|
| OPD-S01 | OP Visit Creation   | Front office          | Create visit for a registered patient: department, doctor, visit type, payer, fee collection, token                |
| OPD-S02 | Doctor OPD Worklist | Doctors               | Today's patients by status (waiting, vitals done, in consult, completed, results pending); call next; open consult |
| OPD-S03 | Vitals Station      | Nurses                | Height, weight, BMI, temperature, pulse, BP, SpO2, RR, pain score, blood sugar; flags abnormal values              |
| OPD-S04 | Referrals           | Doctors, front office | Internal referral to another doctor/department (same or later day) and external referral letters                   |

### Workflows

**OP visit end to end**

1.  Visit created (directly or by appointment check-in); fee billed per doctor, visit type and payer; free follow-up applied when eligible; token issued.

2.  Nurse records vitals; abnormal values (e.g. SBP ≥ 180, SpO2 \< 92) are highlighted and the doctor worklist shows a red flag.

3.  Doctor calls the token, opens the consultation (EMR-S02): complaints, history, examination, diagnosis, orders, prescription, advice, follow-up date.

4.  Doctor signs; prescription prints or goes to the patient by WhatsApp; orders go to lab/radiology/pharmacy; follow-up appointment suggested.

5.  Patient goes to billing for ordered services (if prepay), then to lab/pharmacy.

6.  Visit status COMPLETED; encounter finishes when the doctor marks done (results can still attach).

### Business rules

- **BR-OPD-01** One active visit per patient per doctor per day; a second requires reason.

- **BR-OPD-02** Visit fee depends on doctor, visit type (new, follow-up, review, emergency, teleconsult), time (after-hours surcharge), and payer tariff.

- **BR-OPD-03** Consultation cannot be signed without at least one diagnosis or a "provisional" entry (cfg:opd.require_diagnosis).

- **BR-OPD-04** Vitals entered outside physiological limits are rejected (e.g. pulse \> 300); suspicious values need confirmation.

- **BR-OPD-05** Internal referrals create a new visit for the referred doctor; fee per referral policy (cfg:opd.referral_fee).

- **BR-OPD-06** Admission advice from OPD creates an IPD admission request with estimate.

### Data and events

Tables: opd_visit, opd_vitals, opd_referral. Publishes opd.visit.started.v1, opd.visit.completed.v1, opd.vitals.recorded.v1, opd.admission.advised.v1. Consumes apt.appointment.checked-in.v1.

### Reports and KPIs

OP footfall by department/doctor/hour, new vs follow-up ratio, waiting time (check-in → vitals → consult), consultation duration, conversion to admission, revenue per visit.

### Edge cases

- Doctor absent after check-in: patients transferred to another doctor in the department with consent; fee difference handled.

- Patient leaves without consult: visit marked LEFT_WITHOUT_SEEN; refund per policy.

- Results not ready at consult: "results pending" state; doctor reviews later from worklist and messages the patient.

### Acceptance tests

| ID        | Given / When / Then                                                                                            |
|-----------|----------------------------------------------------------------------------------------------------------------|
| TC-OPD-01 | Given a checked-in patient, when the nurse saves BP 190/110, then the doctor worklist shows a red BP flag.     |
| TC-OPD-02 | Given a consultation with no diagnosis, when signing, then it is blocked (setting on).                         |
| TC-OPD-03 | Given a visit after 20:00, when billed, then the after-hours fee applies.                                      |
| TC-OPD-04 | Given admission advised, when signed, then an admission request with estimate appears in IPD-S01.              |
| TC-OPD-05 | Given 100 visits a day, when the KPI report runs, then waiting time and consult duration per doctor are shown. |

## IPD — Inpatient, ADT, bed board and the 30-minute discharge

Admission, bed allocation, transfers, attendant passes, discharge planning, the discharge clearance lanes, the living discharge summary and death recording. The product promise lives here: discharge paperwork handed over within 30 minutes of the doctor's discharge order. Service ipd-service, schema ipdservice. Phase 1.

### Screens

| Code    | Screen                            | Users                                | What they do                                                                                                             |
|---------|-----------------------------------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| IPD-S01 | Admission Request and Estimate    | Front office, admission desk         | Request from OPD/ER/direct; procedure, expected stay, room category; cost estimate from tariff/package; deposit required |
| IPD-S02 | Bed Board                         | Admission desk, nursing              | Live grid by ward: available, occupied, reserved, cleaning, blocked; filter by type and attributes; assign/reserve       |
| IPD-S03 | Admission                         | Admission desk                       | Confirm admission: attending doctor, department, bed, payer, attendant, consent, deposit; IP number; wristband           |
| IPD-S04 | Transfers                         | Nursing, admission desk              | Bed/ward/doctor transfer with reason; ICU step-up and step-down; tariff class change                                     |
| IPD-S05 | Inpatient Census                  | All clinical, management             | Current inpatients with LOS, doctor, payer, bill amount, deposit balance, discharge status                               |
| IPD-S06 | Attendant Passes                  | Admission desk, security             | Issue/revoke attendant and visitor passes with photo and validity                                                        |
| IPD-S07 | Discharge Planning Board          | Doctors, nursing, billing, insurance | Expected discharge date per patient; tomorrow's discharges; readiness                                                    |
| IPD-S08 | Discharge Clearance Tracker       | Discharge coordinator                | Lanes with timers: clinical, pharmacy returns, billing, insurance, summary, nursing checklist                            |
| IPD-S09 | Discharge Summary Review and Sign | Doctors                              | Living AI draft with sources; edit; sign; print/share                                                                    |
| IPD-S10 | Death Recording                   | Doctors, MRD                         | Death declaration: time, cause (ICD-10 chain), MCCD form, body handover, MLC link                                        |

### Workflows

**Admission**

1.  Doctor advises admission (OPD/ER) or the desk creates a direct request; an estimate is generated from the room tariff, expected days and procedure package.

2.  Patient/attendant accepts the estimate (signed); deposit collected per cfg:ipd.min_deposit by room category and payer (cashless: pre-auth instead).

3.  Desk selects a bed on the bed board (matching category, gender, isolation needs); bed status RESERVED for up to cfg:ipd.reserve_minutes.

4.  Admission confirmed: IP number issued, IP encounter opened, bed OCCUPIED, wristband with UHID/IP barcode printed, ward nurse notified, ipd.admission.created.v1 published.

5.  BILL starts the running bill (bed, nursing, doctor visit charges by day); INS starts the pre-auth clock if cashless.

**Transfer**

1.  Request with reason and target (bed, ward, doctor).

2.  Target bed reserved; nursing handover note required (NUR SBAR).

3.  On transfer: old bed CLEANING, new bed OCCUPIED, bed charges switch at the transfer time per cfg:bill.bed_charge_rule (hourly, half-day, full-day).

**The 30-minute discharge**

Discharge is planned from day 1 and runs as parallel lanes, so nothing starts when the order is written.

1.  **Planning (from admission):** expected discharge date set by the doctor; AI keeps a living summary draft updated from notes, results and procedures (AIG).

2.  **D-1 (day before):** the board lists tomorrow's discharges; billing reviews unbilled services (BILL-S15); pharmacy prepares returns list; insurance sends the final bill draft to TPA if cashless; nursing starts the discharge checklist.

3.  **Discharge order (T0):** doctor signs the discharge order; ipd.discharge.ordered.v1 starts the lane timers.

4.  **Lanes in parallel:**

    - Clinical: doctor reviews and signs the summary (target T0 + 10 min).

    - Pharmacy: unused medicines returned and credited (target T0 + 15).

    - Billing: final bill generated and settled or sent for final authorisation (cash target T0 + 20).

    - Insurance: final authorisation request sent (IRDAI 3-hour clock; Arkaa target T0 + 20 for submission).

    - Nursing: checklist complete — lines removed, education given, belongings returned.

5.  **Handover (target ≤ T0 + 30 for cash patients):** summary, bill, receipts, prescriptions, follow-up appointment printed or sent by WhatsApp; gate pass issued; bed CLEANING; ipd.discharge.completed.v1.

Each lane turns amber at 80% of target and red at 100%, notifying the lane owner and discharge coordinator. Cashless discharges complete when the payer approves; the board shows the IRDAI clock.

**Death**

Doctor records time and cause of death (immediate, antecedent, underlying — ICD-10), MLC link if any; MCCD (Form 4/4A) generated; MRD statutory register updated; billing finalises; body handover recorded with receiver ID.

### Business rules

- **BR-IPD-01** One active admission per patient (ENC rule); bed must match ward gender policy and isolation needs.

- **BR-IPD-02** Admission without deposit or pre-auth requires an approver (IPD.ADMISSION.WAIVE_DEPOSIT) — emergency admissions always allowed.

- **BR-IPD-03** Bed charges follow cfg:bill.bed_charge_rule; ICU and ward charges never overlap for the same hours.

- **BR-IPD-04** Discharge completion requires: signed summary, final bill settled or authorised, pharmacy returns closed, nursing checklist done. A lane can be overridden by a permission holder with reason (e.g. DAMA).

- **BR-IPD-05** Discharge types: routine, DAMA/LAMA (signed form required), referred out, absconded, death. Each has its own required documents.

- **BR-IPD-06** Discharge summary contents (minimum, per NABH): reason for admission, significant findings, diagnosis, procedures, condition at discharge, medications, follow-up, when to seek urgent care, doctor's name and signature.

- **BR-IPD-07** Summary amendments after signing create a new version and notify the patient if already shared.

- **BR-IPD-08** MLC admissions require police intimation recorded (ER MLC register) before discharge.

- **BR-IPD-09** Attendant passes are limited to cfg:ipd.max_attendants per patient (ICU 1, ward 2 default).

### Data and events

Tables: admission_request, admission, bed_occupancy, patient_transfer, attendant_pass, discharge_plan, discharge_summary, death_record.

Lifecycles: admission ADMITTED → DISCHARGE_PLANNED → DISCHARGE_ORDERED → DISCHARGED; discharge summary LIVING_DRAFT → READY_FOR_REVIEW → SIGNED → AMENDED.

Publishes ipd.admission.created.v1, ipd.bed.assigned.v1, ipd.bed.released.v1, ipd.transfer.completed.v1, ipd.discharge.planned.v1, ipd.discharge.ordered.v1, ipd.discharge.completed.v1, ipd.death.recorded.v1. Consumes lane completion events from BILL, PHR, INS, NUR.

### Reports and KPIs

Bed occupancy %, ALOS by department, discharge TAT (order → handover) by lane with the 30-minute compliance rate, discharges before noon %, readmission within 30 days, DAMA rate, mortality rate, census by payer.

### Edge cases

- Insurance approval delayed beyond the IRDAI 3 hours: board shows the breach; patient can leave per IRDAI rules without paying the disputed amount; follow-up with the payer.

- Patient wants to leave against advice at night: DAMA flow with form; lanes run in fast mode.

- Bill dispute at the counter: billing lane stays red; summary and medicines can still be handed over by policy.

- Mother and newborn: baby admitted as a linked encounter with its own UHID; discharge together.

### Acceptance tests

| ID        | Given / When / Then                                                                                                                                                                        |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TC-IPD-01 | Given a private-room request, when the bed board opens, then only available private beds matching gender show.                                                                             |
| TC-IPD-02 | Given a ward-to-ICU transfer at 14:00, when billed, then ward charges stop and ICU charges start per bed rule with no overlap.                                                             |
| TC-IPD-03 | Given a cash patient with planning done, when the discharge order is signed, then all lanes can finish and handover is recorded within 30 minutes in a timed drill (10 runs, median ≤ 30). |
| TC-IPD-04 | Given the billing lane at 16 minutes of a 20-minute target, when the timer passes 80%, then the lane turns amber and the cashier is notified.                                              |
| TC-IPD-05 | Given an unsigned summary, when discharge completion is attempted, then it is blocked unless overridden with reason.                                                                       |
| TC-IPD-06 | Given a death recorded, when saved, then MCCD prints, PAT marks deceased and MRD register receives the entry.                                                                              |
| TC-IPD-07 | Given a signed summary amended, when saved, then version 2 exists and the patient gets the updated copy.                                                                                   |

## ER — Emergency and MLC

Emergency registration in seconds, triage, the ER board, unknown patients, resuscitation documentation, disposition (admit, discharge, refer, death) and the medico-legal case (MLC) register with police intimation. Service emergency-service, schema emergencyservice. Phase 2.

### Screens

| Code   | Screen                     | Users                       | What they do                                                                                                                                              |
|--------|----------------------------|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| ER-S01 | ER Registration and Triage | ER front desk, triage nurse | Quick registration (name or Unknown, approximate age, gender, arrival mode); triage level, vitals, chief complaint, MLC flag                              |
| ER-S02 | ER Board                   | ER doctors and nurses       | All ER patients by triage colour, bed, time since arrival, doctor, pending orders/results, disposition                                                    |
| ER-S03 | MLC Register               | ER doctor, MRD              | MLC number, type (RTA, assault, burns, poisoning, etc.), police station, intimation time, officer, injury details, body diagram, sample/evidence handover |

### Workflows

**Arrival to disposition**

1.  Patient arrives (walk-in, ambulance with AMB pre-alert, referral). Desk registers in under 30 seconds: name or "Unknown", approximate age, gender; ER encounter opens; no payment needed first.

2.  Triage nurse assigns level (5-level, e.g. red/orange/yellow/green/blue or ESI-based per cfg:er.triage_scale), records vitals and complaint; re-triage timers per level (red immediate, orange 10 min, yellow 30, green 60, blue 120).

3.  Doctor assessment, orders (STAT), procedures, resuscitation notes (code event log with times and drugs).

4.  If MLC: doctor marks MLC; MLC number issued; police intimation recorded (time, station, mode); injury certificate later.

5.  Disposition: admit (IPD request), discharge with advice, refer out (with summary), LAMA/DAMA, death (death recording), brought dead.

6.  ER bill is generated after stabilisation; emergency treatment is never delayed for payment.

### Business rules

- **BR-ER-01** Emergency care must not be withheld for payment or documents (Clinical Establishments rules); billing comes after stabilisation.

- **BR-ER-02** Every ER patient has a triage level within 10 minutes of arrival; overdue triage shows red on the board.

- **BR-ER-03** MLC cases: police intimation is mandatory and time-stamped; MLC flag cannot be removed except by the medical superintendent with reason.

- **BR-ER-04** Unknown patients get a unique temporary name ("Unknown Male 2026-12-04 \#3"); identity update keeps history and is audited.

- **BR-ER-05** Brought-dead and deaths within 24 hours of arrival are MLC by default per cfg:er.death_mlc_default.

- **BR-ER-06** ER length of stay above cfg:er.max_los_hours (default 6) alerts the ER in-charge.

### Data and events

Tables: emergency_visit (triage, times, disposition), mlc_register. Publishes er.visit.triaged.v1, er.disposition.recorded.v1, er.mlc.registered.v1, er.death.recorded.v1. Consumes amb.prealert.created.v1.

### Reports and KPIs

Door-to-triage, door-to-doctor, door-to-disposition times; triage mix; LAMA rate; MLC register (statutory); ER mortality; ER to admission conversion.

### Edge cases

- Mass casualty: "disaster mode" allows bulk unknown registrations with tag numbers.

- Patient identified later: unknown record updated or merged into an existing UHID (PAT merge).

- Police request for records: released only via MRD record request with authorisation.

### Acceptance tests

| ID       | Given / When / Then                                                                                                             |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| TC-ER-01 | Given an unconscious patient, when registered as Unknown, then a UHID and ER encounter exist within 30 seconds without payment. |
| TC-ER-02 | Given an untriaged patient after 10 minutes, when the board refreshes, then the patient shows overdue.                          |
| TC-ER-03 | Given an MLC without police intimation, when disposition is attempted, then it is blocked.                                      |
| TC-ER-04 | Given an orange triage patient, when 10 minutes pass without doctor assessment, then the ER in-charge is alerted.               |
| TC-ER-05 | Given an Unknown patient later identified, when merged with an existing UHID, then all ER records move to that patient.         |
