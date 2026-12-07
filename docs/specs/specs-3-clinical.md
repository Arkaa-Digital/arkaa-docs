# Arkaa HMS — Module Specs 3: Clinical

Dec 4, 2026 · @Pramod

These seven modules hold the clinical work: doctors' records and orders, nursing and medication administration, surgery, critical care, day care, medical records and oncology. They follow the Specs 1 template; field detail is in the Data Dictionary workbook.

## EMR — Clinical records, CPOE and e-prescription

The doctor's workspace: patient chart and timeline, OP consultation, IP admission and progress notes, problems/diagnoses, allergies, history, computerised order entry, prescription with safety checks, clinical documents and results. Service emr-service, schema emrservice. Phase 1.

### Screens

| Code    | Screen                          | Users                      | What they do                                                                                                               |
|---------|---------------------------------|----------------------------|----------------------------------------------------------------------------------------------------------------------------|
| EMR-S01 | Patient Chart / Timeline        | Doctors, nurses            | One view of encounters, notes, results, medications, vitals trends, documents; filter by type and date                     |
| EMR-S02 | OP Consultation                 | Doctors                    | Complaints, HPI, examination, diagnosis (ICD-10), orders, prescription, advice, follow-up — template-driven                |
| EMR-S03 | Admission and Progress Notes    | Doctors                    | Admission note, daily progress (SOAP), procedure notes, consultation requests, co-sign                                     |
| EMR-S04 | Problems, Allergies and History | Doctors, nurses            | Active/resolved problems; allergies with reaction and severity; past, family, social history; immunisations                |
| EMR-S05 | Order Entry                     | Doctors, nurses (protocol) | Search orderables, order sets, priority, instructions; duplicate and prerequisite checks                                   |
| EMR-S06 | Prescription Writer             | Doctors                    | Drug search (generic/brand/formulary), dose, route, frequency, duration, instructions in patient's language; safety checks |
| EMR-S07 | Clinical Documents              | Doctors, MRD               | Scanned and external documents, consent forms, referral letters                                                            |
| EMR-S08 | Results Viewer                  | Doctors, nurses            | Lab and radiology results with ranges, trends, cumulative view; acknowledge results                                        |
| EMR-S09 | Note Templates and Order Sets   | Department heads, admin    | Templates per specialty; favourites; order sets (e.g. "Chest pain workup")                                                 |

### Workflows

**OP consultation (target ≤ 3 minutes with a template)**

1.  Doctor opens the patient from the worklist; last visit summary, vitals, allergies and active problems show.

2.  Picks specialty template; quick-picks complaints and findings; free text and voice dictation supported.

3.  Adds diagnosis (search ICD-10 or favourites; provisional/final).

4.  Orders tests (order sets) and writes the prescription; repeat previous prescription in one click.

5.  Safety checks run on sign; doctor resolves or overrides with reason.

6.  Signs: prescription PDF with doctor's registration number; orders sent; follow-up booked.

**Prescription safety checks**

- Drug–allergy (incl. class, e.g. penicillins) — hard stop, override needs reason.

- Drug–drug interaction by severity (major blocks with override, moderate warns).

- Duplicate therapy (same generic or class).

- Dose range by age/weight; paediatric dose by weight required under 12 years.

- Renal/hepatic caution if latest creatinine/eGFR flags (from LAB).

- Pregnancy/lactation category where recorded.

- Schedule H1/X/NDPS: prescription requirements (quantity, duration limits).

**Result acknowledgement**

New results land in the doctor's inbox; abnormal ones flagged, critical ones also alert (NTF). The doctor acknowledges; unacknowledged abnormal results after cfg:emr.ack_hours escalate to the department head.

### Business rules

- **BR-EMR-01** Only practitioners with valid privileges sign notes, orders and prescriptions (PRC).

- **BR-EMR-02** Signed notes are immutable; changes are addenda or amendments with reason, showing original and change.

- **BR-EMR-03** Allergies: "No known allergies" must be an explicit entry; blank means "not assessed" and shows as a warning.

- **BR-EMR-04** Prescriptions comply with NMC rules: generic names written (brand optional in brackets), legible print, doctor details.

