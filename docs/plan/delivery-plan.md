# Arkaa HMS — Delivery Plan: Stories, Schedule and Validation

Dec 4, 2026 · @Pramod

Two contributors build every night: squad alpha on platform and docs, squad beta on web, deploy and the module template. Pramod validates for about 30 minutes each morning. Phase 0 starts on Dec 7, 2026 if bootstrap is done by then, and takes 22 build nights plus a buffer. The plan assumes builds run Monday to Saturday, with Sunday kept for buffer and the weekly review.

## 1. How every day runs

Contributors work while Pramod is offline; he spends about 30 minutes each morning validating. Nothing merges without green checks and a review by the other squad, and the 5 needs-human stories also need Pramod's approval.

### Daily timeline (IST)

| Time        | Who                                      | What happens                                                                                                  | Output                                                                              |
|-------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| 19:45       | Planner (squad alpha)                         | Reads the board, picks the next ready stories per lane (dependencies met, approved), writes tonight's plan    | ops/run-log.md entry, issues moved to "Tonight"                                   |
| 20:00       | Builder run 1 (Squad alpha + Squad beta) | Each builds one story or the first half of an M/L story: branch, code, tests, docs                            | Draft PR per story                                                                  |
| 01:00       | Builder run 2                            | Continues or starts the next story; fixes failing checks from run 1                                           | PR ready for review                                                                 |
| 05:30       | Reviewer                                 | each squad reviews the other squad's PRs against the story's acceptance criteria and conventions | Review comments or approval; auto-merge when green and approved (non-human stories) |
| 07:30       | Reporter (squad alpha)                        | Summarises the night: merged, blocked, failed checks, what needs Pramod                                       | Daily report issue + notification                                                   |
| 09:00–09:30 | Pramod                                   | Reads report, approves needs-human PRs, runs the morning validation checklist on dev                          | Approvals, comments, new issues                                                     |
| Daytime     | Pramod (own AI use)                      | Free; contributors idle so the 5-hour windows are not shared                                                        | —                                                                                   |
| Sunday      | Pramod                                   | Weekly demo on the integration environment, backlog review, next week's priorities                            | Board updated                                                                       |

### Pramod's morning validation checklist (≤ 30 minutes)

1.  Open the daily report: anything red or "needs Pramod" first.

2.  For each needs-human PR: read the summary, the test evidence and the diff of risky files (security, RLS, money, migrations); approve or request changes.

3.  Open the dev environment and run that night's demo steps listed in the report (each story lists 2–5 clickable checks).

4.  Spot-check one merged PR at random against its story's acceptance criteria.

5.  Comment on the issue if something is wrong; the planner picks it up at 19:45 as a fix story ahead of new work.

### Quality gates every PR must pass (automated)

| Gate              | Rule                                                                                           | Fails when                    |
|-------------------|------------------------------------------------------------------------------------------------|-------------------------------|
| Build             | mvn verify / pnpm build clean                                                                  | Any compile or lint error     |
| Unit tests        | Domain and application layers ≥ 80% line coverage on new code                                  | Coverage drop or failing test |
| Integration tests | Testcontainers (PostgreSQL, Keycloak, Valkey, MinIO) for every repository and API              | Any failure                   |
| Architecture      | ArchUnit + Spring Modulith verify: layer rules, no cross-schema access, only -api dependencies | Rule breach                   |
| Contracts         | OpenAPI/AsyncAPI diff: breaking change needs version bump                                      | Unversioned breaking change   |
| Security          | Dependency scan (OWASP/Trivy), secret scan (gitleaks), SAST (CodeQL/Semgrep)                   | High/critical finding         |
| Tenancy           | Cross-tenant test per new table (read as tenant B returns nothing)                             | Missing or failing test       |
| Migrations        | Flyway validate on a copy of the previous schema; forward-only                                 | Edit of an applied migration  |
| UI                | Playwright smoke for changed screens; axe accessibility check                                  | Failure or WCAG AA violation  |
| Docs              | Story checklist ticked, changelog line, spec updated if behaviour changed                      | Missing                       |

### Definition of done (per story)

Acceptance criteria demonstrated by tests · all gates green · reviewed by the other squad (and Pramod for needs-human) · merged to main · deployed to dev automatically · demo steps written in the PR · spec and data dictionary updated if anything changed.

## 2. Roadmap by phase

