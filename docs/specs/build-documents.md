# Arkaa HMS — Build Documents (PRD, Architecture, Security, Frontend, Tickets)

Dec 4, 2026 · @Pramod

These five documents are the short, build-facing companions to the Master Architecture & Product Guide v2 and the Data Dictionary workbook. Every AI coding session starts from them: they say what we build (PRD), with what (Architecture), who may do what (Security), how it looks (Frontend) and in which order (Tickets). Where the guide or workbook already holds the detail, this document points to it instead of repeating it.

| Document                   | Answers                                        | Detail lives in                         |
|----------------------------|------------------------------------------------|-----------------------------------------|
| 1\. PRD                    | What and why, for whom, what counts as success | Guide sections 3, 4, 13, 14             |
| 2\. Technical Architecture | Stack, folders, schema, configuration          | Guide 5–8, 12, 17; Data Dictionary      |
| 3\. Security & Access      | Login, roles, data isolation, failures         | Guide 16; Data Dictionary (authservice) |
| 4\. Frontend Specification | Design system and integrations                 | Registration Screen sheet; ADR 011–014  |
| 5\. Feature Ticket List    | Build order, acceptance, priority              | Phase 0 Backlog workbook; GitHub issues |

When these are approved they are copied into arkaa-docs/docs/ as markdown (ticket DOC-001), so both squads read them from the repo.

### Detailed documents

This doc is the summary. The full detail lives in nine area docs:

| Doc | Contents                                                                                                                      |
|-----|-------------------------------------------------------------------------------------------------------------------------------|
| Doc | 15 platform modules: SA, SHL, TEN, IAM, ENT, CFG, MDM, NUM, AUD, CON, DOC, NTF, FIL, HUB, AIG                                 |
| Doc | PRC, PAT (finalised registration), ENC, ORD, APT, OPD, IPD (30-minute discharge), ER                                          |
| Doc | EMR, NUR, OT, ICU, DCU, MRD, ONC                                                                                              |
| Doc | LAB, RAD, BBK                                                                                                                 |
| Doc | PHR, INV, CSSD, DIET, BME                                                                                                     |
| Doc | BILL, INS, FIN, GRT                                                                                                           |
| Doc | HR, CRM, PRT, TEL, ABDM, QLT, RPT, AMB                                                                                        |
| Doc | Daily operating model, quality gates, Phase 0 night-by-night schedule, story tasks, Phase 1 weekly plan, test strategy, risks |
| Doc | Deployment, hospital onboarding, go-live, monitoring, incidents, backup and DR, security and breach response                  |

Each module spec has screens, workflows, business rules (BR-), permissions, data, events, edge cases and acceptance tests (TC-). The Phase 1 stories reuse those test IDs.

## 1. Product Requirements Document (PRD)

Arkaa HMS gives small and mid-size Indian hospitals one system for front office, clinical, pharmacy, billing and insurance work, bought module by module, with discharge done in 30 minutes instead of 3–4 hours.

### 1.1 Problem statement

- Patients wait hours to leave hospital after the doctor says they can go, because the discharge summary, pharmacy returns, final bill and insurer approval happen one after another, mostly by hand.

- Hospitals of 20–300 beds run a mix of paper, Excel and old software; the same patient is typed in three times and charges are missed (revenue leakage).

- Every hospital works a little differently, but current vendors need a code change and a release for each small difference.

- Regulations keep moving: ABDM (health IDs and record sharing), IRDAI 1-hour / 3-hour cashless rules, DPDP data protection, NABH accreditation. Old systems cannot keep up.

### 1.2 Target users

| User                           | Profile and tech comfort                                     | Wants                                                                         | Frustrated by                                      |
|--------------------------------|--------------------------------------------------------------|-------------------------------------------------------------------------------|----------------------------------------------------|
| Front office executive         | 20–35, uses phone apps daily, fast typist, moderate PC skill | Register a patient in under a minute, short queues                            | Re-typing, slow search, duplicate records          |
| Consultant doctor              | 30–60, busy, low patience for software                       | See the patient's story on one screen, prescribe fast, sign summaries quickly | Clicks, typing notes, chasing results              |
| Ward nurse                     | 22–45, shift work, often shares a PC                         | Know what is due now; record quickly                                          | Paper charts, unclear orders, duplicate entry      |
| Pharmacist                     | 25–50, counter pressure                                      | Dispense the right batch fast; registers done automatically                   | Stock mismatch, expiry losses, inspector paperwork |
| Cashier / billing executive    | 22–40, numbers-focused                                       | Correct bill first time, day-end that tallies                                 | Missed charges, manual package adjustments         |
| Insurance (TPA) desk           | 25–45, phone and portal heavy                                | Pre-auth and final approval without delay; fewer deductions                   | Assembling documents, tracking many portals        |
| Hospital owner / administrator | 35–65, decision maker                                        | Occupancy, revenue, discharge time, leakage at a glance                       | Data in many places, vendor lock-in, slow changes  |
| Patient and attendant          | Any age, smartphone with WhatsApp                            | Short waits, bills and reports on WhatsApp, quick discharge                   | Queues, repeated forms, waiting for discharge      |

