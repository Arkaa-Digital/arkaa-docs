# Phase 1 specification - first patient journey

Status: draft for owner review (DOC-006). Development of a feature starts only when its file below is complete, has no unanswered open question and is merged to main.

## Goal
One patient walks through a hospital end to end on Arkaa: registered at the front desk, seen in OPD, billed with correct GST, and given medicines from the pharmacy. Every step runs on the live services (no sample data) in the local demo and on a single on-prem server.

## Features, order and dependencies

| # | Feature | Spec file | Builds on (Phase 0) | Depends on (Phase 1) | New stories | Spec status |
|---|---|---|---|---|---|---|
| 1 | Patient registration | [01-patient-registration.md](01-patient-registration.md) | CORE-019 patient master, WEB-007 registration screens, CORE-011 number series, CORE-013 file, CORE-014 document | none | 2 | Complete, awaiting owner answers |
| 2 | OPD queue and consultation | [02-opd-queue-consultation.md](02-opd-queue-consultation.md) | CORE-018 practitioner registry, CORE-020 encounter, CORE-006 organisation (departments), CORE-011 number series, CORE-014 document | 1 | 4 | Complete, awaiting owner answers |
| 3 | Billing with GST | [03-billing-gst.md](03-billing-gst.md) | CORE-011 invoice series per GSTIN, CORE-006 facility GSTIN and state, CORE-014 document | 1, 2 (OPD charges) | 3 (planned) | Problem, scope and story outline only |
| 4 | Pharmacy dispensing | [04-pharmacy-dispensing.md](04-pharmacy-dispensing.md) | CORE-020 orders, CORE-010 code lists | 2 (prescriptions), 3 (billing) | 3 (planned) | Problem, scope and story outline only |

Order: 1 → 2 → 3 → 4. Billing can start in parallel with OPD once its open questions are answered, because the OPD charge is a simple event it consumes (`opd.visit.started.v1`).

## How many stories and why
Total planned: **12 new stories** (HLD section 8 target: 10-15). Counted by need: one story per repository and squad where a feature needs both a service and screens, plus a separate story only where the work is large or has a different reviewer risk.

- **Patient registration - 2.** The patient service, duplicate check, list, import and the registration screens are already Phase 0 stories (CORE-019, WEB-007) and are not repeated. Phase 1 adds only what the first journey still lacks: the printed registration card and slip (service side) and the patient banner plus print actions (web side).
- **OPD queue and consultation - 4.** A small platform change (doctor search by department and the link from a doctor to a sign-in user, missing from the Phase 0 practitioner registry), a new OPD service (visit, token queue, vitals, consultation note, prescription), the front-desk and nurse screens (visit creation, token console, vitals), and the doctor screens (worklist, consultation, prescription print). Doctor screens are split from front-desk screens because each is medium sized and they are used by different roles.
- **Billing with GST - 3 (planned).** A new billing service (charges, invoice with GST split, receipt, cancel and refund, day-end), the billing screens, and the tariff and service master (prices, HSN/SAC, GST rate) as its own story because every other billing step needs it first. GST e-invoice (IRN) is out of scope for Phase 1.
- **Pharmacy dispensing - 3 (planned).** Medicine master and batch stock with opening stock import, dispensing service (prescription and counter sale, FEFO, returns), and the pharmacy screens.

## Cross-feature decisions needed before Phase 1 starts
- New business modules (OPD, billing, pharmacy) live in their own repositories from `arkaa-module-template` (ADR-026). The repositories `arkaa-opd`, `arkaa-billing` and `arkaa-pharmacy` must be created by the owner before their stories can be filed. Recommended: create them when the matching spec is approved.
- Patient registration stays in `arkaa-platform` (`services/patient`), where the Phase 0 placeholder already sits.

## Open questions across features
See the "Open questions" section of each feature file. Every question has a recommended answer; the owner answers in the pull request or by editing the file.