Phase 0 ends around 9 January 2027, the MVP is ready for a pilot hospital by end of April 2027, and the pilot goes live in May. Later phases follow the module phases in Specs 1–7. Dates assume Pramod's daily checks keep up and no external approval (ABDM, payer) blocks a phase.

| Phase                   | Dates (target)          | Scope                                                                                                                                  | Exit criteria                                                                                                                                            |
|-------------------------|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0 Foundation            | 7 Dec 2026 – 9 Jan 2027 | Platform kernel (40 stories): build, tenancy, security, outbox, core services, shell, admin screens, patient master, template, deploy  | Admin sets up a hospital, users, masters and registers a patient on the integration environment; all gates green; compact and split runtimes both deploy |
| 1 MVP                   | 11 Jan – 30 Apr 2027    | APT, OPD, EMR, PHR, BILL, IPD with 30-minute discharge, INS cashless, NTF, AIG summary, CON, RPT standard reports, HUB editor, ABHA M1 | A full OP and IP patient journey works end to end; discharge drill median ≤ 30 min; UAT signed by pilot hospital; security test passed                   |
| Pilot                   | May 2027                | Go-live at one hospital (compact profile) with hypercare                                                                               | 30 days stable: no P1 open, day-end reconciles, users trained                                                                                            |
| 2 Expansion             | Jun – Aug 2027          | LAB, NUR full, ER, MRD, INV, HR, QLT, ABDM M2/M3                                                                                       | ABDM certification; NABH indicator set live; second hospital live                                                                                        |
| 3 Specialty and finance | Sep – Dec 2027          | OT, ICU, DCU, RAD, BBK, CSSD, DIET, FIN, CRM, PRT, TEL, ONC, GRT, RPT builder                                                          | Third deployment (NABH HIS/EMR certification needs 3 live sites + M3)                                                                                    |
| 4 Operations            | Q1 2028                 | BME, AMB, advanced analytics, edge profile hardening                                                                                   | Feature-complete catalogue                                                                                                                               |

## 3. Phase 0 night-by-night schedule

Each lane gets two build runs a night: S = 1 run, M = 2 runs (one night), L = 4 runs (two nights). A story that follows a needs-human story waits one day for Pramod's approval. Six small services moved from squad alpha's lane to squad beta to balance the work: CORE-008, 012, 013, 014, 015 and 018. OPS-002 (exit review) moves to the end and now depends on DEP-004. Both changes will go into the backlog file.