- **BR-EMR-05** Verbal orders entered by nurses need doctor co-sign within 24 hours (ORD rule).

- **BR-EMR-06** Sensitive notes (psychiatry, HIV, de-addiction) are marked restricted and visible only to the care team.

- **BR-EMR-07** Drafts auto-save every 10 seconds; unsigned notes older than 24 hours appear on the doctor's pending list.

### Data and events

Tables: clinical_note, note_template_master, problem_diagnosis, allergy, medical_history, prescription, prescription_item, order_set_master, clinical_document. Lifecycles: prescription DRAFT → SIGNED → DISPENSED; clinical note DRAFT → SIGNED → AMENDED.

Publishes emr.prescription.signed.v1, emr.allergy.recorded.v1, emr.diagnosis.recorded.v1, emr.note.signed.v1. Consumes pat.patient.registered.v1 (allergies from registration), lab.result.verified.v1, rad.report.signed.v1, phr.dispensation.completed.v1.

### Integrations

ABDM M2 (OP consultation and prescription as FHIR records linked to care contexts), drug interaction knowledge base (licensed or open source, versioned in MDM), voice-to-text (optional, through AIG).

### Edge cases

- Doctor writes for the wrong patient: note can be "entered in error" (struck through, kept, audited) and rewritten on the right patient.

- Interaction knowledge base unavailable: prescribing continues with a banner "interaction check unavailable" and logs it.

- Drug out of stock: pharmacy stock indicator shown; substitution by pharmacist needs doctor approval (PHR).

### Acceptance tests

| ID        | Given / When / Then                                                                                                           |
|-----------|-------------------------------------------------------------------------------------------------------------------------------|
| TC-EMR-01 | Given a penicillin allergy, when amoxicillin is prescribed, then a hard stop appears and override needs a reason.             |
| TC-EMR-02 | Given a 6-year-old with weight 20 kg, when paracetamol 1 g is entered, then the dose-range check blocks it.                   |
| TC-EMR-03 | Given a signed note, when the doctor edits it, then an amendment with reason is created and the original remains visible.     |
| TC-EMR-04 | Given a follow-up patient, when "repeat prescription" is used, then previous drugs load with safety checks re-run.            |
| TC-EMR-05 | Given an abnormal result unacknowledged for 24 hours, when the job runs, then the department head is notified.                |
| TC-EMR-06 | Given a template, when a trained doctor completes a routine consult, then median time is ≤ 3 minutes (20-run usability test). |

## NUR — Nursing and eMAR

Ward nursing: dashboard, admission and risk assessments, vitals and intake/output charts, early warning score, electronic medication administration record (eMAR) with barcode checks, care plans, shift handover (SBAR), ward indents and the nursing discharge checklist. Service nursing-service, schema nursingservice. Phase 2 (vitals and discharge checklist pulled into Phase 1 for the discharge lanes).

### Screens

| Code    | Screen                           | Users                  | What they do                                                                                                                    |
|---------|----------------------------------|------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| NUR-S01 | Ward Dashboard                   | Ward nurses, in-charge | Beds with patient, due medications, due vitals, EWS colour, pending orders, falls/pressure risk, expected discharges            |
| NUR-S02 | Nursing Assessments              | Nurses                 | Admission assessment, fall risk (Morse), pressure ulcer risk (Braden), pain, nutrition screening, restraint, vulnerable patient |
| NUR-S03 | Vitals and Intake-Output Chart   | Nurses                 | Scheduled vitals, I/O by shift, fluid balance, graphs; EWS auto-calculated                                                      |
| NUR-S04 | Medication Administration (eMAR) | Nurses                 | Due list from prescriptions; scan wristband and drug; give, hold, refuse, missed with reason; PRN with effect check             |
| NUR-S05 | Care Plans                       | Nurses                 | Nursing diagnoses, goals, interventions, evaluation                                                                             |
| NUR-S06 | Shift Handover (SBAR)            | Nurses                 | Situation, background, assessment, recommendation per patient; acknowledged by receiving nurse                                  |
| NUR-S07 | Nursing Discharge Checklist      | Nurses                 | Lines/catheters removed, education given, belongings returned, medicines explained, transport                                   |
| NUR-S08 | Ward Indents                     | Nurses                 | Request drugs and consumables from pharmacy/stores for the ward or a patient                                                    |