### 1.3 Product vision

The hospital platform an Indian hospital can switch on module by module and reshape without a release — and that discharges patients in 30 minutes.

### 1.4 Core features

| Feature                                                        | Description                                                                                             | Priority (MVP)   |
|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|------------------|
| Platform core                                                  | Tenants, facilities, users and roles, settings, masters, number series, audit, documents, notifications | Must             |
| Workflow & Integration Hub                                     | Edit-and-upload workflows, approvals and integrations without deployment                                | Must             |
| Patient registration                                           | Finalised registration screen, duplicate check, documents, fee, first visit                             | Must             |
| ABHA (ABDM M1)                                                 | Create / verify ABHA at registration                                                                    | Must             |
| Appointments & queue                                           | Schedules, booking, tokens, display board, Scan & Share                                                 | Must             |
| OPD                                                            | Visit, vitals station, doctor worklist                                                                  | Must             |
| EMR                                                            | Notes, problems, allergies, e-prescription with safety checks, orders                                   | Must             |
| Billing                                                        | Tariffs per payer, packages, charge capture, OP and IP bills, deposits, refunds, day-end                | Must             |
| Pharmacy                                                       | Dispensing, OTC, IP issues, returns, stock, statutory registers                                         | Must             |
| IPD                                                            | Admission, bed board, transfers, discharge planning, census                                             | Must             |
| Living discharge summary (AI)                                  | Summary built during the stay; review and sign in minutes                                               | Must             |
| Insurance desk                                                 | Coverage, pre-auth (1 h clock), enhancements, final authorisation (3 h clock), claims                   | Must             |
| Reports                                                        | Census, revenue, collections, discharge time, unbilled services                                         | Must             |
| WhatsApp messages                                              | Bills, prescriptions, summaries, reminders in patient's language                                        | Should           |
| Lab (LIS), Nursing eMAR, ER                                    | Phase 2                                                                                                 | Should (Phase 2) |
| OT, ICU, Radiology, Finance, HR, Oncology, Grants, Patient app | Phase 3+                                                                                                | Nice (later)     |

### 1.5 App flows

**A. Hospital setup (tenant admin, once)**

1.  Arkaa creates the tenant and licenses modules.

2.  Admin logs in, fills hospital profile, facilities, departments, wards and beds.

3.  Admin creates users and assigns roles; sets tariffs, packages, number series and print templates.

4.  Admin reviews shipped workflows (discharge clearance, discount approval) and adjusts them if needed.

**B. OPD visit**

1.  Patient scans the QR at the counter or is searched by mobile / UHID; new patients are registered (duplicate check runs on mobile).

2.  Fee collected (pay-first) → token issued → display board calls the token.

3.  Nurse records vitals at the vitals station.

4.  Doctor opens the worklist, writes the note from a template, diagnoses, prescribes and orders tests, signs.

5.  Patient pays for orders once; pharmacy dispenses; prescription and bill arrive on WhatsApp.

**C. Inpatient stay and discharge**

1.  Doctor requests admission → front office shares estimate → deposit or insurer pre-auth → bed allotted → wristband printed.

2.  During the stay every order, dispense and bed-day becomes a charge automatically; the discharge summary refreshes daily.

3.  Evening before: doctor marks "likely discharge" → pharmacy, billing and insurance start preparing.

4.  Morning rounds: doctor orders discharge and signs the pre-built summary → five clearance lanes close in parallel → bed released → summary and bill on WhatsApp.

**D. Cashless claim**

1.  Insurance desk captures policy at admission → pre-auth packet built automatically → submitted → 1-hour clock shown.

2.  Queries and enhancements tracked on the case board.

3.  Final bill → final authorisation request sent at once → 3-hour clock shown → approval → discharge → claim file → settlement and deductions recorded.

### 1.6 MVP

MVP = Phase 0 (platform core, workflow hub, patient master, web shell) + Phase 1 (appointments, OPD, EMR, billing, pharmacy, IPD, living discharge summary, insurance desk, basic reports, ABHA M1), live at one paying hospital of 30–150 beds, deployed either as cloud SaaS or one on-site server.

### 1.7 Success metrics

| Area         | Metric                                                                 | Target at pilot go-live + 90 days      |
|--------------|------------------------------------------------------------------------|----------------------------------------|
| Discharge    | Discharge order to bed release, cash patients (median)                 | ≤ 60 min; 30 min for 50% of discharges |
| Discharge    | Summary ready for sign-off after order                                 | ≤ 5 min                                |
| Front office | New patient registration time                                          | ≤ 60 s                                 |
| OPD          | Token to doctor call (median)                                          | Down 30% vs baseline                   |
| Revenue      | Unbilled services at final bill                                        | \< 0.5% of IP revenue                  |
| Insurance    | Pre-auth and final-auth requests with tracked clock                    | 100%                                   |
| Flexibility  | Hospital change requests met by configuration or workflow (no release) | ≥ 90%                                  |
| Reliability  | Monthly availability of OPD, IPD, billing, pharmacy                    | ≥ 99.9%                                |
| Adoption     | Daily active staff users / licensed users                              | ≥ 80%                                  |
| Business     | Paying hospitals                                                       | 1 by Phase 1 gate, 3 by Phase 3 gate   |