| Night | Date       | Squad alpha (arkaa-platform, arkaa-docs)                                | Squad beta (arkaa-web, arkaa-deploy, template, small services) | Pramod validates next morning                                                  |
|-------|------------|-------------------------------------------------------------------------|----------------------------------------------------------------|--------------------------------------------------------------------------------|
| 1     | Mon 7 Dec  | DOC-001 guide, ADRs, data dictionary into repo · DOC-002 conventions    | — (bootstrap check)                                            | Docs render on GitHub; conventions readable                                    |
| 2     | Tue 8 Dec  | OPS-001 board, runbooks, schedule · CORE-001 Maven skeleton (start)      | DEP-001 Docker Compose dev stack                               | docker compose up brings up Postgres, Keycloak, Valkey, MinIO                  |
| 3     | Wed 9 Dec  | CORE-001 finish · CORE-002 shared kernel (start)                        | WEB-001 Angular workspace and design tokens                    | CI green on both repos; Storybook shows tokens                                 |
| 4     | Thu 10 Dec | CORE-002 finish · CORE-003 persistence, audit columns, RLS (start)      | WEB-004 component library (start)                              | Kernel types documented                                                        |
| 5     | Fri 11 Dec | CORE-003 finish **(needs Pramod)** · CORE-005 Keycloak security (start) | WEB-004 continue                                               | **Approve CORE-003**: cross-tenant test fails closed                           |
| 6     | Sat 12 Dec | CORE-005 finish **(needs Pramod)**                                      | DEP-002 reusable GitHub Actions                                | **Approve CORE-005**: token without tenant gets 401; permission check works    |
| 7     | Mon 14 Dec | CORE-004 transactional outbox                                           | CORE-013 file service · TPL-001 module template (start)        | Event appears after commit, not after rollback                                 |
| 8     | Tue 15 Dec | CORE-009 settings and custom fields                                     | TPL-001 continue                                               | Override hierarchy works via API                                               |
| 9     | Wed 16 Dec | CORE-010 Global Indicators                                              | TPL-001 finish · WEB-002 shell (start)                         | New module created from template builds                                        |
| 10    | Thu 17 Dec | CORE-011 number series · CORE-016 Hub pipelines (start)                 | WEB-002 finish · CORE-014 document service (start)             | Sign in to the shell; 50 parallel numbers have no gaps                         |
| 11    | Fri 18 Dec | CORE-016 continue                                                       | CORE-014 finish · WEB-003 remote loading (start)               | PDF generated with QR                                                          |
| 12    | Sat 19 Dec | CORE-016 finish · CORE-019 patient master (start)                       | WEB-003 finish · WEB-006 masters/config screens (start)        | Pipeline runs from YAML; unlicensed remote hidden                              |
| 13    | Mon 21 Dec | CORE-019 continue                                                       | WEB-006 finish · TPL-002 generator                             | Edit GI values and settings in UI                                              |
| 14    | Tue 22 Dec | CORE-019 finish **(needs Pramod)**                                      | CORE-012 audit · CORE-015 notifications                        | **Approve CORE-019**: registration API with duplicate check, Aadhaar encrypted |
| 15    | Wed 23 Dec | CORE-006 organisation service                                           | CORE-008 licence and flags                                     | Audit trail shows before/after                                                 |
| 16    | Thu 24 Dec | CORE-007 auth adapter · CORE-017 Hub processes (start)                  | WEB-007 registration screens (start)                           | Facility/ward/bed setup via API                                                |
| 17    | Fri 25 Dec | CORE-017 continue                                                       | WEB-007 finish **(needs Pramod)**                              | **Approve WEB-007**: register a patient in \< 60 s on the screen               |
| 18    | Sat 26 Dec | CORE-017 finish · CORE-021 compact assembly (start)                     | WEB-005 org/users/roles screens                                | Approval task appears in My Tasks                                              |
| 19    | Mon 28 Dec | CORE-021 finish · CORE-022 gateway (start)                              | WEB-008 workflow library, editor, monitor                      | Compact jar starts with chosen modules                                         |
| 20    | Tue 29 Dec | CORE-022 finish · CORE-020 encounter and order envelope                 | DEP-003 Helm charts and customer manifest                      | Gateway routes and rejects unlicensed calls                                    |
| 21    | Wed 30 Dec | Buffer / fixes from review                                              | DEP-004 integration environment and E2E smoke                  | Smoke suite green on integration                                               |
| 22    | Thu 31 Dec | Buffer / fixes                                                          | CORE-018 practitioner registry                                 | Practitioner linked to user                                                    |
| 23    | Fri 1 Jan  | OPS-002 Phase 0 exit review **(needs Pramod)**                          | Buffer / fixes                                                 | **Phase 0 exit**: run the exit demo script                                     |
| —     | 4–9 Jan    | Buffer week: hardening, performance baseline, docs                      | Buffer week                                                    | Sunday 10 Jan: Phase 1 kickoff review                                          |

Holidays: 25 Dec and 1 Jan are contributor nights as normal. Pramod's approvals for those days can move to the next morning without affecting the schedule beyond one night.

## 4. Phase 0 story-level tasks

Each story breaks into the tasks the contributor works through, the tests that prove it, and the check Pramod runs. Acceptance criteria are on each GitHub issue and in the Phase 0 Backlog workbook; the tasks below say how to get there.

### Docs and operations (arkaa-docs)

| ID      | Story                                  | Tasks                                                                                                                                                                                                         | Tests / evidence                                           | Pramod validates                 |
|---------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|----------------------------------|
| DOC-001 | Guide, ADRs, data dictionary into repo | Export Master Guide to docs/guide/\*.md per section; one ADR file per decision (001–024) from template; copy workbook + CSV per sheet to docs/data-dictionary/; export Specs 1–7 and this plan to docs/specs/ | Markdown lint; link checker; CSV row counts match workbook | Open README, follow 3 links      |
| DOC-002 | Conventions and story template         | conventions/coding.md (packages, naming, API, events, DB), story-template.md, definition-of-done.md, PR template; sync CONTRIBUTING.md template                                                                     | Lint; template used by next issue                          | Read coding.md once              |
| OPS-001 | Squad operations                       | Runbooks (planner, builder, reviewer, reporter), ops/schedule.md, board automation doc, contributor-log; labels verified                                                                                             | Dry run of planner on the board produces a correct plan    | Daily report arrives at 07:30    |
| OPS-002 | Phase 0 exit review                    | Checklist run, risks list, Phase 1 issues generated from Section 5 of this plan                                                                                                                               | All Phase 0 issues closed; E2E green                       | Run exit demo script; go / no-go |

