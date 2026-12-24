# Phase 0 exit review (OPS-002)

Status: draft for the owner's go / no-go. Prepared 24 Dec 2026. Items marked "open" are updated in this file as they close; the decision is the owner's.

## 1. Checklist

| Check | State | Evidence |
|---|---|---|
| All Phase 0 issues closed | Open: CORE-044 facility label backfill (arkaa-platform#102, draft arkaa-platform#103) and OPS-002 (this review). DEP-004 closed with arkaa-deploy#50. WEB-008 closed with its live library (arkaa-web#123 on CORE-041, arkaa-platform#97); WEB-025 closed with its live sign-in settings, remaining scope in WEB-031 | Every other `phase-0` issue in arkaa-docs, arkaa-platform, arkaa-web and arkaa-deploy is closed |
| CI green on main in all repos | To re-check on the day of the decision; on 24 Dec all required checks were green or re-run after a transient download limit | Check runs on the head of `main` in each repository |
| Smoke E2E passing | Passing: the integration smoke signs in, adds a facility and registers a patient through the patient service as front office on the compact runtime (arkaa-deploy#50, merged 24 Dec) | arkaa-deploy Integration workflow |
| Open risks listed | Section 3 | |
| Phase 1 backlog generated | Section 2 | |

## 2. Phase 1 backlog

The Phase 1 backlog is the approved specification in [phase-1](phase-1/README.md): 13 stories over four features. It replaces the earlier week-by-week list in section 5 of the delivery plan for the first patient journey.

| Story | Repository | Issue | State |
|---|---|---|---|
| PAT-101 | arkaa-platform | arkaa-platform#82 | In progress (draft arkaa-platform#87, taken over by squad alpha) |
| PRC-101 | arkaa-platform | arkaa-platform#76 | Done |
| CFG-101 | arkaa-platform | arkaa-platform#81 | Done |
| PAT-102 | arkaa-web | arkaa-web#112 | Blocked on designs arkaa-docs#61 (owner approval) |
| OPD-102 | arkaa-web | arkaa-web#125 | Designs approved (arkaa-docs#63); build blocked on OPD-101 |
| OPD-103 | arkaa-web | arkaa-web#126 | Designs in review (arkaa-docs#65); build blocked on OPD-101 |
| BILL-103 | arkaa-web | arkaa-web#127 | Designs approved (arkaa-docs#64, #67); build blocked on BILL-102 |
| PHM-103 | arkaa-web | arkaa-web#128 | Designs approved (arkaa-docs#66, #68); build blocked on PHM-102 |
| OPD-101, BILL-101, BILL-102, PHM-101, PHM-102 | arkaa-opd, arkaa-billing, arkaa-pharmacy | Filed when the owner creates the repositories | Blocked |

Follow-ups outside the 13 stories: CORE-041 pipeline list (arkaa-platform#96, done), CORE-042 user directory (arkaa-platform#98, draft arkaa-platform#99), WEB-031 identity providers list and live user account actions (arkaa-web#124, split from WEB-025; designs merged in arkaa-docs#69, live wiring waits for CORE-042).

## 3. Open risks

1. New repositories `arkaa-opd`, `arkaa-billing` and `arkaa-pharmacy` do not exist; 5 of the 13 stories cannot start until the owner creates them.
2. Outside sign-offs (GST rates and place of supply, vitals tables, ICD-10 licence) are needed before Phase 1 go-live.
3. Users, roles and the identity providers list still run on synthetic data in the shell; live account actions wait for the CORE-042 user directory (arkaa-platform#99) and WEB-031.
4. The workflow library lists only pipelines on the live service; processes have no authoring API (built-in templates only).
5. The compact runtime does not migrate its own schemas yet; the integration script applies them from the platform checkout.
6. OPD vitals show no high or low flags until the medical director signs off the ranges (OPD Q5); OPD-101 blocks the OPD screens.
7. Many conservative decisions taken under owner delegation are listed for review in the Owner actions issue (arkaa-docs#8).

## 4. Exit demo

1. `demo.sh` (or `demo.ps1`) per [local-demo](local-demo.md) on a clean machine.
2. Sign in as the tenant administrator; create a facility; switch facility.
3. Sign in as front office; register a patient; the UHID comes from the facility series.
4. Workflows: upload, dry-run and publish a pipeline; start a run; see it in the run monitor; decide a task in My Tasks.

## 5. Recommendation

Go for Phase 1 once CORE-044 is merged; the integration smoke already runs the register-patient step green. Start with PAT-102 after its designs are approved (arkaa-docs#61).