### Workflows

**Medication round (eMAR)**

1.  Signed IP prescriptions create a schedule (e.g. TDS at 08:00, 14:00, 20:00 per cfg:nur.frequency_times).

2.  The due list shows medications due in the next hour per patient; overdue items turn red after 30 minutes.

3.  Nurse scans the wristband and the drug barcode ("5 rights" check: patient, drug, dose, route, time).

4.  Records given (time, dose, site), held, refused or not available, with reason.

5.  High-alert drugs (insulin, heparin, potassium chloride, opioids) need a second nurse witness.

6.  Administration posts nur.medication.administered.v1 (billing charges by administration where cfg:bill.charge_on_administration).

**Early warning score**

Each vitals set computes NEWS2 (or paediatric PEWS); score ≥ 5 or any single parameter 3 triggers nur.ews.triggered.v1 → alert to doctor on duty and rapid response team at ≥ 7.

### Business rules

- **BR-NUR-01** Medication cannot be recorded as given without patient wristband match (override with reason when barcode unavailable, audited).

- **BR-NUR-02** Doses outside ± 60 minutes of the scheduled time are "late" and reported (high-alert ± 30).

- **BR-NUR-03** High-alert medications need independent double-check by a second nurse.

- **BR-NUR-04** Fall and pressure risk reassessment every 24 hours and after transfer or condition change.

- **BR-NUR-05** Handover must be acknowledged by the receiving nurse before the outgoing nurse signs off.

- **BR-NUR-06** Fluid balance auto-totals per shift and 24 hours (from 08:00 default).

- **BR-NUR-07** Nursing discharge checklist must be complete before IPD marks discharge completed.

### Data and events

Tables: nursing_assessment, vitals_chart, intake_output, medication_administration, care_plan, shift_handover, discharge_checklist. Publishes nur.medication.administered.v1, nur.ews.triggered.v1, nur.checklist.completed.v1. Consumes emr.prescription.signed.v1, ipd.admission.created.v1, ipd.transfer.completed.v1, ipd.discharge.ordered.v1.

### Reports and KPIs (NABH nursing indicators)

Medication errors and near misses, missed/late doses %, patient falls per 1,000 patient-days, pressure ulcer incidence, EWS response time, nurse-to-patient ratio by shift, handover compliance.

### Edge cases

- Doctor changes a dose mid-day: future doses update; doses already given remain; nurse sees "changed" marker.

- Patient off-ward (OT, radiology) at dose time: mark "patient unavailable", reschedule.

- Barcode printer down: manual verification with two-nurse check and reason.

### Acceptance tests

| ID        | Given / When / Then                                                                                                         |
|-----------|-----------------------------------------------------------------------------------------------------------------------------|
| TC-NUR-01 | Given a wrong patient's wristband scanned, when giving a dose, then the system blocks with a mismatch alert.                |
| TC-NUR-02 | Given insulin due, when the nurse records it, then a second nurse witness is required.                                      |
| TC-NUR-03 | Given vitals giving NEWS2 = 7, when saved, then the duty doctor and rapid response team are alerted.                        |
| TC-NUR-04 | Given a dose 90 minutes late, when the report runs, then it appears as late with reason.                                    |
| TC-NUR-05 | Given an incomplete discharge checklist, when IPD completes discharge, then the nursing lane is red and completion blocked. |

## OT — Operation theatre

Surgery from booking to recovery: OT scheduling, pre-anaesthesia check, consents, WHO surgical safety checklist, anaesthesia record, operation note, implants with traceability, OT consumables and billing, recovery and handover. Service ot-service, schema otservice. Phase 3.

### Screens