### 1.8 Not building in version one

- OT, ICU, radiology, blood bank, CSSD, diet, assets, ambulance.

- Finance general ledger, HR and payroll (export to Tally / existing payroll instead).

- Native mobile apps (PWA only), telemedicine, ambient voice notes.

- ABDM record sharing (M2/M3) and NHCX claims (Phase 2).

- Countries other than India; multi-currency.

## 2. Technical Architecture Document

Java services on PostgreSQL behind one gateway, an Angular staff app, and open-source infrastructure that runs the same on one server or on Kubernetes. Reasons for each choice are the ADRs in the Master Guide section 6.

### 2.1 Tech stack

| Layer                     | Technology                                                                        | Version (pin in BOM / package.json) |
|---------------------------|-----------------------------------------------------------------------------------|-------------------------------------|
| Language                  | Java                                                                              | 25 LTS                              |
| Backend framework         | Spring Boot, Spring Modulith, Spring Security, Spring Data JPA, JdbcClient        | Boot 4.0.x, Modulith 2.x            |
| API gateway               | Spring Cloud Gateway                                                              | release train matching Boot 4       |
| Database                  | PostgreSQL                                                                        | 17 (18 allowed)                     |
| Migrations                | Flyway                                                                            | 11.x                                |
| Identity                  | Keycloak (OIDC / OAuth 2.1)                                                       | 26.x                                |
| Cache, locks, rate limits | Valkey                                                                            | 8.x                                 |
| Events                    | Transactional outbox; Kafka only in distributed mode                              | Kafka 3.9+ / Redpanda               |
| Files                     | S3-compatible (AWS S3 or MinIO)                                                   | current                             |
| Expressions (Hub rules)   | CEL for Java                                                                      | current                             |
| FHIR (ABDM, NHCX)         | HAPI FHIR                                                                         | 8.x                                 |
| Staff web app             | Angular, standalone components, signals, Native Federation                        | 20+                                 |
| UI kit                    | PrimeNG + Tailwind CSS tokens                                                     | PrimeNG 20+, Tailwind 4             |
| Patient portal            | Next.js (PWA)                                                                     | 15+                                 |
| Testing                   | JUnit 5, Testcontainers, ArchUnit, Spring Modulith tests; Vitest/Jest, Playwright | current                             |
| Build                     | Maven (wrapper), pnpm                                                             | Maven 3.9+, Node 22 LTS             |
| Observability             | OpenTelemetry, Prometheus, Loki, Tempo, Grafana                                   | current                             |
| Delivery                  | GitHub Actions, GHCR images, Helm, Argo CD                                        | current                             |

### 2.2 Repositories and folder structure

Five repositories now; one repository per module is generated from the template when that module starts.

arkaa-platform/  
pom.xml \# parent; imports arkaa-bom  
arkaa-bom/ \# versions for every module repo  
shared-kernel/ \# TenantContext, Money, Refs, errors, event envelope, outbox  
platform-starter/ \# security, persistence base, RLS, audit hooks, OpenAPI, observability  
services/  
organisation-service/ \# each service: -api, -core, -boot (same layout as a module)  
auth-service/  
licence-service/  
configuration-service/ \# settings, custom fields, global indicators, number series  
audit-service/ file-service/ document-service/ notification-service/  
workflow-service/ \# Hub engine  
ai-service/ \# AI Gateway  
practitioner-service/ patient-service/ encounter-service/ order-service/  
gateway/ \# Spring Cloud Gateway app  
apps/compact/ \# assembles licensed services into one runtime from a manifest  
  
\<any\>-service or arkaa-module-\<code\>/  
\<x\>-api/ \# public interfaces + DTOs (only thing others may depend on)  
\<x\>-core/src/main/java/com/arkaa/\<x\>/  
domain/ application/ adapter/in/web/ adapter/in/event/ adapter/out/persistence/ adapter/out/client/  
\<x\>-core/src/main/resources/db/migration/\<schema\>/ \# Flyway, own schema only  
\<x\>-boot/ \# runnable service  
contracts/openapi.yaml contracts/asyncapi.yaml  
spec/ \# screens, fields, rules, acceptance  
CONTRIBUTING.md docs/context.md  
  
arkaa-web/  
apps/shell/src/app/core/ \# sign-in, layout, menus, patient banner, remote loader  
apps/shell/src/app/features/\<domain\>/ \# admin, masters, organisation, workflow ... until moved into module remotes; each domain has up to data-access, feature-\*, ui, util (frontend standard §2)  
apps/template-remote/src/app/features/template/ \# plug-in remote template, same layout (ADR-027)  
libs/ui/ \# design system components (section 4)  
libs/core/ \# auth, http, tenant, i18n, error handling  
  
arkaa-deploy/  
compose/dev.yml compose/compact.yml  
charts/\<runtime\>/ customers/\<tenant\>.yaml .github/workflows/ (reusable)  
  
