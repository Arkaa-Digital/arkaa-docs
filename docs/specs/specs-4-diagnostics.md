# Arkaa HMS — Module Specs 4: Diagnostics

Dec 4, 2026 · @Pramod

Laboratory, radiology and blood bank: from order to verified, released result, with analyser and PACS integration, critical-value alerts and statutory compliance (PC-PNDT, Drugs and Cosmetics Rules for blood banks). Specs 1 template; fields in the Data Dictionary.

## LAB — Laboratory information system

The full lab cycle: order worklist, sample collection with barcode labels, receiving/accession, result entry (manual and analyser), technical and medical verification, report release and delivery, critical-value calls, quality control, TAT dashboard and outsourced tests. Designed for NABL ISO 15189 practices. Service lab-service, schema labservice. Phase 2 (basic order–result–report in Phase 1 if lab is licensed for MVP).

### Screens

| Code    | Screen                           | Users                            | What they do                                                                                                        |
|---------|----------------------------------|----------------------------------|---------------------------------------------------------------------------------------------------------------------|
| LAB-S01 | Lab Order Worklist               | Lab front desk, phlebotomists    | Pending orders by location (OP, ward, home), priority, payment status                                               |
| LAB-S02 | Sample Collection                | Phlebotomists, ward nurses       | Group tests into containers, print barcode labels, record collection time and collector                             |
| LAB-S03 | Sample Receiving / Accession     | Lab technicians                  | Scan sample, check quality (haemolysed, clotted, insufficient, wrong container), accept or reject; route to section |
| LAB-S04 | Result Entry                     | Lab technicians                  | Manual entry or analyser results; ranges and flags (H/L/critical); delta check; calculated parameters               |
| LAB-S05 | Result Verification              | Senior technicians, pathologists | Technical then medical verification; comments; rerun/redo with reason                                               |
| LAB-S06 | Report Release and Delivery      | Lab front desk, pathologists     | Release reports; print, email, WhatsApp link, portal; dispatch for outsourced                                       |
| LAB-S07 | Critical Value Alerts            | Pathologists, technicians        | Critical results needing communication; call log (who informed, read-back, time)                                    |
| LAB-S08 | Test, Parameter and Range Master | Lab head                         | Tests, panels, parameters, units, methods, specimen, container, reference ranges by age/sex, critical limits, TAT   |
| LAB-S09 | QC Dashboard                     | Lab quality officer              | Daily QC runs, Levey-Jennings charts, Westgard rule violations, EQAS results                                        |
| LAB-S10 | Instrument Interfaces            | Lab head, integration admin      | Analysers, connection (HL7/ASTM via HUB contributor), test code mapping, bidirectional host query                         |
| LAB-S11 | Lab TAT Dashboard                | Lab head, management             | TAT per stage and test, delayed samples, workload by section                                                        |

### Workflows

**Sample to report**

1.  Doctor orders tests (ORD); lab worklist shows them with payment status (cash OP prepay rule from ORD).

2.  Collection: system groups tests by container (e.g. CBC + HbA1c in EDTA), prints barcodes; collection time recorded (lab.sample.collected.v1).

3.  Receiving: sample scanned in lab; quality accepted or rejected with reason (rejected sample triggers re-collection request).

4.  Analyser: host query by barcode downloads the test list; results upload automatically to LAB-S04 as "unverified".

5.  Technician reviews flags and delta checks (change vs previous beyond limit), reruns if needed (redo_count, reason).

6.  Verification: technical verification, then medical verification by pathologist (auto-verification rules allowed for normal results within limits, configured per test and approved by lab head).

7.  Release: report generated (DOC) with method, ranges, flags, verifier signature; notifications sent; lab.report.released.v1.

**Critical value**

Result beyond critical limit → blocks release until the call is logged: who was informed (doctor/nurse name), read-back confirmed, time. Target: within 30 minutes of verification (cfg:lab.critical_call_minutes). Unlogged critical results escalate to the pathologist and the doctor on duty.

### Business rules

- **BR-LAB-01** Each sample has a unique barcode; one sample can carry many tests; one test can need many samples (e.g. GTT).

- **BR-LAB-02** Reference ranges selected by patient sex and age on collection date; pregnancy-specific ranges where flagged.

- **BR-LAB-03** Results are not visible to clinicians until verified (except preliminary results explicitly released, marked "Preliminary").

- **BR-LAB-04** Amended reports keep the original with a reason and notify the ordering doctor and patient.