| Code   | Screen                                  | Users                           | What they do                                                                                                                       |
|--------|-----------------------------------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| OT-S01 | OT Scheduler                            | OT coordinator, surgeons        | Calendar by theatre; book case (patient, procedure, surgeon, anaesthetist, duration, equipment, blood); emergency slots; conflicts |
| OT-S02 | WHO Surgical Safety Checklist           | OT nurse, surgeon, anaesthetist | Sign in, time out, sign out — each item ticked and signed                                                                          |
| OT-S03 | Anaesthesia Record                      | Anaesthetist                    | Pre-op assessment (ASA), plan, intra-op vitals, drugs, fluids, airway, events, reversal                                            |
| OT-S04 | Operation Note and Implants             | Surgeon                         | Procedure, findings, steps, specimens, blood loss, complications; implants with barcode, lot, expiry, sticker scan                 |
| OT-S05 | OT Team and Consents                    | OT coordinator                  | Team members and roles; surgical, anaesthesia, blood, high-risk consents (CON templates)                                           |
| OT-S06 | OT Indents                              | OT nurse                        | Consumables and drugs issued to the case; returns                                                                                  |
| OT-S07 | Pre-anaesthesia and Wheel-in Checklists | Anaesthetist, ward nurse        | PAC clearance, fasting, site marking, investigations, jewellery removed, consent verified                                          |
| OT-S08 | Room Preparation and Handover           | OT technician                   | Room cleaning, equipment check, instrument sets from CSSD (set ids)                                                                |
| OT-S09 | Recovery and Post-op Checklist          | Recovery nurse                  | Aldrete score, pain, vitals, shift-out criteria, handover to ward/ICU                                                              |
| OT-S10 | OT Billing                              | OT coordinator, billing         | Surgeon/anaesthetist/OT charges by grade and time, consumables, implants; package mapping                                          |

### Workflows

**Elective case**

1.  Surgeon books the case: procedure (coded), side/site, expected duration, theatre, equipment, blood requirement, implants.

2.  PAC done by anaesthetist (ASA grade, fitness, instructions); consents captured.

3.  Day of surgery: ward completes wheel-in checklist; patient received in pre-op.

4.  WHO checklist: **Sign in** (before induction), **Time out** (before incision — patient, site, procedure confirmed aloud by team), **Sign out** (counts of instruments, swabs, needles correct; specimen labelled).

5.  Anaesthesia record and operation note documented; implants scanned (lot, serial, expiry).

6.  Recovery: Aldrete ≥ 9 to shift out; handover to ward or ICU.

7.  Billing: OT charges, surgeon/anaesthetist fees by surgery grade, consumables from indents, implants at MRP/contract.

### Business rules

- **BR-OT-01** Incision cannot be documented before Time out is complete; Sign out before the patient leaves OT.

- **BR-OT-02** Surgeon must hold privilege for the procedure (PRC).

- **BR-OT-03** Count discrepancy at Sign out blocks closure until resolved or an X-ray decision is documented.

- **BR-OT-04** Implants must have lot/serial and expiry; expired implants are rejected.

- **BR-OT-05** Theatre double-booking is blocked; emergency cases can bump elective cases with notification to affected surgeons.

- **BR-OT-06** Instrument sets used must reference a CSSD sterilisation cycle (traceability for recall).

- **BR-OT-07** Adverse anaesthesia events are recorded and raise a QLT incident automatically.

### Data and events

Tables (outline, detailed when built): ot_booking, surgical_checklist, anaesthesia_record, operation_note, implant_usage, ot_team, ot_checklist, ot_handover, adverse_anaesthesia_event, recovery_record. Publishes ot.case.booked.v1, ot.case.started.v1, ot.case.completed.v1, ot.implant.used.v1. Consumes cssd.cycle.released.v1, ipd.admission.created.v1.

### Reports and KPIs

OT utilisation %, first-case on-time start, turnaround between cases, cancellations on the day with reasons, WHO checklist compliance %, surgical site infection rate (with QLT), unplanned return to OT, implant register.

### Edge cases

- Procedure changes during surgery: operation note records actual procedure; billing uses the actual procedure; consent addendum noted.

- Implant recall by manufacturer: implant register finds all patients with that lot.

- Case cancelled after anaesthesia induction: documented with reason; partial charges per policy.

### Acceptance tests

| ID       | Given / When / Then                                                                                      |
|----------|----------------------------------------------------------------------------------------------------------|
| TC-OT-01 | Given Time out not complete, when the incision time is entered, then it is blocked.                      |
| TC-OT-02 | Given a swab count mismatch, when Sign out is attempted, then closure is blocked until resolved.         |
| TC-OT-03 | Given an expired implant scanned, when recorded, then it is rejected.                                    |
| TC-OT-04 | Given a recalled implant lot, when the register is searched, then all patients with that lot are listed. |
| TC-OT-05 | Given OT 2 booked 10:00–12:00, when another case is booked 11:00, then a conflict is shown.              |