arkaa-docs/  
docs/ (guide, these documents) adr/ data-dictionary/ conventions/ backlog/ ops/

### 2.3 Database schema (plain English)

One PostgreSQL database per deployment; one schema per service (authservice, patientservice, billingservice …). Every table has an id (UUID v7), tenant_id, audit columns (created_at/by, updated_at/by, version), and most have facility_id. The full list — 215 tables, about 3,100 fields — is the Data Dictionary workbook; the core relationships are:

- **organisationservice**: a tenant has facilities; a facility has departments and wards; a ward has rooms; a room has beds.

- **authservice**: users have roles per facility through user_role_map; roles hold permissions (MODULE.SCREEN.ACTION).

- **configurationservice**: global indicators hold detail values (every dropdown); config keys have values at tenant → facility → department level; number series issue UHID, IP no, invoice no.

- **patientservice**: a patient (UHID) has relations, flags, documents and registrations.

- **encounterservice**: a patient has encounters (OP, IP, ER); everything clinical and financial points to an encounter.

- **orderservice**: an encounter has service orders; each order has items fulfilled by lab, radiology, OT and others.

- **ipdservice**: an IP encounter has one admission, many bed occupancies and transfers, one discharge plan and versioned discharge summaries.

- **billingservice**: an encounter has charge lines (from events); an invoice groups charge lines; receipts pay invoices or deposits; tariffs price services per payer.

- **insuranceservice**: a patient has coverages; an admission has a pre-auth, enhancements, a final authorisation and a claim with deductions.

- **workflowservice**: definitions have versions; runs have steps and human tasks.

No table reads another schema; services exchange ids, API calls and events.

### 2.4 Environment and configuration

| Variable                                             | Used by                      | Example / note                                          |
|------------------------------------------------------|------------------------------|---------------------------------------------------------|
| ARKAA_PROFILE                                        | all                          | compact, saas, distributed, edge                        |
| ARKAA_MODULES                                        | compact app                  | Comma list of licensed module codes                     |
| DB_URL, DB_USER, DB_PASSWORD                         | each service                 | One DB login per service, granted only its schema       |
| OIDC_ISSUER_URI, OIDC_CLIENT_ID, OIDC_CLIENT_SECRET  | services, gateway            | Keycloak realm per tenant group                         |
| VALKEY_URL                                           | gateway, services            | Cache, rate limits, locks                               |
| S3_ENDPOINT, S3_BUCKET, S3_ACCESS_KEY, S3_SECRET_KEY | file-service                 | MinIO on premise                                        |
| KAFKA_BOOTSTRAP                                      | distributed profile only     | Unset in compact                                        |
| FIELD_ENCRYPTION_KEY_REF                             | patient, HR, billing         | Reference to KMS / vault key, never the key itself      |
| BLIND_INDEX_KEY_REF                                  | patient-service              | HMAC key reference for ID search                        |
| AI_ROUTE\_\*                                         | ai-service                   | Model provider endpoint and region per route            |
| SMS\_\*, WHATSAPP\_\*                                | notification-service         | Provider, sender id, DLT entity id; secret refs         |
| ABDM_CLIENT_ID, ABDM_CLIENT_SECRET, ABDM_BASE_URL    | patient-service, abdm module | Sandbox vs production                                   |
| OTEL_EXPORTER_OTLP_ENDPOINT                          | all                          | Telemetry collector                                     |
| TZ                                                   | all                          | Always UTC in containers; display in facility time zone |

Rules: secrets only in the vault (Kubernetes secrets sealed, or .env on a single server, never committed); every repo ships .env.example with dummy values; configuration that hospitals change lives in configurationservice, not in environment variables; the same image runs in every environment.

## 3. Security & Access Document

Access has three parts. Keycloak decides who you are. Roles decide what you can do. PostgreSQL row-level security decides which rows you can see. All three are enforced on the server; the UI only hides what the server would refuse anyway.

### 3.1 Authentication

| Who                                                  | How they sign in                                                                                                                 | Session rules                                                                                                   |
|------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Staff (web)                                          | Keycloak OIDC, Authorization Code + PKCE; username/password or hospital SSO (Azure AD / Google Workspace via identity brokering) | Access token 5 min, refresh 8 h (one shift); idle logout 15 min on shared terminals (configurable per facility) |
| Admin, billing manager, privacy officer, super admin | As above, plus mandatory MFA (TOTP authenticator)                                                                                | Re-authentication for sensitive actions: refunds, bill cancellation, role changes, break-glass                  |
| Patients (portal / app)                              | Mobile number + OTP; optional ABHA login once linked                                                                             | OTP 6 digits, valid 5 min, 3 tries, 5 sends per hour per number; refresh 30 days on a trusted device            |
| Services and devices                                 | OAuth client credentials, one client per service or integration; analysers via the Hub device contributor with its own credentials     | Short-lived tokens; secrets rotated every 90 days                                                               |
| Support staff (Arkaa)                                | Separate realm, MFA, just-in-time access approved by the tenant admin, time-boxed                                                | Every action audited and visible to the hospital                                                                |