### Platform (arkaa-platform)

| ID       | Story                           | Tasks                                                                                                                                                          | Tests / evidence                                                                | Pramod validates                                            |
|----------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-------------------------------------------------------------|
| CORE-001 | Maven skeleton and CI           | Parent POM, arkaa-bom, modules shared-kernel, platform-starter, services/\*, apps/compact; Spotless, Checkstyle, JaCoCo, ArchUnit, OWASP; GitHub Actions build | ./mvnw verify green locally and in CI                                           | CI badge green                                              |
| CORE-002 | Shared kernel                   | TenantContext, FacilityContext, UUID v7, Money, Quantity, refs, problem-details error model with codes                                                         | Unit tests ≥ 90%; property tests for Money rounding                             | Javadoc page for kernel                                     |
| CORE-003 | Persistence, audit columns, RLS | Base entity, auditing listener, version lock; per-transaction SET LOCAL app.tenant_id; Flyway RLS helper; non-owner DB role; Testcontainers base               | Tenant A/B raw SQL test returns 0 rows; optimistic lock test                    | **Approve**: read the RLS test and policy SQL               |
| CORE-004 | Outbox and events               | Outbox table per schema, envelope (CloudEvents fields), Modulith publication registry, Kafka relay (profile), idempotent consumer helper                       | Rollback publishes nothing; duplicate delivery handled once; Kafka profile test | Demo: event visible after commit                            |
| CORE-005 | Keycloak security               | JWT resource server, claim mapping, @RequiresPermission, data-scope filter, break-glass hook, method security                                                  | Keycloak Testcontainer: 401 no token, 403 no permission, scope filter test      | **Approve**: try a token for the wrong tenant               |
| CORE-022 | API gateway                     | Routes from config, tenant resolution, Valkey rate limit, traceparent, problem-details errors, licence check filter                                            | Route, 429 and 403 tests                                                        | Call an unlicensed module through gateway                   |
| CORE-006 | Organisation service            | OpenAPI first; tables per dictionary; CRUD + search; bed status from events; events                                                                            | Contract tests; RLS test per table                                              | Create facility, ward, beds via Swagger                     |
| CORE-007 | Auth service adapter            | User sync with Keycloak admin API, roles, permissions from module.yaml, effective-permissions API, segregation rules                                           | Integration with Keycloak; SoD test                                             | Create a user; see effective permissions                    |
| CORE-008 | Licence and flags               | Tables, entitlement API, filter, dependency check, flag evaluation, 5-min cache                                                                                | Licence dependency and expiry tests                                             | Disable a module; API returns 403                           |
| CORE-009 | Settings and custom fields      | Key master, values with inheritance, versioning, ext JSONB validator                                                                                           | Resolution order test; invalid custom value rejected                            | Override a key per facility                                 |
| CORE-010 | Global Indicators               | GI tables, seed GI-0001..0041 from dictionary, cached lookup API, locked values                                                                                | Seed count test; locked value test                                              | List GI:TITLE values                                        |
| CORE-011 | Number series                   | Pattern parser, resets, row-lock gap-free allocation, sequence-based fast path                                                                                 | 1,000 parallel allocations: no duplicate, no gap                                | Create UHID series and allocate                             |
| CORE-012 | Audit service                   | Partitioned audit_log, hash chain, consumer, read-audit annotation, tamper-check job                                                                           | Chain break detected; UPDATE refused                                            | View audit for a change                                     |
| CORE-013 | File service                    | Presigned upload/download, MIME sniffing, size limits, ClamAV scan hook, metadata                                                                              | Oversize refused; EICAR quarantined; expired URL refused                        | Upload and download a file                                  |
| CORE-014 | Document service                | Template store (HTML + Handlebars), PDF render, QR verify endpoint, versions                                                                                   | Golden-file PDF test; QR verify test                                            | Print a sample registration card                            |
| CORE-015 | Notification service            | Templates, rules (CEL), log, provider SPI with console stub, dedupe                                                                                            | Rule fires once per event; quiet hours                                          | See a console message for a test event                      |
| CORE-016 | Hub pipelines                   | JSON Schema for definitions, versions, dry-run, steps (source, filter, map, lookup, aggregate, validate, write, dump), CEL, resume after restart               | Pipeline golden tests; restart-resume test                                      | Run patient import pipeline on a sample CSV                 |
| CORE-017 | Hub processes and tasks         | Steps (condition, parallel, human task, approval, wait, timer, notify, compensate), task inbox API, discount approval sample                                   | Timer and escalation tests; idempotent trigger                                  | Approve a sample discount task                              |
| CORE-018 | Practitioner registry           | Tables and APIs, link to user, privileges                                                                                                                      | CRUD + RLS tests                                                                | Create a doctor with council number                         |
| CORE-019 | Patient master                  | Five patient tables per Registration Screen sheet; encryption + blind index; duplicate scoring; list/search/export; import via Hub                             | Duplicate scoring cases; encryption at rest; search by last-4 + blind index     | **Approve**: register via API, check masking and duplicates |
| CORE-020 | Encounter and orders envelope   | encounter, care_episode, orderable master, service_order (+item), events                                                                                       | State transition tests                                                          | Create encounter and order via API                          |
| CORE-021 | Compact assembly                | Manifest-driven module selection, single image, boots on dev stack                                                                                             | Smoke: tenant → user → patient                                                  | Start compact with 3 modules                                |