## ICU — Critical care

Hourly ICU flowsheets (vitals, ventilator and infusion settings, lines, drains, neurological status), device data capture through HUB, and severity scores (APACHE II, SOFA, GCS, RASS, Braden). Builds on NUR and IPD. Service icu-service, schema icuservice. Phase 3.

### Screens

| Code    | Screen        | Users                    | What they do                                                                                                                                            |
|---------|---------------|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| ICU-S01 | ICU Flowsheet | ICU nurses, intensivists | Hourly grid: vitals (device-fed or manual), ventilator mode/settings, infusions with rates, I/O, lines and drains, sedation, neuro checks; 24-hour view |
| ICU-S02 | ICU Scores    | Intensivists             | APACHE II at 24 h, daily SOFA, GCS, RASS, CPOT pain; trend charts                                                                                       |

### Workflows

**Device-fed flowsheet**

1.  Bedside monitors and ventilators send readings via the HUB device contributor (HL7 v2 / vendor gateway) every minute.

2.  ICU flowsheet shows readings at the hourly mark as "unvalidated".

3.  Nurse validates (accepts or corrects with reason) each hour; only validated values become part of the record.

4.  Out-of-range values trigger alerts per patient-specific limits.

**Daily rounds**

Intensivist reviews scores, ventilation weaning readiness, line days (CLABSI risk), and documents a progress note with goals for the day (EMR).

### Business rules

- **BR-ICU-01** Device data is never final until validated by a nurse.

- **BR-ICU-02** Infusion rate changes are linked to the active prescription; changes outside the prescribed range need a doctor order.

- **BR-ICU-03** Central line, urinary catheter and ventilator days are counted automatically for HAI indicators (QLT).

- **BR-ICU-04** Scores compute from charted values; missing inputs are shown, never assumed normal.

### Data and events

Tables (outline): flowsheet_entry, score_result. Uses HUB device, device_reading. Publishes icu.score.calculated.v1; consumes hub.device.reading.v1.

### Reports and KPIs

ICU occupancy and ALOS, ventilator days, VAP/CLABSI/CAUTI rates per 1,000 device days, standardised mortality ratio (from APACHE), readmission to ICU within 48 hours.

### Edge cases

- Device disconnected: gap shown; manual entry allowed.

- Patient moved between ICU beds: device mapping follows the bed, not the patient; nurse re-associates.

### Acceptance tests

| ID        | Given / When / Then                                                                                                |
|-----------|--------------------------------------------------------------------------------------------------------------------|
| TC-ICU-01 | Given monitor readings arriving, when the hour passes, then values show as unvalidated until a nurse accepts them. |
| TC-ICU-02 | Given a patient on ventilator for 3 days, when the HAI report runs, then 3 ventilator days are counted.            |
| TC-ICU-03 | Given a missing GCS, when SOFA is calculated, then the missing input is flagged, not assumed.                      |

## DCU — Day care and dialysis

Same-day procedures and recurring sessions (dialysis, chemotherapy infusions, transfusions, minor procedures) with machine/chair scheduling, session records and package billing. Service daycare-service, schema daycareservice. Phase 3.

### Screens

| Code    | Screen                         | Users                                            | What they do                                                                                                                                                          |
|---------|--------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DCU-S01 | Day Care and Dialysis Sessions | Day care nurses, nephrology technicians, doctors | Machine/chair calendar; recurring bookings (e.g. Mon/Wed/Fri); session record: pre/post weight, vitals, access, dialyser reuse count, heparin, UF goal, complications |

### Workflows

**Recurring dialysis**

1.  Nephrologist creates a dialysis plan in a care episode: frequency, duration, dialyser, anticoagulation, dry weight.

2.  Coordinator books a recurring slot on a machine (HBsAg/HCV-positive patients only on dedicated machines).

3.  Each session: check-in creates a DAYCARE encounter; pre-assessment; session parameters every 30 minutes; post-assessment; complications.