Passwords: minimum 10 characters, breached-password check, lockout after 5 failures for 15 minutes. Tokens carry tenant_id, facility_ids, roles and data_scope; services validate them locally against the issuer's keys.

### 3.2 Roles: what each can and can't do

Permissions are MODULE.SCREEN.ACTION (e.g. BILL.INVOICE.CANCEL). Roles below are the shipped defaults; hospitals can clone and edit them but cannot grant platform permissions.

| Role                      | Can                                                                                                | Can't                                                                              |
|---------------------------|----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Super admin (Arkaa)       | Create tenants, assign licences, view platform health                                              | Read patient data unless granted time-boxed support access                         |
| Tenant admin              | Users, roles, masters, settings, workflows, numbering, tariffs for their hospital                  | Change audit logs; see clinical notes by default                                   |
| Doctor                    | Own patients' EMR, orders, prescriptions, discharge summary sign-off, view results                 | Change bills, tariffs or discounts; see VIP/restricted patients without assignment |
| Nurse                     | Assigned ward's patients: vitals, nursing notes, MAR, indents, handover                            | Sign discharge summaries; prescribe (except protocol orders)                       |
| Front office              | Register patients, appointments, visits, print cards, collect registration fee                     | See clinical notes; give discounts above their limit                               |
| Cashier                   | Receipts, deposits, refunds up to limit, day close                                                 | Cancel posted invoices; edit tariffs                                               |
| Billing manager           | Invoices, cancellations, discounts within policy, package setup, credit notes                      | Approve their own discount above limit                                             |
| Insurance desk            | Coverages, pre-auth, enhancements, claim submission, deductions                                    | Clinical notes beyond what a claim needs                                           |
| Pharmacist                | Dispense, returns, stock, indents, narcotic register                                               | Change prescriptions (can raise a query to the doctor)                             |
| Lab technician            | Sample collection, accession, result entry                                                         | Authorise results                                                                  |
| Pathologist / radiologist | Authorise and amend reports, critical-value calls                                                  | Billing actions                                                                    |
| MRD officer               | Record requests, coding (ICD-10), release of information with consent                              | Edit clinical content                                                              |
| Auditor                   | Read-only access to audit logs, bills, reports                                                     | Any change                                                                         |
| Privacy officer           | Consent records, data-access logs, DPDP requests (access, correction, erasure), break-glass review | Clinical or billing changes                                                        |
| Patient                   | Own records, appointments, bills, payments, consents, family members they manage                   | Anyone else's data                                                                 |

### 3.3 Data access rules (row-level security)

- **Tenant**: every table has an RLS policy tenant_id = current_setting('app.tenant_id'). The platform sets it per transaction from the token; a request without a tenant fails closed. Services use a non-owner DB role so RLS cannot be bypassed.

- **Facility**: users see rows for facilities in their token; group-level roles can be given all facilities.

- **Data scope** per role: OWN (my patients or assigned), DEPARTMENT, FACILITY, TENANT. Doctors default to OWN + department; nurses to their ward.

- **Restricted patients**: VIP, MLC, HIV/psychiatric/de-addiction or employee patients are flagged restricted; only the care team and named roles see them, and every open is logged with a reason.

- **Break-glass**: in emergencies a clinician can open any patient after entering a reason and re-authenticating. Access lasts 60 minutes, notifies the privacy officer, and appears in a daily review queue.

- **Field protection**: Aadhaar, PAN, passport and similar are encrypted at the field level, searched by blind index and shown masked (last 4 digits). Only the privacy officer role can reveal, with a reason.

- **Consent**: ABDM sharing and research use need an active consent record; the platform checks it before sharing.

- **Audit**: every read of a patient record, every change, export and print is written to the append-only audit store and kept per the retention policy (default 7 years; MLC longer).

### 3.4 Error handling

All API errors use RFC 9457 problem details with a stable type, a message safe to show, a traceId, and field errors for forms. The UI maps them as below.

| Situation                                     | HTTP      | What the user sees                                                             | System does                                  |
|-----------------------------------------------|-----------|--------------------------------------------------------------------------------|----------------------------------------------|
| Validation failed                             | 400 / 422 | Field-level messages next to the inputs                                        | Nothing saved                                |
| Session expired                               | 401       | Silent token refresh; if that fails, "Please sign in again" with the form kept | Draft retained locally                       |
| Not allowed                                   | 403       | "You don't have access to this" with the permission name for admins            | Audit entry                                  |
| Record not found or not in scope              | 404       | "Record not found" (does not reveal if it exists elsewhere)                    | —                                            |
| Someone else changed it                       | 409       | "This record was updated by X at time. Reload to see changes"                  | Optimistic lock via version                  |
| Duplicate patient suspected                   | 409       | Match list with Use existing / Create anyway (reason required)                 | Logged                                       |
| Business rule (e.g. bill unpaid at discharge) | 422       | Plain message plus who can override                                            | Override needs a permission and reason       |
| Too many requests / OTP limit                 | 429       | "Try again in N minutes"                                                       | Rate limit in Valkey                         |
| Dependency down (ABDM, SMS, payer)            | 503       | "Service unavailable, saved and will retry"                                    | Outbox / retry with back-off; work continues |
| Unexpected error                              | 500       | "Something went wrong. Reference: traceId"                                     | Alert; no stack traces returned              |

