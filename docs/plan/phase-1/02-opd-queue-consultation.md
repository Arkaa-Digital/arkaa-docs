# Phase 1 feature 2 - OPD queue and consultation

Status: problem, scope, story outline and open questions written; remaining sections to be completed in the next runs. Source rules: module specs APT and OPD ([specs-2](../../specs/specs-2-clinical-core-front-office.md)).

## 1. Problem statement
- **Who:** front office (creates visits, runs the token queue), nurses (vitals), doctors (consultation and prescription), patients waiting.
- **What hurts today:** patients do not know their turn, doctors work from paper slips, vitals are lost between the nurse and the doctor, prescriptions are handwritten and hard to read at the pharmacy.
- **Outcome wanted:** each visit has a token per doctor and session, the doctor's worklist shows who is waiting and whose vitals are done, the consultation is recorded in a structured note, and a printed prescription with QR reaches the pharmacy as an order.

## 2. Scope
**In scope:** OPD visit creation for a registered patient (department, doctor, visit type new / follow-up), token per doctor per session, token console (call next, skip, recall), vitals entry with abnormal flags, doctor worklist, consultation note (complaints, examination, provisional or final diagnosis with ICD-10 code, advice, follow-up date), prescription (medicine from the pharmacy medicine master or free text, dose, frequency, duration, route, instructions) issued as a medication order, prescription print, "create OPD visit now" in the registration drawer, `opd.visit.charged.v1` for billing.
**Out of scope:** appointment booking and doctor schedules (APT-S01/S02), display board with audio, referrals, admission advice, teleconsult, lab and radiology orders, offline consultation, clinical decision support.

## 3-7. Description, field-level data, screens, acceptance criteria, technical evaluation
To be completed in the next run.

## 8. Stories (outline)
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| OPD-101 | OPD service: visit, token queue, vitals, consultation note, prescription order | arkaa-opd (new) | L | squad:beta | CORE-018, CORE-019, CORE-020 |
| OPD-102 | Front-desk and nurse screens: visit creation, token console, vitals | arkaa-web | M | squad:alpha | OPD-101, PAT-102 |
| OPD-103 | Doctor screens: worklist, consultation, prescription print | arkaa-web | M | squad:alpha | OPD-101, OPD-102 |

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | Create a new repository `arkaa-opd` from the module template (ADR-026) for the OPD service? | Yes. |
| Q2 | Is appointment booking needed in Phase 1, or walk-in tokens only? | Walk-in tokens only; booking in Phase 2. |
| Q3 | Diagnosis coding: ICD-10 (WHO) list shipped as a Global Indicator, or free text only? | ICD-10 three- and four-character codes with free-text fallback; provisional diagnosis allowed (BR-OPD-03). |
| Q4 | Free follow-up window (BR-APT-02): default 7 days per doctor? | Yes, setting `opd.free_followup_days` = 7, editable per facility. |
| Q5 | Vitals limits that reject entry (BR-OPD-04) and flag abnormal values: which values? | Use the spec examples (SBP >= 180, SpO2 < 92 flagged; pulse > 300 rejected) and have a clinician sign off the full table before build. |
| Q6 | Prescription signature: printed name and registration number (NMC / state council) only, or digital signature? | Printed name, qualification and registration number from the practitioner registry; digital signature later. |