4.  Billing: per-session package or scheme rate (PM-JAY dialysis package where applicable).

### Business rules

- **BR-DCU-01** Infection-status segregation: positive patients cannot be booked on non-dedicated machines.

- **BR-DCU-02** Dialyser reuse count tracked; above cfg:dcu.max_reuse the dialyser is discarded.

- **BR-DCU-03** Day care stays beyond cfg:dcu.max_hours convert to admission with prompt.

- **BR-DCU-04** Machine disinfection between sessions recorded before the next booking starts.

### Data and events

Tables (outline): day_care_session, machine_slot. Uses ENC care episodes. Publishes dcu.session.completed.v1.

### Reports

Sessions per machine/day, missed sessions, Kt/V and URR trends (from LAB), complications rate.

### Acceptance tests

| ID        | Given / When / Then                                                                           |
|-----------|-----------------------------------------------------------------------------------------------|
| TC-DCU-01 | Given an HBsAg-positive patient, when booked on a general machine, then it is refused.        |
| TC-DCU-02 | Given a Mon/Wed/Fri plan, when booked for 4 weeks, then 12 sessions are created.              |
| TC-DCU-03 | Given a dialyser at max reuse, when the next session starts, then a new dialyser is required. |

## MRD — Medical records and coding

Discharge coding (ICD-10 diagnoses, ICD-10-PCS/CPT or local procedure codes), record completeness checks, record requests and release of information, and statutory registers (births, deaths, notifiable diseases). Service medicalrecord-service, schema medicalrecordservice. Phase 2.

### Screens

| Code    | Screen                                        | Users          | What they do                                                                                                                                                    |
|---------|-----------------------------------------------|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MRD-S01 | Discharge Coding                              | Medical coders | Queue of discharged encounters; review summary and notes; assign principal and secondary diagnoses and procedures; AI suggestions (AIG); completeness checklist |
| MRD-S02 | Record Requests and Release                   | MRD officer    | Requests from patient, insurer, court, police; verify authority and consent; release copies; log                                                                |
| MRD-S03 | Birth, Death and Notifiable Disease Registers | MRD officer    | Statutory registers; Civil Registration System forms; notifiable disease intimation (IDSP/IHIP)                                                                 |

### Workflows

**Coding**

1.  Discharged encounter enters the coding queue (ipd.discharge.completed.v1).

2.  Coder reviews documents; incomplete records (unsigned notes, missing consent) are returned to the doctor (deficiency tracking).

3.  Assigns codes; AIG suggests codes with source sentences; coder accepts or changes.

4.  Coded record is locked; codes flow to INS claims, RPT and ABDM.

**Release of information**

1.  Request logged: requester, relation, purpose, documents requested.

2.  Authority check: patient consent or legal order (court/police with letter); MLC records only to authorised officers.

3.  Copies generated (DOC) with watermark "Copy issued to \<requester\> on \<date\>"; fee billed if applicable.

4.  Release logged; patient access history updated.

### Business rules

- **BR-MRD-01** Records must be coded within cfg:mrd.coding_tat_days (default 3) of discharge.

- **BR-MRD-02** Retention: IP records minimum 3 years per MCI regulations, longer per hospital policy (default 10 years); MLC records indefinitely unless released by court.

- **BR-MRD-03** Original records are never released; only certified copies.

- **BR-MRD-04** Records are provided to patients within 72 hours of request (MCI regulation).

- **BR-MRD-05** Births and deaths reported to the registrar within 21 days (RBD Act); notifiable diseases per state rules.

### Data and events

Tables (outline): coding_record, record_request, statutory_register. Publishes mrd.coding.completed.v1. Consumes ipd.discharge.completed.v1, ipd.death.recorded.v1, ipd.birth.recorded.v1.

### Reports

Coding backlog and TAT, deficiency by doctor, morbidity and mortality statistics (ICD-10 chapters), record request TAT, statutory register extracts.

### Acceptance tests