### 3.5 Edge cases

- **Two people edit the same record**: the second save gets 409; the UI shows what changed.

- **Network drops mid-billing**: every payment and post call takes an Idempotency-Key, so a retry never charges twice.

- **User's role is removed while signed in**: takes effect at next token refresh (max 5 min); sensitive actions re-check live.

- **Patient merge**: duplicate UHIDs are merged by MRD with an approval; records move to the survivor and the old UHID redirects.

- **Unknown or unconscious patient**: emergency registration with a temporary name; identity updated later with audit.

- **Minor or incapable patient**: consent captured from a guardian; portal access via the guardian's family account.

- **Doctor leaves the hospital**: account disabled, not deleted; signed records keep their name.

- **Clock and time zones**: stored in UTC, shown in facility time zone; IRDAI clocks run on server time.

- **Lost device with portal session**: patient can sign out all devices; OTP resets sessions.

- **Tenant offboarding**: data export in open formats, then deletion after the contract period, with a certificate.

## 4. Frontend Specification & API Integration

The staff app is built for speed at a busy counter. Screens are dense but calm, every common action has a keyboard shortcut, and a patient's safety flags are always visible. The tokens below live in libs/ui and are the only colours, sizes and fonts the screens may use.

### 4.1 Colour palette

This is a proposed palette; change the hex values in the token file once a brand is chosen, and every screen follows.

| Token          | Hex                  | Use                                                      |
|----------------|----------------------|----------------------------------------------------------|
| primary        | \#0B5FA5             | Main buttons, links, active menu, focus ring             |
| primary-dark   | \#084A82             | Hover / pressed                                          |
| secondary      | \#0F9D8A             | Secondary actions, positive highlights in clinical views |
| background     | \#F7F9FC             | App background                                           |
| surface        | \#FFFFFF             | Cards, forms, tables                                     |
| border         | \#E2E8F0             | Dividers, input borders                                  |
| text           | \#0F172A             | Body text                                                |
| text-muted     | \#64748B             | Labels, helper text                                      |
| success        | \#16A34A             | Saved, paid, normal result                               |
| warning        | \#D97706             | Pending, near limit, abnormal result                     |
| error          | \#DC2626             | Errors, critical result, overdue                         |
| info           | \#2563EB             | Information banners                                      |
| flag-allergy   | \#DC2626             | Allergy chip in patient banner                           |
| flag-vip       | \#7C3AED             | VIP chip                                                 |
| flag-mlc       | \#B91C1C on \#FEE2E2 | Medico-legal case chip                                   |
| flag-emergency | \#EA580C             | Emergency / triage red                                   |
| flag-insurance | \#0891B2             | Cashless / insured chip                                  |

Flags never rely on colour alone: each chip carries a text label and an icon.

### 4.2 Typography

- Font: **Inter** (self-hosted, with Noto Sans for Indian scripts in printouts and the patient portal).

- Sizes: page title 20/28 semibold; section title 16/24 semibold; body 14/20 regular; table and dense forms 13/18; labels and captions 12/16 medium.

- Numbers in tables and bills use tabular figures, right-aligned; currency shown as ₹ with Indian grouping (₹1,23,456.00).

- Dates dd-MMM-yyyy (04-Dec-2026), times 24-hour, both configurable per tenant.

### 4.3 Components

All from PrimeNG, wrapped in libs/ui so screens use the Arkaa version:

- **Buttons**: primary (one per screen area), secondary, text, danger. Loading state disables and shows a spinner.

- **Inputs**: text, number, date, mobile (+91, 10 digits), select from global indicators, multi-select, autocomplete for masters (search after 2 characters), file upload with type and size limits.

- **Patient banner**: name, UHID, age/sex, encounter, bed, payer, flag chips; sticky at the top of every patient screen.

- **Data table**: server-side paging, sorting, column chooser, saved filters, export (permission-checked), row actions menu.

- **Forms**: built from a field schema so custom fields from the Hub appear without code; sections, repeaters, inline validation, unsaved-changes guard.

- **Dialogs and drawers**: confirm for destructive actions with reason when required; drawer for quick views.

- **Feedback**: toast for success, inline banner for errors, skeleton loaders, empty states with the next action.

- **Command palette** (Ctrl+K) for search and navigation; Ctrl+N for new record; Esc to close.

- **Work queue / Kanban**: for lab samples, discharge lanes, bed board.

### 4.4 Layout and spacing

- 4 px base grid; spacing tokens 4, 8, 12, 16, 24, 32.

- Shell: left menu (collapsible to icons), top bar with facility switcher, search, notifications, user menu.

- Content: 12-column grid; forms in 2 or 3 columns on desktop, 1 column below 768 px.

- Design target 1366×768 (common hospital monitors) up to 1920; tablets for nursing and ward rounds; the portal is mobile first.