### Web (arkaa-web)

| ID      | Story                | Tasks                                                                                                                                                     | Tests / evidence                                                     | Pramod validates                 |
|---------|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------|
| WEB-001 | Angular workspace    | Nx/Angular workspace, apps/shell, libs/ui, libs/core, libs/remote-template; tokens from Frontend Spec; ESLint, Prettier, Vitest, Playwright; Storybook    | CI green; token snapshot                                             | Open Storybook                   |
| WEB-002 | Shell                | OIDC PKCE, facility switcher, permission menus, patient banner slot, idle timeout, shortcuts                                                              | Playwright login; menu hidden without permission                     | Sign in as two roles             |
| WEB-003 | Remote loading       | Native Federation host, manifest from licence API, error card per remote                                                                                  | Unlicensed remote not loaded; failure isolated                       | Toggle licence and refresh       |
| WEB-004 | Screen components    | Data table (search types, filters, paging, export, shortcuts), drawer form, field components (masked ID, mobile, pincode, date+age, file repeater, photo) | Storybook stories; axe; unit tests                                   | Try components in Storybook      |
| WEB-005 | Org and user admin   | TEN-S01..S04, IAM-S01..S03 against real APIs                                                                                                              | Playwright flows                                                     | Set up a ward and a user         |
| WEB-006 | Masters and config   | MDM-S01/S02, CFG-S01, NUM-S01                                                                                                                             | Playwright flows                                                     | Add a GI value; change a setting |
| WEB-007 | Patient registration | PAT-S01, S05, S06, S07, S09 with field rules from the sheet; duplicate dialog; print                                                                      | Playwright: register, duplicate warning, MLC photo rule; timing test | **Approve**: register in \< 60 s |
| WEB-008 | Hub UI               | HUB-S01..S04: library, YAML editor with validate and dry-run, monitor, My Tasks                                                                           | Playwright publish and dry-run                                       | Publish a workflow version       |

### Deploy and template (arkaa-deploy, arkaa-module-template)

| ID      | Story                   | Tasks                                                                                                    | Tests / evidence                          | Pramod validates         |
|---------|-------------------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------|--------------------------|
| DEP-001 | Dev stack               | Compose: PostgreSQL 17, Keycloak realm import, MinIO, Valkey, Mailpit, Kafka profile; make up/down/reset | CI job starts the stack and checks health | make up on laptop        |
| DEP-002 | Reusable workflows      | java-build, angular-build, image-build (GHCR), trivy, release                                            | Used by platform and web repos            | Workflow runs visible    |
| DEP-003 | Helm and manifest       | Chart per runtime, values from customer manifest schema, Argo CD app-of-apps                             | Helm lint; kind install                   | Read customers/demo.yaml |
| DEP-004 | Integration env and E2E | k3d in CI; deploy compact + web; Playwright login → facility → patient                                   | E2E on every merge                        | Open integration env     |
| TPL-001 | Module template         | module.yaml, CONTRIBUTING.md, spec/, contracts, -api/-core/-boot/-ui, ArchUnit, Flyway baseline                | Template builds against BOM snapshot      | —                        |
| TPL-002 | Generator               | new-module.sh CODE NAME SCHEMA, dry run, creates repo via gh                                             | CI generates a sample module              | Run dry-run once         |

