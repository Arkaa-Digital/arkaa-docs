# Phase 1 specification - first patient journey

Status: all four journey feature files and the UI foundation file are complete and merged to main (arkaa-docs#53, #56, #59, #72); open questions decided under owner delegation on 24 Dec 2026 (section 9 of each file) for the owner's later review. Story issues are filed for every story in an existing repository. OPD-101, BILL-101, BILL-102, PHM-101 and PHM-102 are filed once the owner creates `arkaa-opd`, `arkaa-billing` and `arkaa-pharmacy`. Development of a feature starts only when its file below is complete, has no unanswered open question and is merged to main.

## Goal
One patient walks through a hospital end to end on Arkaa: registered at the front desk, seen in OPD, billed with correct GST, and given medicines from the pharmacy. Every step runs on the live services (no sample data) in the local demo and on a single on-prem server.

## Features, order and dependencies

| # | Feature | Spec file | Builds on (Phase 0) | Depends on (Phase 1) | New stories | Spec status |
|---|---|---|---|---|---|---|
| 0 | UI foundation: standard screens, grid, forms, history | [00-ui-foundation.md](00-ui-foundation.md) | WEB kit (libs/ui), audit module, CORE-042 user directory | none | 12 | Complete, decisions for owner approval (DOC-008) |
| 1 | Patient registration | [01-patient-registration.md](01-patient-registration.md) | CORE-019 patient master, WEB-007 registration screens, CORE-011 number series, CORE-013 file, CORE-014 document | none | 2 | Complete, decided (owner review) |
| 2 | OPD queue and consultation | [02-opd-queue-consultation.md](02-opd-queue-consultation.md) | CORE-018 practitioner registry, CORE-020 encounter, CORE-006 organisation (departments), CORE-011 number series, CORE-014 document | 1 | 4 | Complete, decided (owner review) |
| 3 | Billing with GST | [03-billing-gst.md](03-billing-gst.md) | CORE-011 invoice series per GSTIN, CORE-006 facility GSTIN and state, CORE-009 settings, CORE-017 approval tasks, CORE-014 document | 1, 2 (OPD charges) | 4 | Complete, decided (owner review) |
| 4 | Pharmacy dispensing | [04-pharmacy-dispensing.md](04-pharmacy-dispensing.md) | CORE-018 pharmacists, CORE-011 number series, CORE-013 file import, CORE-017 approval tasks | 2 (prescriptions), 3 (invoice and collect) | 3 | Complete, decided (owner review) |

Order: 0 → 1 → 2 → 3 → 4. Feature 0 comes first: every Phase 1 screen is built on its template, and the OPD, billing and pharmacy screen stories depend on WEB-036. Billing masters (BILL-101) and pharmacy masters and stock (PHM-101) can start in parallel with OPD once their open questions are answered; the billing service needs the OPD events (`opd.visit.started.v1`) and the dispensing service needs both the prescription event and the billing invoice API.

Build order: feature 0 first (DOC-008 → WEB-032 → WEB-033, WEB-034, CORE-047, CORE-048 → WEB-035 → WEB-036 → WEB-037, WEB-038, WEB-039, DEP-018), then the 13 journey stories: PAT-101, PRC-101, CFG-101 (platform, small) → PAT-102, BILL-101, PHM-101 → OPD-101 → OPD-102, BILL-102 → OPD-103, BILL-103, PHM-102 → PHM-103.

## How many stories and why
Total planned: **12 foundation stories (feature 0) and 13 journey stories** (HLD section 8 target: 10-15). Counted by need: one story per repository and squad where a feature needs both a service and screens, plus a separate story only where the work is large or has a different reviewer risk.

- **Patient registration - 2.** The patient service, duplicate check, list, import and the registration screens are already Phase 0 stories (CORE-019, WEB-007) and are not repeated. Phase 1 adds only what the first journey still lacks: the printed registration card and slip (service side) and the patient banner plus print actions (web side).
- **OPD queue and consultation - 4.** A small platform change (doctor search by department and the link from a doctor to a sign-in user, missing from the Phase 0 practitioner registry), a new OPD service (visit, token queue, vitals, consultation note, prescription), the front-desk and nurse screens (visit creation, token console, vitals), and the doctor screens (worklist, consultation, prescription print). Doctor screens are split from front-desk screens because each is medium sized and they are used by different roles.
- **Billing with GST - 4.** A small platform change (the Phase 0 number series allows a GST registration only on the invoice series; bills of supply and credit notes need their own gap-free series per GST registration), the billing masters (tax categories, services with SAC/HSN, tariffs) as their own story because every other billing step needs them first, the billing service (charges, invoice with GST split, receipt, discount approval, cancel, credit note, refund, cash session, day-end), and the billing screens. GST e-invoice (IRN) is out of scope for Phase 1.
- **Pharmacy dispensing - 3.** Outlet, medicine master and batch stock with opening stock import, the dispensing service (prescription and counter sale, FEFO with reservation, billing through feature 3, returns, H1 register), and the pharmacy screens. The pharmacy bill reuses billing's invoice and collect, so no pharmacy billing story is needed.

## Cross-feature decisions needed before Phase 1 starts
- New business modules (OPD, billing, pharmacy) live in their own repositories from `arkaa-module-template` (ADR-026). The repositories `arkaa-opd`, `arkaa-billing` and `arkaa-pharmacy` must be created by the owner before their stories can be filed. Recommended: create them when the matching spec is approved.
- Patient registration stays in `arkaa-platform` (`services/patient`), where the Phase 0 placeholder already sits.

## Open questions across features
See the "Open questions" section of each feature file. Every question has a recommended answer; the owner answers in the pull request or by editing the file.