- Print layouts (bills, prescriptions, discharge summary, labels) are separate templates with the hospital letterhead.

### 4.5 Accessibility

- WCAG 2.2 AA: text contrast 4.5:1, focus visible on every control, full keyboard use, labels on every input, error messages read by screen readers.

- Minimum touch target 40 px on tablets.

- Language: English first; Hindi and regional languages via i18n files for the portal and printouts.

### 4.6 Internal API conventions

- REST over HTTPS through the gateway: /api/\<service\>/v1/\<resource\>.

- JSON in camelCase; ids are UUID strings; money as {amount, currency} with decimal strings; dates ISO 8601.

- Paging ?page=&size=&sort=; filtering by named query parameters; responses include totalElements.

- Writes that move money or stock need an Idempotency-Key header; updates send version for optimistic locking.

- Errors are RFC 9457 problem details (section 3.4).

- Every service publishes contracts/openapi.yaml; the Angular client is generated from it, so the UI never guesses a field name.

### 4.7 External integrations

Exact endpoint paths and payloads come from each provider's current documentation and sandbox at build time; they are not fixed here.

| Integration           | Purpose                                                             | How                                                                           | Notes                                                                   |
|-----------------------|---------------------------------------------------------------------|-------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Keycloak              | Sign in, tokens, MFA                                                | OIDC Authorization Code + PKCE (angular-auth-oidc-client)                     | Realm per tenant group                                                  |
| ABDM (M1, then M2/M3) | ABHA create/verify, Scan & Share, health record linking and sharing | ABDM gateway APIs, FHIR R4 bundles (NRCeS profiles), callback-based           | Sandbox certification before production; consent checked before sharing |
| NHCX / payer portals  | Pre-auth, claims                                                    | FHIR-based NHCX messages; TPA portals where NHCX not available                | Drives IRDAI 1h/3h clocks                                               |
| SMS                   | OTP, reminders                                                      | Indian SMS gateway with DLT-registered templates and sender id                | Template id per message type                                            |
| WhatsApp              | Reminders, reports, bills                                           | WhatsApp Business Platform via a BSP, pre-approved templates                  | Patient opt-in recorded                                                 |
| Payment gateway / POS | Online and counter payments                                         | Hosted checkout + webhook; POS terminal integration; UPI QR                   | Verify webhook signatures; reconcile daily                              |
| Files (S3 / MinIO)    | Documents, images, reports                                          | Upload via presigned URL issued by file-service; download via short-lived URL | Virus scan before use                                                   |
| AI Gateway            | Discharge summary drafts, coding hints                              | Internal API only; models hosted in an Indian region                          | Grounded on record data; doctor signs                                   |
| Lab analysers, PACS   | Results, images                                                     | HL7 v2 / ASTM via Hub device contributor; DICOM/PACS links                          | Results go to verification, never auto-final                            |
| E-invoice / GST       | Tax invoices where applicable                                       | GSP / IRP APIs                                                                | Tenant configurable                                                     |

## 5. Feature Ticket List

The tickets are ordered so that each one builds on the last. Phase 0 is the full 40-story backlog in **Arkaa Phase 0 Backlog.xlsx**; it becomes GitHub issues when bootstrap.sh runs. Phase 1 is grouped below as epics. Each epic is split into stories of size S or M when Phase 0 is about 80% done, so the contributors never work from a stale breakdown.

Priority: **P0** = MVP cannot go live without it, **P1** = needed for the first paying hospital, **P2** = soon after go-live.

### 5.1 Phase 0: Foundation (40 stories)

| Epic                           | Stories            | Description                                                                                                           | Acceptance (epic level)                                       | Depends on | Priority |
|--------------------------------|--------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|------------|----------|
| E0.1 Docs & conventions        | DOC-001, DOC-002   | Guide, ADRs, conventions, data dictionary in arkaa-docs                                                               | Contributors can find every rule in one repo                        | —          | P0       |
| E0.2 Build & shared kernel     | CORE-001–006       | Parent POM, BOM, shared kernel, platform starter, ArchUnit rules, CI                                                  | mvn verify green; a rule breach fails the build               | E0.1       | P0       |
| E0.3 Tenancy, security, audit  | CORE-007–012       | Tenant context, RLS, Keycloak resource server, permissions, audit store, outbox                                       | Cross-tenant read test fails closed; every write audited      | E0.2       | P0       |
| E0.4 Core services             | CORE-013–020       | Organisation, auth/users/roles, configuration (settings, global indicators, numbering), licence, files, notifications | Admin can set up a hospital, users and dropdowns through APIs | E0.3       | P0       |
| E0.5 Gateway & compact runtime | CORE-021, CORE-022 | Gateway routes, compact app that loads licensed modules from a manifest                                               | Same build runs compact and split                             | E0.4       | P0       |
| E0.6 Staff web shell           | WEB-001–008        | Angular workspace, design tokens, UI library, login, shell, menus from permissions, admin screens, remote loader      | Sign in, see only permitted menus, manage masters             | E0.4       | P0       |
| E0.7 Delivery                  | DEP-001–004        | Dev compose, reusable CI, Helm charts, Argo CD environments                                                           | Push to main deploys to dev automatically                     | E0.2       | P0       |
| E0.8 Module template           | TPL-001, TPL-002   | Template repo that creates a new module with api/core/boot/ui and contracts                                           | New module builds and registers in under 10 minutes           | E0.5, E0.6 | P0       |
| E0.9 Squad operations          | OPS-001, OPS-002   | Scheduled planner/builder/reviewer/reporter and the daily report                                                      | One unattended night produces reviewed PRs and a report       | E0.1       | P0       |