## 5. Phase 1 MVP stories by week

The MVP has 54 stories over 16 weeks. The Squad alpha builds backend services and the Squad beta builds the matching screens one step behind. Each story is done when the acceptance tests named in its module spec pass (e.g. TC-APT-01..05), so specs, stories and tests share one set of IDs. OPS-002 generates these as GitHub issues at the Phase 0 exit. **Bold** = needs Pramod's approval.

| Week | Starts | Squad alpha (services)                                                                                               | Squad beta (screens and tests)                                                                               | Sunday demo / validation                                                          |
|------|--------|----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| 1    | 11 Jan | P1-CON-01 notices and consents · P1-NTF-01 SMS (DLT) and WhatsApp providers                                          | P1-PRC-01 practitioner screens · P1-NTF-02 notification screens                                              | Consent at registration; test SMS delivered (TC-CON-01, TC-NTF-01..04)            |
| 2    | 18 Jan | P1-APT-01 schedules and slots · P1-APT-02 booking, reschedule, no-show                                               | P1-APT-03 schedule and booking screens                                                                       | Book, reschedule, follow-up free (TC-APT-01, 02, 04, 05)                          |
| 3    | 25 Jan | P1-APT-04 queue tokens · **P1-PAT-01 ABHA M1 and Scan & Share** (sandbox)                                            | P1-APT-05 token console and TV board · P1-PAT-02 ABHA UI and kiosk                                           | Scan & Share check-in in sandbox (TC-APT-03)                                      |
| 4    | 1 Feb  | P1-BILL-01 service, tax, tariff masters · P1-BILL-02 charge capture engine                                           | P1-BILL-03 billing master screens                                                                            | Tariff per payer; charge appears from an event (TC-BILL-01)                       |
| 5    | 8 Feb  | **P1-BILL-04 OP bill, receipts, split modes, idempotency** · P1-BILL-05 cashier session and day-end                  | P1-BILL-06 collection, OP bill, search, day-end screens                                                      | OP bill and day-end balance (TC-BILL-04..06)                                      |
| 6    | 15 Feb | P1-OPD-01 visit, vitals, referrals, admission advice                                                                 | P1-OPD-02 OPD screens and doctor worklist                                                                    | Visit → vitals → worklist flag (TC-OPD-01..05)                                    |
| 7    | 22 Feb | P1-EMR-01 notes, templates, problems, allergies · P1-EMR-02 CPOE through ORD                                         | P1-EMR-03 chart, consultation, templates screens                                                             | Consultation with order set (TC-EMR-03, TC-ORD-01..04)                            |
| 8    | 1 Mar  | **P1-EMR-04 prescription with safety checks** · P1-EMR-05 results inbox and acknowledgement                          | P1-EMR-06 order entry, prescription writer, results viewer, print                                            | Allergy hard stop; 3-minute consult (TC-EMR-01, 02, 04..06)                       |
| 9    | 8 Mar  | P1-PHR-01 outlets, batches, stock, lite purchase/GRN · P1-PHR-02 OP dispensing and H1 register                       | P1-PHR-03 pharmacy screens (dispense, OTC, purchase, stock, outlets)                                         | FEFO dispense, H1 entry (TC-PHR-01..03, 06)                                       |
| 10   | 15 Mar | P1-IPD-01 admission request, estimate, admission, bed board · P1-IPD-02 transfers and bed charge rules               | P1-IPD-03 admission, bed board, transfer, census, passes screens                                             | Admit to bed; ICU transfer charges (TC-IPD-01, 02)                                |
| 11   | 22 Mar | P1-BILL-07 deposits, IP running bill, packages · P1-PHR-04 IP indents and returns                                    | P1-BILL-08 running bill, deposit, package screens · P1-PHR-05 IP issue, returns, registers                   | Package over-limit; IP returns credit (TC-BILL-02, TC-PHR-04, 05)                 |
| 12   | 29 Mar | P1-IPD-04 discharge plan, lanes and timers (Hub process) · P1-NUR-01 vitals chart and discharge checklist (lite)     | P1-IPD-05 discharge planning board and clearance tracker · P1-NUR-02 vitals and checklist screens            | Lanes turn amber/red on time (TC-IPD-04, 05, TC-NUR-05)                           |
| 13   | 5 Apr  | **P1-AIG-01 AI gateway, masking, grounded living summary** · P1-IPD-06 summary versions and death record             | P1-IPD-07 summary review and sign, death screens · P1-AIG-02 AI usage screen                                 | Draft with sources in \< 30 s (TC-AIG-01..05, TC-IPD-06, 07)                      |
| 14   | 12 Apr | P1-INS-01 payers, coverage, pre-auth, IRDAI clocks · P1-INS-02 enhancement, final authorisation, payer split         | P1-INS-03 insurance desk screens and case board                                                              | 1-hour and 3-hour clocks; split bill (TC-INS-01..04)                              |
| 15   | 19 Apr | **P1-BILL-09 IP final bill, discount approvals, refunds, credit notes** · P1-RPT-01 read models and standard reports | P1-BILL-10 final bill, refunds, approval queue, unbilled report · P1-RPT-02 library and management dashboard | Final bill locks; revenue reconciles (TC-BILL-03, 07, TC-RPT-01..04)              |
| 16   | 26 Apr | P1-INS-04 claim submission and settlement (basic) · P1-HARD-01 performance, security and fix-up                      | P1-E2E-01 full OP and IP journey suite · P1-E2E-02 discharge drill automation                                | **MVP exit**: discharge drill median ≤ 30 min (TC-IPD-03); pen test; UAT sign-off |