- **BR-LAB-05** QC failure (Westgard reject rule) blocks result release for that analyser/test until QC passes or the lab head overrides with reason.

- **BR-LAB-06** TAT measured: order → collection → receipt → result → verification → release; targets per test and priority.

- **BR-LAB-07** Outsourced tests: dispatch log, external lab name, result attachment, verification by in-house pathologist before release.

- **BR-LAB-08** Reports for HIV and other sensitive tests are released only to the ordering doctor/counsellor, not auto-sent to patients.

### Data and events

Tables: test_master, test_parameter_master, reference_range_master, lab_sample, lab_order_item, lab_result, lab_report, critical_value_alert, qc_run, instrument_master. Lifecycle: lab order item ORDERED → COLLECTED → RECEIVED → RESULTED → VERIFIED → RELEASED (also REJECTED, REDO).

Publishes lab.sample.collected.v1, lab.sample.rejected.v1, lab.result.verified.v1, lab.result.critical.v1, lab.report.released.v1. Consumes ord.order.placed.v1, ord.order.cancelled.v1, hub.device.reading.v1.

### Reports and KPIs

TAT compliance per test, sample rejection rate by reason and location, redo rate, critical value notification time, QC violations, workload per technician/analyser, outsourced test cost.

### Edge cases

- Sample collected but order cancelled: sample stays for the remaining tests or is discarded with log.

- Analyser sends a result for an unknown barcode: goes to an unmatched queue for manual linking.

- Patient merged after collection: results move with the encounter on merge event.

- Home collection: collector app (offline-capable PWA) records collection time and location; sync later.

### Acceptance tests

| ID        | Given / When / Then                                                                                                     |
|-----------|-------------------------------------------------------------------------------------------------------------------------|
| TC-LAB-01 | Given CBC and HbA1c ordered, when collection opens, then one EDTA label prints for both.                                |
| TC-LAB-02 | Given a haemolysed sample, when rejected, then a re-collection request goes to the ward and the reason is logged.       |
| TC-LAB-03 | Given potassium 6.8 (critical \> 6.0), when verified, then release is blocked until a call log with read-back is saved. |
| TC-LAB-04 | Given a Westgard 2-2s violation, when results are verified for that analyser, then release is blocked until QC passes.  |
| TC-LAB-05 | Given an amended report, when saved, then version 2 shows reason, original remains and the doctor is notified.          |
| TC-LAB-06 | Given an analyser result, when uploaded, then it appears unverified and is invisible to the doctor until verified.      |

## RAD — Radiology RIS and PACS bridge

Imaging orders, modality worklist, scheduling, technician workflow, reporting with templates, PACS image links and the PC-PNDT Form F for ultrasound on pregnant women. Arkaa does not store images; it links to the hospital's PACS. Service radiology-service, schema radiologyservice. Phase 3.

### Screens

| Code    | Screen              | Users                               | What they do                                                                                                                       |
|---------|---------------------|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| RAD-S01 | Radiology Worklist  | Radiographers, radiology front desk | Orders by modality (X-ray, USG, CT, MRI, mammography), schedule, patient prep, contrast consent, status                            |
| RAD-S02 | Radiology Reporting | Radiologists                        | Open study in PACS viewer (link), structured templates, findings, impression, BI-RADS/TI-RADS, critical findings, sign             |
| RAD-S03 | PC-PNDT Form F      | Sonologists, front desk             | Mandatory Form F for every pregnant woman's ultrasound: indications, doctor, declarations, signatures; monthly report to authority |

### Workflows

**Order to report**

1.  Order from EMR; scheduling for CT/MRI slots; prep instructions sent (fasting, contrast).

2.  Contrast studies: renal function check (creatinine within cfg:rad.creatinine_days), allergy check, consent.

3.  Modality worklist (DICOM MWL via HUB) sends patient and accession number to the machine; avoids manual typing.

4.  Study done; PACS sends study-complete (HL7 ORU/DICOM MPPS); RAD links the study UID.

5.  Radiologist reports with a template; critical findings (e.g. pneumothorax, intracranial bleed) need a call log like LAB.

6.  Report signed and released; images viewable via PACS link or patient portal viewer link.

### Business rules

- **BR-RAD-01** Ultrasound on a pregnant woman cannot be reported without a completed Form F; sex determination is never recorded or disclosed (PC-PNDT Act).

- **BR-RAD-02** Form F records are retained for 2 years minimum and submitted monthly by the 5th to the appropriate authority.

- **BR-RAD-03** Contrast studies require consent and documented renal check.

