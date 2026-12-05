# Arkaa HMS — Operations and Go-live Runbook

Dec 4, 2026 · @Pramod

How Arkaa is deployed, taken live at a hospital, monitored, supported and recovered. Written for Arkaa's implementation and support team and the hospital's IT lead; each section is a checklist to follow, not background reading.

## 1. Environments, deployment profiles and releases

Every customer runs the same images; what differs is the profile and the list of licensed modules in their manifest (arkaa-deploy/customers/\<tenant\>.yaml). Argo CD keeps each environment equal to what the manifest says.

| Profile       | Fits                                    | Runs as                                                 | Infrastructure                                                                  |
|---------------|-----------------------------------------|---------------------------------------------------------|---------------------------------------------------------------------------------|
| Compact       | Clinics and hospitals up to ~150 beds   | One app container with licensed modules + gateway + web | 1 VM (8 vCPU, 32 GB) or small k3s; managed or local PostgreSQL; MinIO; Keycloak |
| Standard SaaS | Many small/mid hospitals on Arkaa cloud | Shared services, tenant isolation by RLS                | Kubernetes in an Indian region; managed PostgreSQL with replicas; S3            |
| Distributed   | Large hospitals and groups (300+ beds)  | Services deployed separately; Kafka events              | Kubernetes, HA PostgreSQL, Kafka, object storage                                |
| Edge          | Sites with poor connectivity            | Compact on-premise with sync                            | Local server + UPS; sync to cloud when online                                   |

### Deploy a release

1.  Release tag vX.Y.Z created on the platform and web repos after green release validation (Delivery Plan section 7).

2.  Update image tags in arkaa-deploy for the target environment (PR, reviewed).

3.  Migrations run first as a Kubernetes job (Flyway per schema) using expand/contract: new columns/tables added, old ones kept until the next release.

4.  Argo CD syncs: rolling update, readiness probes; compact profile uses a short maintenance window (≤ 5 min) agreed with the hospital, outside peak OPD hours.

5.  Post-deploy smoke: login, register test patient (test tenant), create OP bill in test mode, print.

6.  Watch dashboards for 30 minutes; close the change record.

### Roll back

1.  Revert the image tag PR in arkaa-deploy; Argo CD rolls back the pods.

2.  Database: no down migrations. Because migrations are expand-only within a release, the previous version runs on the new schema.

3.  If data was corrupted, restore point-in-time to a separate instance and repair the affected records (section 6); never restore over production blindly.

4.  Record the rollback as an incident and add a regression test before redeploying.

## 2. Onboarding a new hospital

A typical 100-bed hospital takes 8 weeks from signed contract to go-live. The order below avoids the usual failure: going live with incomplete masters and untrained staff.

| Week | Step                        | Done by                                     | Checklist                                                                                                                                                                                          |
|------|-----------------------------|---------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1    | Kick-off and discovery      | Arkaa implementation lead, hospital IT lead | Modules licensed, profile chosen, departments and workflows mapped, current system and data sources listed, key users named per department                                                         |
| 1    | Infrastructure              | Arkaa DevOps / hospital IT                  | VM or cloud tenant ready, network, printers (A4, thermal, barcode, wristband), scanners, internet with failover, UPS                                                                               |
| 1    | Tenant setup                | Arkaa admin (SA-S02)                        | Tenant, first facility, tenant admin, licences, seed masters                                                                                                                                       |
| 2–3  | Masters                     | Hospital key users with Arkaa               | Departments, wards, rooms, beds; practitioners and fees; services and tariffs per payer; packages; drug master and outlets; GI values; number series; print templates with letterhead; payers/TPAs |
| 2–3  | Configuration and workflows | Arkaa implementation                        | Settings (discount limits, deposits, bed charge rule, quiet hours), approval workflows in Hub, notification templates (DLT ids), consents and notices                                              |
| 3–4  | Integrations                | Arkaa integration                           | SMS/WhatsApp providers, payment gateway/POS, ABDM (HFR ID, sandbox → production), analysers/PACS if licensed, Tally export                                                                         |
| 4    | Data migration              | Arkaa + hospital IT                         | Patients (UHID mapping), open IP patients, deposits and outstanding balances, pharmacy opening stock; reconciliation reports signed by the hospital                                                |
| 5    | Users and roles             | Hospital admin                              | Users created, roles assigned, data scopes, MFA for admin and billing                                                                                                                              |
| 5–6  | Training                    | Arkaa trainers                              | Role-based sessions (front office, doctors, nurses, billing, pharmacy, insurance, admin); train-the-trainer; quick reference cards                                                                 |
| 6–7  | UAT                         | Hospital key users                          | Acceptance test scripts per module executed on UAT; defects fixed; sign-off                                                                                                                        |
| 7    | Dress rehearsal             | All                                         | Mock day: registrations, OP, admissions, discharge drill, day-end; printers and devices tested at every counter                                                                                    |
| 8    | Go-live                     | All                                         | Section 3                                                                                                                                                                                          |