UAT with the pilot hospital runs in weeks 15–16 on the UAT environment, using the acceptance tests as the script. Defects found go to the top of the next night's plan.

## 6. Phases 2–4 module order

Later modules are built in the order customers ask for them most, each from the module template and its spec. Story breakdowns for each phase are generated two weeks before it starts, from the spec's screens and TC tests, so they reflect the latest decisions.

| Phase | Months             | Order                                    | Why this order                                       | External dependency                                          |
|-------|--------------------|------------------------------------------|------------------------------------------------------|--------------------------------------------------------------|
| 2     | Jun 2027           | LAB (full LIS, analysers)                | Biggest gap after MVP; revenue and TAT               | Analyser vendor protocols at pilot site                      |
| 2     | Jun–Jul            | NUR full (eMAR, assessments, handover)   | Patient safety and NABH                              | Barcode printers and scanners                                |
| 2     | Jul                | ER and MLC                               | Most hospitals need it before go-live of second site | —                                                            |
| 2     | Jul                | MRD and coding                           | Claims and NABH records                              | —                                                            |
| 2     | Jul–Aug            | INV procurement                          | Pharmacy purchase moves to INV                       | —                                                            |
| 2     | Aug                | HR, roster, payroll                      | Asked by mid-size hospitals                          | Biometric device API                                         |
| 2     | Aug                | QLT and NABH indicators                  | NABH readiness                                       | —                                                            |
| 2     | Jun–Aug (parallel) | ABDM M2/M3 and DHIS                      | Certification takes calendar time                    | ABDM sandbox approval, then production approval per facility |
| 3     | Sep                | OT, CSSD                                 | Surgical hospitals                                   | —                                                            |
| 3     | Oct                | ICU, DCU                                 | Critical care and dialysis                           | Monitor/ventilator gateways                                  |
| 3     | Oct–Nov            | RAD, BBK                                 | Diagnostic hospitals; blood centre licence rules     | PACS vendor at site                                          |
| 3     | Nov                | FIN, GRT                                 | Accounts teams; trusts and charities                 | Tally/SAP formats                                            |
| 3     | Nov–Dec            | PRT, TEL, CRM                            | Patient experience                                   | Video provider contract                                      |
| 3     | Dec                | ONC, DIET, RPT builder and profitability | Specialty packs and analytics                        | Cancer registry format                                       |
| 4     | Q1 2028            | BME, AMB, edge profile hardening         | Operations completeness                              | AERB, vehicle tracking                                       |

## 7. Test strategy, environments and release validation

Testing is layered so most defects are caught in seconds by unit tests and only a few slow end-to-end tests are needed. Every acceptance test in the specs is automated at the lowest layer that can prove it.

### Test layers