| ID        | Given / When / Then                                                                                              |
|-----------|------------------------------------------------------------------------------------------------------------------|
| TC-MRD-01 | Given a discharged patient with an unsigned note, when coding starts, then a deficiency is raised to the doctor. |
| TC-MRD-02 | Given a patient request, when the copy is issued, then it carries the watermark and the release is logged.       |
| TC-MRD-03 | Given a police request for an MLC without a letter, when processed, then release is blocked.                     |
| TC-MRD-04 | Given a death recorded, when the register opens, then the entry is present with the 21-day due date.             |

## ONC — Oncology specialty pack

For cancer hospitals and oncology departments: cancer staging (AJCC TNM), ICD-O morphology and topography coding, chemotherapy regimens and cycle planning with dose calculation, tumour board, radiotherapy plan tracking and cancer registry extracts. Service oncology-service, schema oncologyservice. Phase 3. Requires EMR and IPD.

### Screens

| Code    | Screen                                  | Users                                     | What they do                                                                                                                                          |
|---------|-----------------------------------------|-------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| ONC-S01 | Cancer Staging                          | Oncologists                               | Primary site (ICD-O topography), histology (ICD-O morphology), grade, clinical and pathological TNM, stage group, biomarkers (ER/PR/HER2, EGFR, etc.) |
| ONC-S02 | Chemotherapy Protocol and Cycle Planner | Medical oncologists, oncology pharmacists | Choose regimen (e.g. AC-T), calculate doses by BSA/AUC/weight, plan cycles, record delays and dose reductions, pre-cycle checks                       |
| ONC-S03 | Tumor Board                             | Tumour board coordinator, specialists     | Case list, presentation summary, attendees, multidisciplinary recommendation, follow-through                                                          |
| ONC-S04 | Radiotherapy Plan Tracking              | Radiation oncologists, physicists         | Intent, technique, total dose, fractions, start/end, interruptions; links to the RT planning system                                                   |

### Workflows

**Chemotherapy cycle**

1.  Oncologist selects a regimen from the protocol library (versioned, approved by the oncology committee).

2.  System calculates doses from latest height/weight (BSA Mosteller) or AUC (Calvert with creatinine clearance); caps (e.g. BSA 2.0) per protocol.

3.  Pre-cycle checks: CBC (ANC ≥ 1.5, platelets ≥ 100 by default protocol), LFT, RFT, toxicity grade (CTCAE) from last cycle.

4.  Doctor signs the cycle order; oncology pharmacist verifies (independent double-check) and prepares in the cytotoxic area.

5.  Administration in day care (DCU) recorded in eMAR with chemo-specific checks (two-nurse verification, extravasation watch).

6.  Next cycle auto-scheduled; delays/reductions recorded with reason.

### Business rules

- **BR-ONC-01** Chemo orders only from approved regimens or a documented "off-protocol" justification approved by a second oncologist.

- **BR-ONC-02** Dose change \> 10% from calculated requires reason; cumulative dose limits tracked (e.g. anthracycline lifetime dose).

- **BR-ONC-03** Weight change \> 5% since last cycle forces recalculation.

- **BR-ONC-04** Pharmacist verification is mandatory before preparation.

- **BR-ONC-05** Staging is required before starting definitive treatment (warning, overridable for emergencies).

- **BR-ONC-06** Tumour board recommendations are recorded per case and linked to treatment actually given.

### Data and events

Tables: cancer_staging, chemo_regimen, chemo_cycle, tumor_board_case; outline rt_plan. Publishes onc.cycle.ordered.v1, onc.staging.recorded.v1. Consumes lab.result.verified.v1.

### Reports

Cancer registry extract (NCRP format), cases by site and stage, regimen usage, cycle delays and toxicity rates, tumour board turnaround, RT interruption days.

### Acceptance tests

| ID        | Given / When / Then                                                                                                  |
|-----------|----------------------------------------------------------------------------------------------------------------------|
| TC-ONC-01 | Given height 160 cm and weight 60 kg, when AC regimen is chosen, then doses use BSA 1.63 and are shown with formula. |
| TC-ONC-02 | Given ANC 1.0, when the cycle is signed, then the pre-cycle check blocks with an override option needing reason.     |
| TC-ONC-03 | Given weight dropped 7%, when the next cycle opens, then doses are recalculated.                                     |
| TC-ONC-04 | Given cumulative doxorubicin near the lifetime limit, when ordering, then a warning shows the total.                 |