Go-live readiness gate (all must be yes): masters complete and verified · opening balances reconciled · every user trained and signed in once · printers working at each counter · UAT signed · backup and restore tested · support roster published · rollback/downtime procedure printed at each counter.

## 3. Go-live day and hypercare

Go live on a weekday morning (Tuesday or Wednesday), never before a holiday, with Arkaa staff on the floor at every busy counter for the first week.

### Go-live day timeline

| Time             | Action                                                                                                                 | Owner               |
|------------------|------------------------------------------------------------------------------------------------------------------------|---------------------|
| Previous evening | Freeze old system for new registrations; final delta migration of patients and open IP balances; reconciliation signed | Arkaa + hospital IT |
| 06:30            | Smoke test every counter: login, print, scanner, card payment test                                                     | Arkaa floor team    |
| 07:00            | Go/no-go call with hospital administrator                                                                              | Implementation lead |
| 07:30            | Front office opens on Arkaa; floor walkers at registration, billing, pharmacy, wards                                   | Floor team          |
| 12:00 / 17:00    | Check-in calls: issues, queue times, workarounds                                                                       | Implementation lead |
| Night            | Day-end reconciliation per cashier; review issue log; fixes planned                                                    | Arkaa + accounts    |

### Downtime procedure (printed at every counter)

If Arkaa is unavailable for more than 10 minutes: use pre-printed downtime forms (registration, prescriptions, bills with manual numbers from a reserved series); call the support line; when back, the downtime clerk enters records in order with original times and the reserved numbers. The edge profile keeps working offline for registration, billing and pharmacy.

### Hypercare (30 days)

- Week 1: Arkaa staff on site, daily issue review, hotfixes allowed daily.

- Weeks 2–4: remote support with daily calls, weekly release.

- Exit criteria: no open P1/P2, day-end reconciles 5 days in a row, discharge TAT measured, users rate confidence ≥ 4/5, hospital signs hypercare closure.

## 4. Monitoring, SLOs and alerts

Every service exports OpenTelemetry traces, metrics and logs to Grafana (Prometheus, Loki, Tempo). Service level objectives define what "working" means; alerts fire when the error budget burns fast, not on every blip.

### Service level objectives (per tenant, monthly)

| SLO                                                  | Target                          |
|------------------------------------------------------|---------------------------------|
| Availability of staff app and APIs (07:00–23:00 IST) | 99.9% (≤ 43 min downtime/month) |
| Availability outside those hours                     | 99.5%                           |
| API latency p95 (reads / writes)                     | ≤ 300 ms / ≤ 800 ms             |
| Registration save p95                                | ≤ 1 s                           |
| Event delivery lag (outbox → consumer) p95           | ≤ 5 s                           |
| Report and dashboard freshness                       | ≤ 60 s                          |
| Notification send after trigger p95                  | ≤ 60 s                          |