- **BR-RAD-04** Female patients 12–50 years: pregnancy status confirmed before ionising studies.

- **BR-RAD-05** Critical findings must be communicated and logged before release.

- **BR-RAD-06** Report amendments versioned with reason; addenda allowed after release.

### Data and events

Tables (outline): imaging_order_item, study_reference, radiology_report, pcpndt_form_f. Publishes rad.study.completed.v1, rad.report.signed.v1, rad.critical.found.v1. Consumes ord.order.placed.v1.

### Reports and KPIs

TAT (order → study → report), modality utilisation, repeat/reject rate, Form F monthly report, critical finding notification time.

### Acceptance tests

| ID        | Given / When / Then                                                                                                       |
|-----------|---------------------------------------------------------------------------------------------------------------------------|
| TC-RAD-01 | Given an obstetric USG, when the sonologist signs, then it is blocked unless Form F is complete.                          |
| TC-RAD-02 | Given a CT with contrast and creatinine older than 30 days, when scheduled, then a renal check warning shows.             |
| TC-RAD-03 | Given a completed study in PACS, when the message arrives, then the worklist shows it ready to report with an image link. |
| TC-RAD-04 | Given month end, when the Form F report runs, then all forms for the month are listed in the statutory format.            |

## BBK — Blood bank

Donor registration and screening, collection, component separation, TTI testing, inventory with expiry, cross-match, issue, transfusion reaction reporting and the statutory registers required for a licensed blood centre. Service bloodbank-service, schema bloodbankservice. Phase 3.

### Screens

| Code    | Screen                | Users                                   | What they do                                                                                                                               |
|---------|-----------------------|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| BBK-S01 | Donor Management      | Blood bank staff, medical officer       | Donor registration, questionnaire, eligibility (age, weight, Hb, interval, deferrals), consent, collection, adverse donor reactions        |
| BBK-S02 | Component Inventory   | Blood bank technicians                  | Units by group and component (WB, PRBC, FFP, platelets, cryo), status (quarantine, tested, available, reserved, issued, discarded), expiry |
| BBK-S03 | Cross-match and Issue | Blood bank technicians, medical officer | Requests from wards/OT, patient grouping, antibody screen, cross-match, issue with bag barcode, return, transfusion reaction               |

### Workflows

**Donation to issue**

1.  Donor registered and screened; deferred donors recorded with reason and period.

2.  Collection with bag barcode; segment samples sent for TTI (HIV, HBV, HCV, syphilis, malaria) and grouping.

3.  Components separated; units in quarantine until all tests negative; then AVAILABLE.

4.  Ward request with patient sample; group and cross-match; compatible unit reserved.

5.  Issue: bag scanned against patient wristband at bedside (NUR); transfusion start/end, vitals at 15 minutes; reaction form if any.

6.  Unused units returned within the allowed time and cold chain; otherwise discarded.

### Business rules

- **BR-BBK-01** Units with any reactive TTI result are discarded and never released; donor notified and counselled per policy.

- **BR-BBK-02** Donor eligibility per national guidelines (age 18–65, weight ≥ 45 kg, Hb ≥ 12.5 g/dL, interval rules); configurable to updated guidelines.

- **BR-BBK-03** Issue requires a valid cross-match within 72 hours and patient identity match at bedside.

- **BR-BBK-04** Expired units cannot be issued; FEFO suggestion on issue.

- **BR-BBK-05** Transfusion reactions create a haemovigilance report and a QLT incident.

- **BR-BBK-06** Statutory registers (donor, issue, discard) printable in licence format.

### Data and events

Tables (outline): donor, blood_unit, crossmatch, issue. Publishes bbk.unit.issued.v1, bbk.reaction.reported.v1. Consumes ord.order.placed.v1 (blood requests).

### Reports

Stock by group/component/expiry, discard rate with reasons, crossmatch-to-transfusion ratio, reaction rate, donor deferral analysis.

### Acceptance tests

| ID        | Given / When / Then                                                                                          |
|-----------|--------------------------------------------------------------------------------------------------------------|
| TC-BBK-01 | Given an HBsAg-reactive unit, when results are entered, then all its components are discarded automatically. |
| TC-BBK-02 | Given a cross-match 80 hours old, when issuing, then a new cross-match is required.                          |
| TC-BBK-03 | Given the bedside scan of a wrong patient, when transfusion starts, then it is blocked.                      |
| TC-BBK-04 | Given a reaction recorded, when saved, then a haemovigilance report and QLT incident are created.            |