### 5.2 Phase 1: Clinical and billing MVP

| ID         | Feature                   | Description                                                                                          | Acceptance criteria                                                                                                     | Depends on            | Priority |
|------------|---------------------------|------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------|----------|
| P1-PAT-01  | Patient registration      | Finalised registration form, UHID numbering, duplicate check on mobile/name/DOB, photo and documents | Registered in under 60 seconds; a duplicate is found before saving; Aadhaar stored encrypted and masked                 | E0.4, E0.6            | P0       |
| P1-PAT-02  | ABHA (ABDM M1)            | Create or verify ABHA, Scan & Share token at the counter                                             | Sandbox-certified flows; ABHA linked to UHID                                                                            | P1-PAT-01             | P1       |
| P1-APT-01  | Appointments              | Doctor schedules, slots, booking, rescheduling, SMS/WhatsApp reminders                               | No double booking; reminder sent at configured time                                                                     | P1-PAT-01, NTF        | P0       |
| P1-OPD-01  | OPD visit & queue         | Visit creation, consultation fee, token queue per doctor, vitals by nurse                            | Queue updates live; fee billed automatically                                                                            | P1-APT-01, P1-BILL-01 | P0       |
| P1-EMR-01  | Doctor consultation (EMR) | Complaints, history, examination, diagnosis (ICD-10), templates, prescription, orders                | A consultation with prescription is done in under 3 minutes with a template; allergy checks on drugs                    | P1-OPD-01             | P0       |
| P1-BILL-01 | OP billing                | Tariffs by payer, charge capture from events, invoice, receipt, refund, day close                    | Every order creates a charge; day close balances by payment mode                                                        | E0.4                  | P0       |
| P1-PHR-01  | Pharmacy (OP + IP issue)  | Prescription queue, batch/expiry dispensing, returns, stock                                          | FEFO batch suggested; stock never negative                                                                              | P1-EMR-01, P1-BILL-01 | P0       |
| P1-IPD-01  | Admission & beds          | Admission request, bed board, transfers, deposit, IP number                                          | Bed status is correct in real time; deposit receipt printed                                                             | P1-BILL-01            | P0       |
| P1-IPD-02  | Ward care                 | Nursing notes, vitals charting, MAR, doctor rounds, IP orders                                        | Drug administration recorded against an order                                                                           | P1-IPD-01, P1-EMR-01  | P0       |
| P1-IPD-03  | Discharge workflow        | Discharge lanes (clinical, pharmacy returns, billing, insurance, summary) with timers                | Each lane's status visible; discharge blocked until clearance or override                                               | P1-IPD-02, P1-BILL-02 | P0       |
| P1-AIG-01  | AI discharge summary      | Living summary drafted from the record, doctor edits and signs, printable                            | Draft ready on discharge decision; every statement links to a source entry; target 30 minutes from decision to handover | P1-IPD-03, E0.4       | P0       |
| P1-BILL-02 | IP billing & packages     | Running bill, packages, interim and final bills, discounts with approval                             | Final bill ready when the discharge decision is made; discount above limit needs an approver                            | P1-BILL-01, P1-IPD-01 | P0       |
| P1-INS-01  | Cashless insurance        | Coverage, pre-auth, enhancement, final authorisation, IRDAI timers, NHCX where available             | 1h pre-auth and 3h discharge clocks shown and alerted                                                                   | P1-IPD-01, P1-BILL-02 | P1       |
| P1-NTF-01  | Notification templates    | SMS DLT and WhatsApp templates, opt-in, delivery status                                              | Message sent, delivered and failed states tracked                                                                       | E0.4                  | P0       |
| P1-RPT-01  | Operational reports       | Daily census, OP/IP counts, collections, pending bills, discharge time                               | Reports match the bills to the rupee; export permission-checked                                                         | P1-BILL-02            | P1       |
| P1-HUB-01  | Workflow Hub v1           | Custom fields, rules (CEL) and simple approvals edited and published without deployment              | A new field and a discount rule go live from the Hub UI with versioning and rollback                                    | E0.4, E0.6            | P1       |

### 5.3 Definition of done (every ticket)

- Acceptance criteria demonstrated by automated tests (unit, Testcontainers integration, Playwright for the main screen flow).

- OpenAPI/AsyncAPI updated; Flyway migration only in the service's own schema; ArchUnit rules pass.

- Permissions, audit and tenant isolation covered by a test.

- Screen follows section 4 tokens; keyboard path works.

- Reviewed by the other squad (or by Pramod for needs-human tickets) and merged with a green pipeline; deployed to dev.