| Layer          | Scope                                                                                                     | Tool                                                  | When it runs                        | Owner             |
|----------------|-----------------------------------------------------------------------------------------------------------|-------------------------------------------------------|-------------------------------------|-------------------|
| Unit           | Domain rules (BR-\*), calculations, validators                                                            | JUnit 5, Vitest                                       | Every commit                        | Builder contributor     |
| Integration    | Repositories, APIs, RLS, outbox, Keycloak                                                                 | Testcontainers, Spring Boot test                      | Every PR                            | Builder contributor     |
| Architecture   | Layers, module boundaries, schema isolation                                                               | ArchUnit, Spring Modulith                             | Every PR                            | Automatic         |
| Contract       | API and event schemas between modules                                                                     | OpenAPI/AsyncAPI diff, consumer-driven contract tests | Every PR                            | Builder contributor     |
| UI component   | Components, accessibility                                                                                 | Storybook tests, axe                                  | Every PR (web)                      | squad beta             |
| End to end     | Patient journeys across modules                                                                           | Playwright on integration env                         | Every merge (smoke), nightly (full) | squad beta             |
| Performance    | Registration \< 1 s p95, search \< 300 ms p95, 200 concurrent users per facility, day-end on 10,000 bills | k6                                                    | Weekly and before release           | squad alpha            |
| Security       | SAST, dependencies, secrets, DAST (OWASP ZAP), external pen test before pilot                             | CodeQL, Trivy, gitleaks, ZAP                          | Every PR / weekly / pre-release     | Both + vendor     |
| Data migration | Legacy import validation (patients, masters, balances)                                                    | Hub pipelines with reconciliation reports             | Per customer onboarding             | Implementation    |
| UAT            | Real users run TC scripts on UAT env                                                                      | Test scripts from specs                               | Before each go-live                 | Hospital + Pramod |

### Environments

| Env         | Purpose                  | Data                                 | Deploys                                              |
|-------------|--------------------------|--------------------------------------|------------------------------------------------------|
| Local       | Contributor and developer work | Synthetic seed                       | make up                                              |
| Dev         | Latest main              | Synthetic seed, reset weekly         | Auto on merge                                        |
| Integration | E2E and demos            | Synthetic, realistic volume          | Auto on merge after smoke                            |
| UAT         | Customer acceptance      | Customer masters, anonymised samples | Release candidate tag, manual approval               |
| Production  | Live hospital            | Real                                 | Tagged release via Argo CD, approval + change window |

### Release validation (each release to UAT or production)

1.  Release notes generated from merged PRs; migrations listed with expand/contract step.

2.  Full E2E and performance suites green on the release candidate.

3.  Security scan report with no high/critical findings.

4.  Backup taken and restore tested on a copy within the last 7 days.

5.  Rollback plan: previous image tags and migration compatibility confirmed.

6.  Pramod (and the hospital for production) approves the release in GitHub environments.

7.  Post-deploy smoke in the target environment; 30-minute watch of dashboards.

## 8. Risks and fallbacks

| Risk                                                                           | Likelihood | Impact                               | Early sign                                  | Fallback                                                                                                 |
|--------------------------------------------------------------------------------|------------|--------------------------------------|---------------------------------------------|----------------------------------------------------------------------------------------------------------|
| squad beta scheduled runs via squad beta comments don't fit the plan's timing or limits | Medium     | Squad beta stalls                    | squad beta PRs missing in the 07:30 report       | Run Squad beta stories in squad alpha's lane (slower) or trigger squad beta from GitHub Actions on schedule        |
| Contributors produce code that passes tests but misses intent                        | Medium     | Rework                               | Pramod's spot checks fail                   | Tighter acceptance criteria; reviewer prompt checks spec TC IDs; more needs-human stories in risky areas |
| Pramod unavailable for approvals                                               | Medium     | Needs-human stories block dependants | Approvals older than 24 h                   | Planner reorders to non-blocked stories; buffer nights absorb up to 3 days                               |
| ABDM sandbox/production approval takes long                                    | High       | M1/M2 dates slip                     | No sandbox credentials by week 2 of Phase 1 | Keep ABHA behind a feature flag; ship MVP without it; finish when approved                               |
| Payer/TPA integrations vary                                                    | High       | Manual effort at insurance desk      | Pilot payers not on NHCX                    | Manual upload workflow with clocks still tracked                                                         |
| AI model quality or cost                                                       | Medium     | Discharge summary trust              | Low acceptance rate in AIG-S02              | Template-only mode always available; tune prompts on golden set                                          |
| Scope creep from pilot hospital                                                | High       | MVP date slips                       | New requests weekly                         | Change requests go to Phase 2 unless they block go-live; Hub/config first                                |
| Regulatory change (GST, IRDAI, DPDP rules)                                     | Medium     | Rework in billing/consent            | Notifications from regulators               | Rules live in config/tax categories, not code                                                            |