### Alerts

| Alert                | Condition                                                                   | Severity      | Goes to                              |
|----------------------|-----------------------------------------------------------------------------|---------------|--------------------------------------|
| Availability burn    | 2% of monthly error budget in 1 hour                                        | P1            | On-call phone + Slack/WhatsApp group |
| Database             | CPU \> 85% 10 min, connections \> 80%, replication lag \> 30 s, disk \> 80% | P2            | On-call                              |
| Outbox backlog       | Unpublished events older than 5 min                                         | P2            | On-call                              |
| Failed logins        | \> 20 per user per 10 min, or spike per tenant                              | P2 (security) | Security on-call                     |
| Audit chain broken   | Nightly verification fails                                                  | P1 (security) | Security lead                        |
| Backup failed        | Any scheduled backup fails                                                  | P2            | DevOps                               |
| Certificate expiry   | \< 14 days                                                                  | P3            | DevOps                               |
| External integration | ABDM / SMS / payment gateway error rate \> 10% for 15 min                   | P3            | Integration owner                    |
| Discharge lanes      | Hospital's 30-minute compliance \< 70% for the day                          | Info          | Hospital admin dashboard             |

Dashboards: platform overview, per-tenant health, per-module latency and errors, database, events, integrations, business KPIs (registrations/hour, bills/hour, discharges in progress).

## 5. Incident management and support SLAs

Hospitals run 24×7, so severity is judged by patient impact first, money second, convenience last.

| Severity    | Definition                                                                                 | Examples                                                           | Response         | Update every | Resolve or workaround |
|-------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------|------------------|--------------|-----------------------|
| P1 Critical | Hospital cannot register, bill, dispense or access clinical records; data breach suspected | App down, database down, wrong patient data shown                  | 15 min, 24×7     | 30 min       | 4 hours               |
| P2 High     | Key function broken for many users, no workaround                                          | Discharge cannot complete, day-end fails, printers fail everywhere | 30 min, 24×7     | 2 hours      | 8 hours               |
| P3 Medium   | Function broken with a workaround, or one department affected                              | One report wrong, one template broken                              | 4 business hours | Daily        | 3 business days       |
| P4 Low      | Question, cosmetic issue, enhancement                                                      | Label text, new report request                                     | 1 business day   | Weekly       | Next planned release  |

### Incident steps

1.  **Detect**: alert, or hospital calls/WhatsApps support; ticket created with severity.

2.  **Triage** (on-call): confirm impact, set severity, open an incident channel, name an incident lead.

3.  **Mitigate first**: restart, roll back, fail over, switch to downtime procedure; restore service before root cause.

4.  **Communicate**: hospital IT lead and administrator updated at the agreed interval.

5.  **Resolve**: fix, verify with the hospital, close.

6.  **Learn**: blameless post-incident review within 5 business days for P1/P2; actions become issues with owners; regression test added.

Support channels: in-app "Help" (creates ticket with context), phone line for P1/P2, email for P3/P4. Each hospital has a named implementation/account contact.

## 6. Backup, restore and disaster recovery

Targets: lose at most 5 minutes of data (RPO) and be back within 4 hours (RTO) for cloud deployments; on-premise compact sites aim for 15 minutes RPO and 8 hours RTO with an off-site copy.

| What                         | How                                                                       | Frequency                | Retention                                              | Where                                     |
|------------------------------|---------------------------------------------------------------------------|--------------------------|--------------------------------------------------------|-------------------------------------------|
| PostgreSQL                   | Continuous WAL archiving + daily base backup (pgBackRest or managed PITR) | Continuous / daily       | 35 days PITR; monthly copies 12 months; yearly 7 years | Different region/zone in India; encrypted |
| Object storage (files, PDFs) | Versioned bucket + cross-region replication                               | Continuous               | Per file retention policy                              | Second Indian region                      |
| Keycloak realm               | Export + DB backup                                                        | Daily                    | 35 days                                                | With PostgreSQL backups                   |
| Configuration                | Git (arkaa-deploy)                                                        | Every change             | Forever                                                | GitHub + mirror                           |
| Secrets                      | Vault snapshots                                                           | Daily                    | 35 days                                                | Encrypted, separate account               |
| On-prem compact              | Local backup + encrypted upload to Arkaa cloud                            | Hourly WAL, nightly full | 35 days                                                | Local disk + cloud                        |

### Restore drill (monthly, mandatory)

1.  Restore last night's backup and WAL to a separate instance at a random point in time.

2.  Start the application against it in an isolated namespace.

3.  Verify: row counts per schema match the source at that time, audit chain verifies, a sample of 20 files open, a test login works.

4.  Record restore time and issues; fix before the next drill.

### Disaster recovery

Region loss: promote the standby in the secondary region (or restore from backups), point DNS to the DR gateway, run smoke tests, inform hospitals. On-premise server loss: restore the latest cloud copy to a spare server or temporary cloud tenant; the edge profile continues offline at the site until restored.

## 7. Routine operations

| Frequency | Task                                                                                                                                                   | Owner                 |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| Daily     | Check overnight alerts and backup status; review failed notifications and integration errors; verify cashier day-end completed for each facility       | Support on-call       |
| Daily     | Audit chain verification result; outbox and dead-letter queues empty or explained                                                                      | Platform on-call      |
| Weekly    | Dependency and image vulnerability scan review; patch plan; capacity check (DB size, storage growth, CPU trends)                                       | DevOps                |
| Weekly    | Ticket review per hospital: trends, training needs, product feedback to backlog                                                                        | Support lead          |
| Monthly   | Restore drill; access review of Arkaa staff with production access; certificate and licence expiries; SLO report to each hospital                      | DevOps, security lead |
| Monthly   | Hospital access review report (dormant users, privileged roles, break-glass use) sent to each tenant admin                                             | Support               |
| Quarterly | DR exercise (region or server failover); key rotation (service credentials, signing keys); penetration test of changed areas; review of retention jobs | Security lead         |
| Yearly    | External security audit (e.g. ISO 27001 surveillance), full pen test, policy review, BCP test                                                          | Management            |

## 8. Security operations and personal data breach response

Arkaa processes health data for hospitals: the hospital is the data fiduciary and Arkaa the data processor under the DPDP Act. Contracts (DPA) set out who notifies whom; this runbook makes sure Arkaa gives the hospital what it needs fast.

### Standing controls

- Production access only through SSO + MFA, just-in-time and time-boxed, approved per request; no shared accounts.

- Patient data in production is never copied to dev or test; test data is synthetic or anonymised.

- Encryption: TLS 1.2+ in transit; disk and database encryption at rest; field-level encryption for identifiers; keys in KMS/vault, rotated quarterly.

- Patching: critical vulnerabilities patched within 7 days, high within 30.

- CERT-In: maintain logs for 180 days in India, keep system clocks synchronised to NTP, report cyber incidents within the CERT-In timeline (6 hours).

### Breach response steps

1.  **Contain (0–1 h)**: isolate affected systems, revoke credentials, preserve evidence (logs, snapshots); incident lead and security lead engaged.

2.  **Assess (≤ 6 h)**: what data, which tenants and patients, how many, since when; report to CERT-In if it is a reportable cyber incident.

3.  **Inform the hospital without delay**: facts known so far, affected records, actions taken; the hospital as data fiduciary notifies the Data Protection Board and affected patients as the DPDP Rules require (initial intimation without delay, detailed report within 72 hours). Arkaa provides the draft details and the list of affected people.

4.  **Remediate**: fix root cause, reset secrets, patch, monitor for misuse.

5.  **Review**: post-incident report, regulator follow-ups, control improvements, staff briefing.

Breach register kept by the security lead: date, nature, data, tenants, notifications sent (CERT-In, hospital, Board, patients), actions, closure.
