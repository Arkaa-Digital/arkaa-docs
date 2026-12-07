# Arkaa HMS — Module Specs 1: Platform Kernel

Dec 4, 2026 · @Pramod

These 15 modules ship to every customer. Each spec says what the module does, its screens, workflows, business rules, permissions, data, events, edge cases and the acceptance tests that prove it works. Field-level detail for every table is in the Arkaa HMS Data Dictionary v2 workbook.

## How to read a module spec

Every module in Specs 1–7 uses the same template, so developers, testers and contributors find things in the same place.

| Part               | What it contains                                                 | Used by              |
|--------------------|------------------------------------------------------------------|----------------------|
| Header line        | Purpose, service and schema, delivery phase, modules it needs    | Planning             |
| Screens            | Screen code, name, users, what they do there                     | UI build, test cases |
| Workflows          | Step-by-step flow of the main jobs                               | Developers, trainers |
| Business rules     | Numbered rules BR-\<MOD\>-nn the server enforces                 | Code, tests, reviews |
| Permissions        | Permission codes \<MOD\>.\<SCREEN\>.\<ACTION\> and default roles | IAM seed, tests      |
| Data               | Tables in the module's schema; fields in the Data Dictionary     | Migrations           |
| Events             | Published and consumed events \<mod\>.\<entity\>.\<verb\>.v\<n\> | Integration          |
| Reports and alerts | Built-in reports, KPIs, notifications                            | RPT, NTF             |
| Edge cases         | What happens in unusual situations                               | Tests                |
| Acceptance tests   | Numbered tests TC-\<MOD\>-nn, each one Given/When/Then           | QA, CI, sign-off     |

Conventions used throughout:

- **Must** = enforced by the server; **should** = default behaviour a hospital can switch off in Configuration.

- Every table has id, tenant_id, audit columns and version unless marked global; these are not repeated in the specs.

- Every list screen has search, filters, paging, column chooser, export (permission-checked) and keyboard shortcuts; specs only mention screen-specific behaviour.

- Every write is audited by AUD; every money or stock write takes an Idempotency-Key.

- Configuration keys are written cfg:\<key\> and live in CFG with tenant → facility → department override.

- "Global Indicator" (GI) is a dropdown list maintained in MDM, for example GI:GENDER.

- Phases: 0 = platform foundation, 1 = MVP, 2 = first expansion, 3 = specialty and finance, 4 = later.

## SA — Super Admin console

Arkaa's own console for onboarding hospitals, assigning licences, switching features and giving support staff time-boxed access. It runs in a separate Keycloak realm and uses TEN, ENT, IAM and AUD data; it owns no patient data. Phase 0.

### Screens

| Code   | Screen                   | Users                        | What they do                                                                 |
|--------|--------------------------|------------------------------|------------------------------------------------------------------------------|
| SA-S01 | Tenant List              | Arkaa admin                  | Search tenants, see status, plan, facilities, users, last activity           |
| SA-S02 | Tenant Onboarding Wizard | Arkaa admin                  | Create tenant, first facility, tenant admin user, licences, seed masters     |
| SA-S03 | Module Licences          | Arkaa admin                  | Grant, extend, suspend modules; set limits (users, beds, facilities)         |
| SA-S04 | Feature Flags            | Arkaa admin, release manager | Turn features on per tenant or percentage rollout                            |
| SA-S05 | Support Access Requests  | Arkaa support                | Request access to a tenant; see approval status and expiry                   |
| SA-S06 | Usage and Health         | Arkaa admin                  | Active users, API calls, storage, AI tokens, error rate, versions per tenant |

### Workflows

**Onboard a hospital (SA-S02)**

1.  Enter tenant legal name, short code (unique, 3–10 letters), GSTIN, contact, data region, deployment profile (Compact / SaaS / Distributed / Edge).

2.  Add the first facility: name, type, address, HFR ID (optional now), time zone, NABH status.

3.  Pick licensed modules and limits; the wizard adds required modules automatically (e.g. INS adds BILL).

4.  Create the tenant admin: name, mobile, email; Keycloak sends an activation link; MFA is enforced at first login.

5.  Seed: default roles, Global Indicators, number series, print templates, config defaults for India.

6.  Review and confirm; the tenant moves to ACTIVE and ten.tenant.created.v1 is published.

**Support access (SA-S05 → IAM-S05)**

1.  Support engineer raises a request with ticket number, reason, scope (read-only or read-write, modules) and duration (max 8 hours).

2.  The tenant admin approves or rejects in IAM-S05.

3.  On approval a grant is created; the engineer signs in to that tenant with a banner "Arkaa support session".

4.  The grant expires automatically; every action is audited and visible to the hospital.

### Business rules

- **BR-SA-01** Tenant short code is unique across the platform and cannot change after activation.

- **BR-SA-02** A module cannot be licensed without its required modules; removing a required module is blocked while a dependant is active.

- **BR-SA-03** Suspending a licence makes the module read-only for 30 days (cfg grace period), then hides it; data is never deleted by suspension.

- **BR-SA-04** Super admins cannot read patient data. Support access needs tenant approval, is time-boxed (≤ 8 h) and is fully audited.

- **BR-SA-05** Feature flags default off; a flag can target tenants, facilities or a percentage; every change is audited with reason.

- **BR-SA-06** Tenant offboarding: export bundle generated, tenant set to READ_ONLY, data deleted after the contract period with a deletion certificate.

### Permissions

SA.TENANT.VIEW/CREATE/SUSPEND, SA.LICENCE.MANAGE, SA.FLAG.MANAGE, SA.SUPPORT.REQUEST, SA.USAGE.VIEW. Roles: Arkaa Admin (all), Arkaa Support (request, usage view), Release Manager (flags).

### Data and events

Uses organisationservice.tenant_master, licenceservice.tenant_licence, licenceservice.feature_flag, licenceservice.usage_metric, authservice.support_access_grant. Publishes ten.tenant.created.v1, ent.licence.changed.v1, ent.flag.changed.v1.

### Edge cases

- Onboarding fails midway (e.g. Keycloak down): wizard steps are idempotent; re-running resumes from the failed step.

- Licence expires during a shift: users are warned 15 days ahead; on expiry the module goes read-only, no work in progress is lost.

- Tenant admin leaves before go-live: Arkaa admin can issue a new tenant admin invite, audited.

### Acceptance tests

| ID       | Given / When / Then                                                                                                         |
|----------|-----------------------------------------------------------------------------------------------------------------------------|
| TC-SA-01 | Given a new hospital, when the wizard completes, then the tenant admin can sign in with MFA and sees only licensed modules. |
| TC-SA-02 | Given INS is selected, when BILL is not, then the wizard adds BILL and shows why.                                           |
| TC-SA-03 | Given a super admin, when they call any patient API, then the response is 403 and the attempt is audited.                   |
| TC-SA-04 | Given an approved 2-hour support grant, when 2 hours pass, then the support session ends and new calls return 401.          |
| TC-SA-05 | Given a suspended module, when a user opens it, then data is visible read-only and save buttons are disabled.               |

## SHL — Angular shell, login, home and mobile app

The frame every staff user works in: sign-in, facility choice, menus built from permissions, the patient banner, global search and the loader for each licensed module's UI. It has no database; it reads from IAM, ENT, CFG and PAT. Phase 0.

### Screens

| Code    | Screen                       | Users           | What they do                                                                                     |
|---------|------------------------------|-----------------|--------------------------------------------------------------------------------------------------|
| SHL-S01 | Login and Facility Selection | All staff       | Sign in through Keycloak, pick facility and (if allowed) department/counter                      |
| SHL-S02 | Role Home / Worklist         | All staff       | Role-specific home: doctor worklist, nurse ward, cashier session, admin tasks; My Tasks from HUB |
| SHL-S03 | Doctor and Staff Mobile App  | Doctors, nurses | Patient list, results, notes, approvals, critical alerts on phone (PWA, later native wrapper)    |

### Workflows

**Sign in**

1.  User opens the app; shell redirects to Keycloak (Authorization Code + PKCE).

2.  After sign-in the shell reads the token: tenant, facilities, roles.

3.  If the user has more than one facility, they pick one; the last choice is remembered per device.

4.  Shell loads licensed modules (from ENT) and menus (from IAM permissions), then the role home.

5.  Department or counter selection appears for roles that need it (cashier counter, pharmacy outlet, token counter).

**Open a patient**

1.  Ctrl+K or the search box: search by UHID, mobile, name, IP number, ABHA.

2.  Selecting a patient opens the chart context; the patient banner pins at the top of every patient screen.

3.  Restricted patients show a reason prompt (IAM break-glass rules) before opening.

### Business rules

- **BR-SHL-01** Menus show only screens the user has VIEW permission for and that are licensed; hidden is not security — the server checks again.

- **BR-SHL-02** Idle timeout per cfg:session.idle_minutes (default 15 on shared terminals, 60 on personal devices); unsaved forms are kept as local drafts.

- **BR-SHL-03** Facility switch reloads context; open patient screens close.

- **BR-SHL-04** Patient banner always shows allergies, VIP, MLC, isolation, DNR and payer; flags carry text labels, not colour alone.

- **BR-SHL-05** A module UI that fails to load shows an error card for that module only; the rest of the shell keeps working.

- **BR-SHL-06** Keyboard: Ctrl+K search, Ctrl+N new (screen-specific), Ctrl+S save, Esc close drawer, Alt+1–9 menu sections.

### Permissions

None of its own; it renders what IAM grants. SHL.MOBILE.USE controls mobile app access.

### Notifications

Bell icon with in-app notifications from NTF (critical results, task assignments, approvals); critical lab values also pop as a blocking banner until acknowledged.

### Edge cases

- Token refresh fails mid-form: sign-in popup over the form; the form stays filled.

- User has no facility assigned: friendly page "Your account has no facility yet—contact your administrator".

- Slow network: skeleton loaders; any call over 10 s shows retry.

- Two tabs on different facilities: not allowed; the second tab follows the last selection and warns.

### Acceptance tests

| ID        | Given / When / Then                                                                                                                   |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------|
| TC-SHL-01 | Given a cashier with two facilities, when they sign in, then they must pick a facility and counter before reaching the home page.     |
| TC-SHL-02 | Given a user without BILL.\*.VIEW, when the shell loads, then no billing menu shows and a direct URL shows "No access".               |
| TC-SHL-03 | Given an allergic VIP patient, when any patient screen opens, then the banner shows Allergy and VIP chips with text.                  |
| TC-SHL-04 | Given 15 idle minutes on a shared terminal, when the timer ends, then the user is signed out and the draft is restored after sign-in. |
| TC-SHL-05 | Given the LAB remote fails to load, when the user opens Lab, then an error card shows and other menus still work.                     |

## TEN — Tenant and organisation structure

Holds the hospital's structure: tenant, facilities, departments, wards, rooms, beds, cost centres and holidays. Every other module points to these records. Service organisation-service, schema organisationservice. Phase 0.

### Screens

| Code    | Screen                       | Users                                | What they do                                                                |
|---------|------------------------------|--------------------------------------|-----------------------------------------------------------------------------|
| TEN-S01 | Tenant and Facility Profile  | Tenant admin                         | Legal name, GSTIN, PAN, logo, letterhead, contact, HFR ID, NABH status      |
| TEN-S02 | Facility List                | Tenant admin                         | Add and edit facilities (hospital, clinic, lab collection centre, pharmacy) |
| TEN-S03 | Departments and Cost Centres | Tenant admin                         | Clinical / service / admin departments, specialties, cost-centre mapping    |
| TEN-S04 | Ward, Room and Bed Setup     | Tenant admin, nursing superintendent | Wards by type, rooms by category, beds with bed type, tariff class, status  |
| TEN-S05 | Holiday Calendar             | Tenant admin                         | Facility holidays used by scheduling, TAT and SLA timers                    |

### Workflows

**Set up wards and beds**

1.  Create a ward: name, code, type (General, Private, ICU, NICU, HDU, Isolation, Day care, Emergency), floor, nursing station, department.

2.  Add rooms: number, room category (General, Semi-private, Private, Suite) — the category maps to a bed tariff class in BILL.

3.  Add beds: number, bed type (normal, ICU, cradle, couch), attributes (oxygen, ventilator, isolation), status AVAILABLE.

4.  Bulk add: "create beds 1–20" generates bed codes from a pattern.

5.  Publish; the IPD bed board shows the new beds immediately.

### Business rules

- **BR-TEN-01** Codes (facility, department, ward, bed) are unique within the tenant and immutable once used in a transaction.

- **BR-TEN-02** Records in use are never deleted, only deactivated with an effective date; inactive beds disappear from allocation, not from history.

- **BR-TEN-03** A bed cannot be deactivated while occupied or reserved.

- **BR-TEN-04** Facility time zone drives display times and day-end; storage is UTC.

- **BR-TEN-05** Each facility has its own GSTIN where registered separately; invoices use the facility's GSTIN and address.

- **BR-TEN-06** Bed status changes come only from IPD events (assigned, released, cleaning, blocked); TEN-S04 can set BLOCKED / MAINTENANCE with reason.

- **BR-TEN-07** Holiday changes recalculate future slots in APT and warn if booked appointments fall on the new holiday.

### Permissions

TEN.PROFILE.EDIT, TEN.FACILITY.MANAGE, TEN.DEPARTMENT.MANAGE, TEN.BED.MANAGE, TEN.HOLIDAY.MANAGE. Default: Tenant admin all; Nursing superintendent TEN.BED.MANAGE.

### Data and events

Tables: tenant_master, facility_master, department_master, ward_master, room_master, bed_master, cost_centre_master, holiday_calendar.

Publishes ten.facility.changed.v1, ten.bed.changed.v1. Consumes ipd.bed.assigned.v1, ipd.bed.released.v1 (status update).

### Reports

Bed inventory by ward and type, bed attributes list, department directory.

### Edge cases

- Ward renamed: history keeps the old name on printed documents; new documents use the new name.

- Bed moved to another ward: allowed only when free; occupancy history stays with the bed id.

- Facility closed: becomes read-only; users must be reassigned first.

### Acceptance tests

| ID        | Given / When / Then                                                                                          |
|-----------|--------------------------------------------------------------------------------------------------------------|
| TC-TEN-01 | Given a new ward, when 20 beds are bulk-created, then 20 beds appear on the bed board as Available.          |
| TC-TEN-02 | Given an occupied bed, when an admin deactivates it, then the request fails with a clear reason.             |
| TC-TEN-03 | Given two facilities with different GSTINs, when invoices are created, then each uses its own GSTIN.         |
| TC-TEN-04 | Given a new holiday on a day with 12 appointments, when saved, then the admin sees the 12 affected bookings. |
| TC-TEN-05 | Given tenant A, when tenant B's admin lists facilities, then none of A's appear (RLS).                       |

## IAM — Identity and access

Users, roles, permissions, data scope, break-glass and support access. Keycloak holds credentials and MFA; IAM holds the hospital's authorisation model and pushes role claims into tokens. Service auth-service, schema authservice. Phase 0.

### Screens

| Code    | Screen                          | Users            | What they do                                                                                     |
|---------|---------------------------------|------------------|--------------------------------------------------------------------------------------------------|
| IAM-S01 | User List                       | Tenant admin, HR | Search users, status, roles, last login; invite, disable, reset MFA                              |
| IAM-S02 | User Detail and Role Assignment | Tenant admin     | Profile, facilities, roles per facility, data scope, discount and refund limits, signature image |
| IAM-S03 | Roles and Permissions           | Tenant admin     | Clone default roles, tick permissions by module and screen, view who has a role                  |
| IAM-S04 | Break-glass Review              | Privacy officer  | Review emergency accesses: who, patient, reason, duration; mark justified or escalate            |
| IAM-S05 | Approve Support Access          | Tenant admin     | Approve or reject Arkaa support requests, end sessions early                                     |

### Workflows

**Create a user**

1.  Admin enters name, mobile, email, employee code (or picks from HR), user type (staff, doctor, external).

2.  Assigns facilities and, per facility, roles and data scope (OWN, DEPARTMENT, FACILITY, TENANT).

3.  For doctors, links the PRC practitioner record (needed to sign notes and prescriptions).

4.  Sets financial limits where relevant: max discount %, max refund amount, approval levels.

5.  Save: IAM creates the Keycloak user, sends the activation link; publishes iam.user.created.v1.

**Break-glass**

1.  Clinician opens a restricted patient; a dialog asks for reason (from GI:BREAK_GLASS_REASON) and free text.

2.  Re-authentication (password or MFA).

3.  Access is granted for 60 minutes (cfg:iam.breakglass_minutes); every screen shows a red banner.

4.  Privacy officer is notified and reviews in IAM-S04 within 72 hours.

### Business rules

- **BR-IAM-01** Permission format MODULE.SCREEN.ACTION; actions are VIEW, CREATE, EDIT, DELETE, APPROVE, PRINT, EXPORT, plus module-specific ones (CANCEL, REFUND, SIGN).

- **BR-IAM-02** Default roles are templates; hospitals clone and edit them. Platform permissions (SA.\*) can never be granted inside a tenant.

- **BR-IAM-03** Segregation of duties: one user cannot both raise and approve the same discount, refund, PO or purchase above limit.

- **BR-IAM-04** Users are disabled, never deleted; their name stays on signed records.

- **BR-IAM-05** MFA mandatory for roles flagged requires_mfa (admin, billing manager, privacy officer, finance).

- **BR-IAM-06** Role changes take effect at next token refresh (≤ 5 min); sensitive actions re-check permission live.

- **BR-IAM-07** Break-glass is available only to clinical roles and always audited; more than 3 in a week per user flags the privacy officer.

- **BR-IAM-08** A user with no active role cannot sign in to the tenant.

### Data and events

Tables: user_master, role_master, permission_master, role_permission_map, user_role_map, break_glass_log, support_access_grant.

Publishes iam.user.created.v1, iam.user.disabled.v1, iam.role.changed.v1, iam.breakglass.used.v1. Consumes hr.employee.created.v1 (suggest user creation), hr.employee.exited.v1 (auto-disable).

### Reports

Users by role, dormant users (no login 60 days), privileged access report, break-glass log, segregation-of-duties conflicts.

### Edge cases

- Doctor visiting several hospitals in the group: one user, roles per facility.

- Locum doctor: user with an end date; disabled automatically after it.

- Admin removes their own admin role: blocked if they are the last tenant admin.

- Keycloak unavailable at user creation: user saved as PENDING_IDP, retried by outbox.

### Acceptance tests

| ID        | Given / When / Then                                                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| TC-IAM-01 | Given a new nurse with ward scope, when she opens the IP list, then only her ward's patients show.                               |
| TC-IAM-02 | Given a cashier with a 10% discount limit, when she approves her own 15% discount, then it is refused and routed to an approver. |
| TC-IAM-03 | Given a restricted patient, when a doctor uses break-glass, then access lasts 60 minutes and the privacy officer gets a task.    |
| TC-IAM-04 | Given the last tenant admin, when they remove their admin role, then the change is refused.                                      |
| TC-IAM-05 | Given HR marks an employee exited, when the event arrives, then the user is disabled within 1 minute.                            |
| TC-IAM-06 | Given a role loses BILL.INVOICE.CANCEL, when a user with that role cancels a bill 6 minutes later, then the call returns 403.    |

## ENT — Entitlements, licences and feature flags

Decides which modules a tenant may use, within which limits, and which features are switched on. The compact runtime and the shell both read it at start-up. Service licence-service, schema licenceservice. Phase 0.

### Screens

| Code    | Screen          | Users        | What they do                                                                       |
|---------|-----------------|--------------|------------------------------------------------------------------------------------|
| ENT-S01 | My Subscription | Tenant admin | See licensed modules, limits, usage against limits, renewal dates; request add-ons |

Licence and flag editing is in SA-S03 and SA-S04.

### Workflows

**Licence check at runtime**

1.  On start-up each service asks ENT whether its module is licensed for the tenant(s) it serves; results are cached in Valkey for 5 minutes.

2.  The gateway rejects calls to unlicensed modules with 403 module-not-licensed.

3.  Usage counters (users, beds, facilities, AI tokens, SMS) are incremented by events and compared to limits.

4.  At 80% and 100% of a limit, the tenant admin and Arkaa account manager are notified.

### Business rules

- **BR-ENT-01** Licence states: TRIAL, ACTIVE, GRACE, SUSPENDED, EXPIRED. Only TRIAL, ACTIVE, GRACE allow writes.

- **BR-ENT-02** Hard limits (named users, facilities) block creation beyond the limit; soft limits (AI tokens, SMS) warn and bill overage.

- **BR-ENT-03** Licence and flag changes take effect within 5 minutes without restart.

- **BR-ENT-04** Edge deployments carry a signed offline licence file valid for 30 days; renewal needs a connection or a new file.

- **BR-ENT-05** Feature flags are evaluated server-side; the UI only reflects them.

### Data and events

Tables: module_master (global), tenant_licence, feature_flag, usage_metric. Publishes ent.licence.changed.v1, ent.limit.reached.v1. Consumes iam.user.created.v1, ten.bed.changed.v1, aig.request.completed.v1, ntf.message.sent.v1 for counters.

### Edge cases

- Licence lapses with patients admitted: IPD and BILL enter GRACE so discharges and bills can finish.

- Offline edge site with an expired file: read-only plus emergency write for registration, billing and pharmacy for 72 hours.

### Acceptance tests

| ID        | Given / When / Then                                                                                            |
|-----------|----------------------------------------------------------------------------------------------------------------|
| TC-ENT-01 | Given LAB is not licensed, when a lab API is called, then the gateway returns 403 module-not-licensed.         |
| TC-ENT-02 | Given a 50-user limit with 50 users, when the admin invites one more, then it is refused with the limit shown. |
| TC-ENT-03 | Given a flag switched on in SA, when 5 minutes pass, then the feature appears without restart.                 |
| TC-ENT-04 | Given 80% of the SMS quota used, when the next message is sent, then the tenant admin is notified once.        |

## CFG — Configuration and custom fields

Typed settings with inheritance (platform → tenant → facility → department) and custom fields that hospitals add to screens without code. Service configuration-service, schema configurationservice. Phase 0.

### Screens

| Code    | Screen                 | Users        | What they do                                                                                                  |
|---------|------------------------|--------------|---------------------------------------------------------------------------------------------------------------|
| CFG-S01 | Configuration Centre   | Tenant admin | Browse settings by module, see effective value and where it comes from, override per facility or department   |
| CFG-S02 | Custom Fields Designer | Tenant admin | Add fields to supported screens: label, type, options (GI), required, validation, section, visibility by role |

### Workflows

**Change a setting**

1.  Admin finds the key (search by name or module), e.g. cfg:bill.discount.max_percent_without_approval.

2.  Screen shows the default, the tenant value and any facility/department overrides.

3.  Admin sets a new value at the chosen level; the type (number, boolean, enum, duration, JSON) is validated.

4.  Some keys need a second approver (requires_approval), e.g. tax and numbering keys.

5.  Saved values are versioned with effective-from date; services receive cfg.value.changed.v1 and refresh caches.

**Add a custom field**

1.  Choose the target entity (patient, admission, encounter, invoice, etc. — only entities marked extensible X in the Data Dictionary).

2.  Define the field: key, label, type (text, number, date, boolean, select, multi-select), options from a GI, required, regex, min/max.

3.  Place it: screen section and order, roles that can see/edit.

4.  Publish; the field appears on the screen and in the API under ext (JSONB) and can be used in reports and HUB rules.

### Business rules

- **BR-CFG-01** Resolution order: department → facility → tenant → platform default; the most specific wins.

- **BR-CFG-02** Every key has a type, default, allowed range, description and owning module; unknown keys are rejected.

- **BR-CFG-03** Changes are versioned and audited; rollback restores the previous value.

- **BR-CFG-04** Custom fields never change the database schema; they live in the entity's ext column and are validated against the field definition.

- **BR-CFG-05** A custom field in use cannot change type; it can be deactivated (hidden) but data is kept.

- **BR-CFG-06** Maximum 50 active custom fields per entity per tenant (performance guard).

### Data and events

Tables: config_key_master (global keys and defaults), config_value (overrides), custom_field_master. Publishes cfg.value.changed.v1, cfg.customfield.published.v1.

### Edge cases

- Two admins edit the same key: second save gets 409 with the newer value.

- Setting changes mid-day (e.g. day-end time): applies from the effective time; current open sessions keep the old value until closed.

- A custom field made required later: existing records are not invalidated; the rule applies on next edit.

### Acceptance tests

| ID        | Given / When / Then                                                                                                          |
|-----------|------------------------------------------------------------------------------------------------------------------------------|
| TC-CFG-01 | Given tenant discount limit 10% and Facility B 5%, when a Facility B cashier applies 7%, then approval is required.          |
| TC-CFG-02 | Given a new custom field "Referral source" on patient, when published, then it shows on registration and is saved under ext. |
| TC-CFG-03 | Given a key changed by mistake, when the admin rolls back, then the previous value is active and both changes are audited.   |
| TC-CFG-04 | Given a number key with range 0–100, when 150 is entered, then validation fails.                                             |

## MDM — Masters and Global Indicators

Shared reference data: Global Indicators (every dropdown), clinical code sets (ICD-10, ICD-O, LOINC, SNOMED CT subsets, CPT where licensed), the drug master and units of measure. Service configuration-service, schema configurationservice. Phase 0.

### Screens

| Code    | Screen                  | Users             | What they do                                                                                          |
|---------|-------------------------|-------------------|-------------------------------------------------------------------------------------------------------|
| MDM-S01 | Global Indicator List   | Tenant admin      | Browse all dropdown lists by module; see which are system-locked                                      |
| MDM-S02 | Global Indicator Detail | Tenant admin      | Add, reorder, deactivate values; set display text in languages; map to standard codes                 |
| MDM-S03 | Clinical Code Sets      | MRD, admin        | Import and browse ICD-10 / ICD-O / LOINC / SNOMED subsets; favourite lists per department             |
| MDM-S04 | Drug Master             | Pharmacist, admin | Generic, brand, strength, form, route, schedule (H, H1, X, NDPS), HSN, GST, pack size, formulary flag |

### Workflows

**Maintain a Global Indicator**

1.  Open the indicator, e.g. GI:TITLE, GI:RELIGION, GI:PAYMENT_MODE.

2.  Add a value: code (immutable), display text, sort order, active from date, optional mapping (e.g. FHIR or ABDM code).

3.  System values (flag locked) can be relabelled but not removed, because code depends on them (e.g. gender codes used by ABDM).

4.  Save; screens pick up the new value at next load (cached 5 minutes).

**Drug master upkeep**

1.  Import from a supplier or national list (CSV template), or add manually.

2.  Each brand links to a generic; formulary flag controls what doctors see first.

3.  Schedule H1 / X / NDPS flags drive pharmacy registers and prescription rules.

### Business rules

- **BR-MDM-01** Value codes are unique per indicator and immutable once used; text can change.

- **BR-MDM-02** Values are deactivated, not deleted; old records still show the old text.

- **BR-MDM-03** Locked system values cannot be deactivated.

- **BR-MDM-04** Code sets are versioned (e.g. ICD-10 2019 WHO); records store code, system and version.

- **BR-MDM-05** Drug master: brand must link to a generic; HSN and GST rate required for sale; NDPS drugs require a narcotic register outlet.

- **BR-MDM-06** Bulk imports run as a background job with a validation report; nothing is saved unless the file passes, or the admin chooses "import valid rows only".

### Data and events

Tables: global_indicator, global_indicator_detail, code_system_master, code_concept, drug_master, uom_master. Publishes mdm.indicator.changed.v1, mdm.drug.changed.v1 (PHR, EMR, BILL refresh).

### Edge cases

- Two hospitals in one tenant want different lists: values can be restricted to facilities.

- A drug is banned by regulator: deactivate with reason; open prescriptions for it are flagged to pharmacy.

- Large code set import (70,000 ICD codes): streaming import, progress bar, under 2 minutes.

### Acceptance tests

| ID        | Given / When / Then                                                                                                                                      |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| TC-MDM-01 | Given GI:RELIGION, when a value is deactivated, then new registrations don't offer it and old patients still show it.                                    |
| TC-MDM-02 | Given locked gender codes, when an admin tries to deactivate one, then it is refused.                                                                    |
| TC-MDM-03 | Given a 500-row drug CSV with 3 bad rows, when imported, then the report lists the 3 rows and nothing is saved unless the admin chooses valid rows only. |
| TC-MDM-04 | Given an ICD-10 search for "diabetes", when typed, then matching codes return in under 300 ms.                                                           |

## NUM — Number series

Issues every human-readable number: UHID, visit number, IP number, invoice, receipt, refund, PO, GRN, sample, report. Gap-free where law or audit requires it (tax invoices, receipts). Service configuration-service, schema configurationservice. Phase 0.

### Screens

| Code    | Screen        | Users                 | What they do                                                             |
|---------|---------------|-----------------------|--------------------------------------------------------------------------|
| NUM-S01 | Number Series | Tenant admin, finance | Define pattern, scope, reset rule, gap-free flag; see last number issued |

### Workflows

**Allocate a number**

1.  A service calls allocate(seriesCode, facilityId, date) inside its own transaction.

2.  NUM finds the series for the scope (tenant, facility, or facility + department).

3.  For gap-free series it locks the counter row (SELECT … FOR UPDATE), increments and records the allocation with the business id; for normal series it uses a PostgreSQL sequence (fast, gaps possible).

4.  The formatted number is returned, e.g. UH-BLR-26-000123, INV/BLR/2627/00045.

### Pattern tokens

{TENANT}, {FAC}, {DEPT}, {YYYY}, {YY}, {FY} (e.g. 2627), {MM}, {SEQ:n} (zero-padded to n digits), fixed text.

### Business rules

- **BR-NUM-01** Every series has a unique code per tenant and one owning module.

- **BR-NUM-02** Reset rules: never, yearly, financial year (April), monthly, daily.

- **BR-NUM-03** Gap-free series (invoice, receipt, credit note, refund): numbers are allocated only at finalisation, inside the same transaction; a cancelled document keeps its number and shows CANCELLED.

- **BR-NUM-04** GST invoice numbers ≤ 16 characters, only letters, digits, / and -, unique per GSTIN per financial year.

- **BR-NUM-05** A pattern can change only before its first use in the current period; changes are audited.

- **BR-NUM-06** UHID is tenant-wide (one patient one UHID across facilities) unless cfg:pat.uhid_scope = FACILITY.

### Data and events

Tables: number_series_master, number_allocation. No events; called synchronously in-process through num-api.

### Edge cases

- Two cashiers finalise at the same second: row lock serialises; no duplicates, no gaps.

- Database fails after allocation: the whole transaction rolls back, so the number is not used and not lost.

- Edge/offline site: facility-specific prefix so offline numbers never clash with central ones.

- Migration from an old system: series can start from a given number.

### Acceptance tests

| ID        | Given / When / Then                                                                                                            |
|-----------|--------------------------------------------------------------------------------------------------------------------------------|
| TC-NUM-01 | Given 50 parallel finalisations, when they complete, then 50 consecutive invoice numbers exist with no gap or duplicate.       |
| TC-NUM-02 | Given an FY-reset series, when the first invoice of 1 April is created, then the sequence restarts at 1 with the new FY token. |
| TC-NUM-03 | Given a pattern longer than 16 characters for a GST invoice series, when saved, then validation fails.                         |
| TC-NUM-04 | Given a cancelled invoice, when the bill list is viewed, then its number still appears marked Cancelled.                       |

## AUD — Audit

An append-only, hash-chained record of every write, every sensitive read (patient chart, restricted record, export, print) and every security event. It answers "who saw or changed what, when, from where" for NABH, DPDP and medico-legal cases. Service audit-service, schema auditservice. Phase 0.

### Screens

| Code    | Screen                | Users                                  | What they do                                                                                     |
|---------|-----------------------|----------------------------------------|--------------------------------------------------------------------------------------------------|
| AUD-S01 | Audit Trail           | Auditor, privacy officer, tenant admin | Filter by user, patient, entity, action, date, IP; see before/after values; export signed report |
| AUD-S02 | Patient Access Report | Privacy officer, MRD, patient (portal) | Everyone who opened a patient's record, when and why                                             |

### Workflows

**Write an audit record**

1.  The platform starter intercepts every command (create, update, delete, state change) and every annotated sensitive read.

2.  It writes an audit event to the service's outbox in the same transaction: actor, role, tenant, facility, patient, entity, id, action, changed fields (before/after, sensitive values masked), reason, IP, device, trace id.

3.  AUD consumes the event, adds prev_hash and computes hash = SHA-256(prev_hash + record), and appends it to the partition for that tenant and month.

4.  A nightly job verifies the chain and writes a signed checkpoint; any break raises a P1 alert.

### Business rules

- **BR-AUD-01** No update or delete on audit tables for any database role; the service account has INSERT and SELECT only.

- **BR-AUD-02** Audit is captured even when the action fails due to permissions (403s are audited).

- **BR-AUD-03** Sensitive field values (Aadhaar, PAN, passwords, OTPs) are never written in clear; only "changed" is recorded.

- **BR-AUD-04** Retention: 7 years default (cfg:aud.retention_years), MLC and legal-hold patients indefinitely; old partitions move to cold storage, still searchable on request.

- **BR-AUD-05** Viewing the audit trail is itself audited.

- **BR-AUD-06** Patients can see their own access history in the portal (names of roles, not staff names, by cfg:aud.portal_show_names).

### Data and events

Table: audit_log (partitioned by tenant and month). Consumes \*.audit.v1 from all services; publishes aud.chain.broken.v1 (alert).

### Edge cases

- AUD down: events wait in each service's outbox; nothing is lost; business work continues.

- Bulk imports: one summary audit record per batch plus a row-level file kept with the import job.

- Legal request for a patient: export with chain proof (hashes and checkpoint signature).

### Acceptance tests

| ID        | Given / When / Then                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------|
| TC-AUD-01 | Given a discount edit, when saved, then the audit shows user, before and after values, time and IP.             |
| TC-AUD-02 | Given the DB admin role, when it runs UPDATE audit_log, then the database refuses.                              |
| TC-AUD-03 | Given a record altered directly in storage, when the nightly check runs, then a chain-broken alert is raised.   |
| TC-AUD-04 | Given a patient's chart opened by 4 users, when the access report runs, then all 4 appear with time and reason. |
| TC-AUD-05 | Given an Aadhaar change, when audited, then the value is not visible in the audit record.                       |

## CON — Consent and privacy (DPDP, ABDM consent)

Privacy notices, patient consents (treatment, data processing, communication, research), ABDM consent artefacts and data principal requests under the Digital Personal Data Protection Act and Rules 2025. Service consent-service, schema consentservice. Phase 1.

### Screens

| Code    | Screen                  | Users                         | What they do                                                                             |
|---------|-------------------------|-------------------------------|------------------------------------------------------------------------------------------|
| CON-S01 | Privacy Notices         | Privacy officer               | Versioned notices per purpose and language; publish new versions                         |
| CON-S02 | Patient Consents        | Front office, nurses, doctors | Capture, view and withdraw consents; e-sign or scanned form; guardian consent for minors |
| CON-S03 | Data Principal Requests | Privacy officer               | Access, correction, erasure, nomination and grievance requests with SLA timers           |

### Workflows

**Consent at registration**

1.  Registration shows the current notice (language chosen by patient) and purpose checkboxes: treatment (mandatory), communication by SMS/WhatsApp, marketing, research, ABDM sharing.

2.  Patient or guardian signs on the pad or by OTP; record stores notice version, purposes, method, witness.

3.  Communication preferences flow to NTF; marketing opt-out blocks CRM campaigns.

**Data principal request**

1.  Request arrives from portal, email or counter; identity verified (OTP to registered mobile).

2.  Type set: access, correction, erasure, grievance, nominee.

3.  SLA timer starts (cfg:con.request_sla_days, default 30 days, grievance per Rules); task assigned to privacy officer.

4.  For erasure, the system checks legal retention (medical records, MLC, tax) and erases only what is not required by law; it explains what was kept and why.

5.  Response is generated, sent and stored; request closed.

**ABDM consent (HIU)**

1.  Doctor requests a patient's external records; CON creates a consent request with purpose, date range, HI types.

2.  Patient approves in their PHR app; ABDM sends the artefact; CON stores it and notifies ABDM module to fetch.

3.  Data is usable only within the artefact's expiry and purpose.

### Business rules

- **BR-CON-01** Treatment consent is required before a non-emergency encounter; emergencies proceed and capture consent later.

- **BR-CON-02** Consents are versioned; withdrawal stops future processing for that purpose, never deletes clinical records.

- **BR-CON-03** Minors (under 18) and incapable adults need guardian consent; the guardian's identity and relation are recorded.

- **BR-CON-04** Marketing communication needs an explicit opt-in; default unchecked.

- **BR-CON-05** ABDM data fetched under an artefact is tagged with the artefact id and hidden after expiry.

- **BR-CON-06** Data principal requests must be answered within the SLA; overdue requests escalate to the tenant admin.

- **BR-CON-07** Procedure-specific informed consents (surgery, anaesthesia, blood, HIV test) are created by their modules using CON templates and stored here.

### Data and events

Tables: privacy_notice, consent_record, abdm_consent_artefact, data_principal_request. Publishes con.consent.given.v1, con.consent.withdrawn.v1, con.abdm-artefact.granted.v1. Consumes pat.patient.registered.v1.

### Reports

Consent coverage (encounters without treatment consent), opt-in rates, open requests by age, breach register (with 72-hour notification tracker).

### Edge cases

- Unconscious patient: emergency flag; consent captured from relative or later from the patient.

- Patient withdraws communication consent: pending reminders are cancelled.

- Minor turns 18 during long treatment: consent re-captured at next visit.

### Acceptance tests

| ID        | Given / When / Then                                                                                                    |
|-----------|------------------------------------------------------------------------------------------------------------------------|
| TC-CON-01 | Given a patient who opted out of WhatsApp, when a reminder is due, then it goes by SMS or not at all, per rule.        |
| TC-CON-02 | Given an erasure request, when processed, then marketing data is removed and medical records kept with an explanation. |
| TC-CON-03 | Given a 15-year-old patient, when consent is captured, then guardian name and relation are required.                   |
| TC-CON-04 | Given an ABDM artefact expiring today, when tomorrow a doctor opens external records, then they are hidden.            |
| TC-CON-05 | Given a request 25 days old with 30-day SLA, when the daily job runs, then the privacy officer is reminded.            |

## DOC — Documents and print

Print templates and generated PDFs: registration card, prescription, bills and receipts, lab report, discharge summary, consent forms, labels and wristbands. Each generated document gets a QR code that verifies it is genuine. Service document-service, schema documentservice; files stored through FIL. Phase 0.

### Screens

| Code    | Screen                  | Users                 | What they do                                                                                                                           |
|---------|-------------------------|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| DOC-S01 | Print Template Designer | Tenant admin          | Edit letterhead, header/footer, fields, language, paper size (A4, A5, thermal 80 mm, label); preview with sample data; publish version |
| DOC-S02 | Generated Documents     | Staff (by permission) | Find, view, reprint, email or WhatsApp a generated document; see versions                                                              |

### Workflows

**Generate a document**

1.  A module calls generate(templateCode, entityId, language).

2.  DOC fetches the data snapshot from the owning service's API, merges it with the active template version (HTML + Handlebars), renders PDF (headless engine), adds QR (document id + hash).

3.  Stores the PDF in FIL, records generated_document with template version and data hash; returns a short-lived download URL.

4.  Reprints use the stored PDF and are stamped "Duplicate" with reprint count.

**Verify a document**

Anyone scanning the QR reaches a public page showing document type, number, date, hospital and a "Valid" or "Not found / altered" status — never clinical details.

### Business rules

- **BR-DOC-01** Templates are versioned; a document always records which version produced it.

- **BR-DOC-02** Statutory content (GSTIN, invoice number, HSN/SAC, tax breakup, doctor registration number on prescriptions) is locked in templates and cannot be removed.

- **BR-DOC-03** Reprints are marked "Duplicate", counted and audited; bills and receipts need PRINT permission for reprints.

- **BR-DOC-04** Clinical documents are generated only from signed data (signed note, verified report, signed summary).

- **BR-DOC-05** Sharing by email/WhatsApp sends a password-protected PDF or a time-limited link (default 7 days), per cfg:doc.share_mode.

- **BR-DOC-06** Supported languages per template: English plus up to 3 regional languages.

### Data and events

Tables: document_template_master, generated_document. Publishes doc.document.generated.v1. Uses FIL for storage and NTF for delivery.

### Edge cases

- Printer offline: document is still generated; user can print later from DOC-S02.

- Data changed after printing (e.g. amended report): new version generated; old one shows "Superseded" when verified.

- Very long bill (500 lines): rendered in under 5 seconds; summary page first.

### Acceptance tests

| ID        | Given / When / Then                                                                                                  |
|-----------|----------------------------------------------------------------------------------------------------------------------|
| TC-DOC-01 | Given a finalised invoice, when printed, then GSTIN, HSN/SAC and tax split appear and the QR verifies as Valid.      |
| TC-DOC-02 | Given a reprint, when printed, then it shows "Duplicate" and the reprint is audited.                                 |
| TC-DOC-03 | Given an amended lab report, when the old QR is scanned, then the page says Superseded.                              |
| TC-DOC-04 | Given a Hindi template, when a patient chooses Hindi, then the prescription prints in Hindi with English drug names. |

## NTF — Notifications

Sends SMS, WhatsApp, email and in-app messages from templates when rules fire on events: appointment reminders, bill and report ready, critical results, approvals, discharge updates. Service notification-service, schema notificationservice. Phase 1 (in-app in Phase 0).

### Screens

| Code    | Screen             | Users               | What they do                                                                                            |
|---------|--------------------|---------------------|---------------------------------------------------------------------------------------------------------|
| NTF-S01 | Message Templates  | Tenant admin        | Templates per channel and language; DLT template id for SMS; WhatsApp approved template name; variables |
| NTF-S02 | Notification Rules | Tenant admin        | Event → condition → recipients → channel order → timing (e.g. 24 h before appointment)                  |
| NTF-S03 | Message Log        | Front office, admin | Search sent messages; status sent/delivered/read/failed; resend                                         |
| NTF-S04 | Channel Providers  | Tenant admin        | SMS gateway, WhatsApp BSP, SMTP credentials (stored in vault), sender ids, test send                    |

### Workflows

**Event to message**

1.  NTF consumes a business event, e.g. apt.appointment.booked.v1.

2.  Matching rules are evaluated (CEL condition, e.g. appointment.type == 'NEW').

3.  Recipients resolved (patient, guardian, doctor, role); consent and quiet hours checked (CON, cfg:ntf.quiet_hours 21:00–08:00 for non-urgent).

4.  Message built from template in the recipient's language; channel order tried (e.g. WhatsApp, then SMS if not delivered in 10 minutes).

5.  Provider callbacks update status; failures retry 3 times with back-off, then show in the log.

### Business rules

- **BR-NTF-01** SMS must use DLT-registered templates and sender id; unregistered text is never sent.

- **BR-NTF-02** WhatsApp uses only pre-approved templates outside the 24-hour service window.

- **BR-NTF-03** No clinical details in SMS/WhatsApp bodies; send a secure link instead (e.g. report link with OTP).

- **BR-NTF-04** Patients without communication consent receive only transactional messages required for care (e.g. OTP, appointment confirmation), per cfg:ntf.transactional_without_consent.

- **BR-NTF-05** Critical alerts (critical lab values, code blue) ignore quiet hours and go to in-app + SMS to the doctor.

- **BR-NTF-06** Every message is logged with template version, recipient (masked), channel, provider id, cost unit.

### Data and events

Tables: notification_template_master, notification_rule, notification_log, channel_provider_config. Consumes events from all modules; publishes ntf.message.sent.v1, ntf.message.failed.v1.

### Reports

Messages by channel and status, delivery rate, cost per month, failed messages to retry.

### Edge cases

- Provider outage: switch to secondary provider if configured; else queue and retry.

- Patient changes mobile number: future messages use the new number; history keeps the old one masked.

- Same event fires twice: dedupe by event id; no duplicate messages.

### Acceptance tests

| ID        | Given / When / Then                                                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| TC-NTF-01 | Given an appointment booked for tomorrow 10:00, when the rule is 24 h before, then the reminder is sent today 10:00 on WhatsApp. |
| TC-NTF-02 | Given WhatsApp not delivered in 10 minutes, when the fallback runs, then SMS is sent with the DLT template id.                   |
| TC-NTF-03 | Given quiet hours, when a non-urgent message triggers at 22:00, then it is sent at 08:00.                                        |
| TC-NTF-04 | Given a duplicate event, when consumed twice, then only one message is sent.                                                     |
| TC-NTF-05 | Given a critical potassium result at 02:00, when verified, then the doctor gets in-app and SMS immediately.                      |

## FIL — Files

Stores and serves every uploaded or generated file — patient photos, ID scans, reports, PDFs, DICOM key images, import files — in S3-compatible storage with virus scanning, retention and access checks. No screens of its own; other modules upload and view through it. Service file-service, schema fileservice. Phase 0.

### Workflows

**Upload**

1.  The UI asks the owning module for an upload; the module calls FIL initiate(type, entityRef, size, contentType).

2.  FIL checks type and size limits (e.g. photo JPEG ≤ 200 KB, documents PDF/JPG/PNG ≤ 2 MB, imports ≤ 20 MB) and returns a presigned PUT URL valid for 5 minutes.

3.  The browser uploads directly to storage; FIL is notified, scans the file (ClamAV), computes SHA-256, and marks it AVAILABLE or QUARANTINED.

4.  The module links the file id to its record.

**Download**

The module checks the user's permission for the record, then FIL issues a presigned GET URL valid for 60 seconds. Every download of a patient file is audited.

### Business rules

- **BR-FIL-01** Files are never served from a public URL; only short-lived presigned URLs after a permission check.

- **BR-FIL-02** Allowed types per category are whitelisted by content sniffing, not just extension.

- **BR-FIL-03** Quarantined files are never served; the uploader sees "File failed security check".

- **BR-FIL-04** Storage path tenant/{tenantId}/{module}/{yyyy}/{mm}/{fileId}; buckets encrypted at rest (SSE), versioning on.

- **BR-FIL-05** Retention per category (cfg:fil.retention.\*); clinical files follow medical record retention; temporary files deleted after 24 hours.

- **BR-FIL-06** Files linked to MLC or legal hold cannot be deleted by any role.

### Data and events

Table: file_store (metadata: owner module, entity ref, category, size, hash, status, retention date). Publishes fil.file.available.v1, fil.file.quarantined.v1.

### Edge cases

- Upload interrupted: the record stays PENDING and is cleaned after 24 hours.

- Duplicate upload of the same file: hash match offers the existing file.

- Storage unavailable: upload fails fast with retry; nothing half-saved.

### Acceptance tests

| ID        | Given / When / Then                                                                           |
|-----------|-----------------------------------------------------------------------------------------------|
| TC-FIL-01 | Given a 3 MB patient document, when uploaded, then it is refused with the 2 MB limit shown.   |
| TC-FIL-02 | Given an EICAR test file, when uploaded, then it is quarantined and never downloadable.       |
| TC-FIL-03 | Given a user without access to a patient, when they request a file URL, then 403 is returned. |
| TC-FIL-04 | Given a download URL, when used after 60 seconds, then storage refuses it.                    |

## HUB — Workflow and Integration Hub

Lets a hospital change its processes without a deployment: edit a workflow or rule, test it, publish it. It runs approvals, human tasks, timers, integrations (REST, HL7, FHIR, files) and device feeds. Service workflow-service, schema workflowservice. Phase 0 (engine), Phase 1 (editor UI).

### Screens

| Code    | Screen                     | Users                         | What they do                                                                                                            |
|---------|----------------------------|-------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| HUB-S01 | Workflow Library           | Tenant admin, process owner   | List of workflows by module, status, version, last run; clone from Arkaa templates                                      |
| HUB-S02 | Workflow Editor            | Process owner                 | Visual and YAML editor: trigger, steps, conditions (CEL), approvals, timers, connectors; test with sample data; publish |
| HUB-S03 | Run Monitor                | Tenant admin, support         | Running/failed runs, step history, retry or cancel, payload view (masked)                                               |
| HUB-S04 | My Tasks Inbox             | All staff                     | Approvals and tasks assigned to me or my role, due time, approve/reject/complete with comment                           |
| HUB-S05 | Connectors                 | Integration admin             | Configure external systems: base URL, auth (vault ref), mapping, rate limit, test call                                  |
| HUB-S06 | Device and IoT Integration | Biomedical, integration admin | Register devices (analysers, monitors, kiosks), contributor status, last reading, mapping to parameters                       |

### Workflows

**Publish a workflow (no deployment)**

1.  Process owner clones a template, e.g. "Discount approval": trigger bill.discount.requested.v1.

2.  Edits steps: if discountPercent \<= 10 auto-approve; if ≤ 25 billing manager; else medical superintendent, timeout 2 h then escalate.

3.  Validates: schema, CEL expressions compile, every path ends, referenced roles and connectors exist.

4.  Tests with sample payloads in a sandbox run; results show each path taken.

5.  Publishes as a new version (DRAFT → TESTED → PUBLISHED). New runs use the new version; running ones finish on their version.

6.  Rollback = republish the previous version in one click.

**Human task**

1.  A step creates a task for a user or role with form fields and due time.

2.  Task appears in My Tasks and as a notification.

3.  Completion sends the decision back to the run; overdue tasks escalate per step settings.

### Step types

Trigger (event, schedule, API call, manual), condition, call service API (from allow-listed internal APIs), human task/approval, timer/wait, send notification, connector call (REST, FHIR, HL7 v2, SFTP file), transform (JSON mapping), set custom field, emit event, end.

### Business rules

- **BR-HUB-01** Workflows can only call allow-listed internal APIs with the permissions of a named service account; they cannot run arbitrary code.

- **BR-HUB-02** Only PUBLISHED versions run in production; a version must pass validation and at least one test run to become TESTED.

- **BR-HUB-03** Every run is idempotent per trigger event id; retries never double-act.

- **BR-HUB-04** Core safety rules (e.g. allergy checks, gap-free numbering, audit) cannot be disabled by workflows.

- **BR-HUB-05** Connector secrets live in the vault; the UI shows only a reference.

- **BR-HUB-06** Run history kept 90 days (cfg:hub.run_retention_days); payloads with patient data are masked in the monitor.

- **BR-HUB-07** Device readings go to a verification queue; nothing becomes a final clinical result without a human or a validated auto-verification rule.

### Data and events

Tables: workflow_definition, workflow_version, workflow_run, workflow_step_run, human_task, connector_master, device, device_reading. Lifecycle: workflow_version DRAFT → TESTED → PUBLISHED (→ RETIRED). Publishes hub.run.completed.v1, hub.run.failed.v1, hub.task.created.v1, hub.task.completed.v1; consumes any event a workflow subscribes to.

### Shipped templates

Discount approval, refund approval, high-value PO approval, emergency purchase, admission estimate approval, discharge clearance, critical value escalation, pre-auth follow-up (IRDAI 1 h), incident reporting route, new-joiner onboarding.

### Edge cases

- Approver on leave: task delegates to the backup set in HR / IAM; otherwise escalates on timeout.

- External system down: connector retries with back-off; run waits; after limit, run fails visibly with a retry button.

- A workflow loops: max 500 steps per run, then it is stopped and flagged.

### Acceptance tests

| ID        | Given / When / Then                                                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| TC-HUB-01 | Given an edited discount workflow, when published, then the next discount request follows the new limits without any deployment. |
| TC-HUB-02 | Given a CEL expression with a typo, when validated, then publishing is blocked with the line shown.                              |
| TC-HUB-03 | Given an approval not acted on in 2 hours, when the timer fires, then it escalates to the next level and notifies both.          |
| TC-HUB-04 | Given a version rolled back, when a new run starts, then it uses the previous version; running ones finish unchanged.            |
| TC-HUB-05 | Given the same trigger event delivered twice, when processed, then only one run exists.                                          |

## AIG — AI Gateway

The single route from Arkaa to AI models. It holds prompts, chooses models per task, grounds outputs in the patient record, masks data, logs and meters every call. First use: the living discharge summary. Service ai-service, schema aiservice. Phase 1.

### Screens

| Code    | Screen                      | Users                         | What they do                                                                                                        |
|---------|-----------------------------|-------------------------------|---------------------------------------------------------------------------------------------------------------------|
| AIG-S01 | AI Prompts and Model Routes | Arkaa AI team                 | Versioned prompt templates per task; model route (provider, model, region, max tokens, fallback); evaluation scores |
| AIG-S02 | AI Usage and Audit          | Tenant admin, privacy officer | Calls by task and user, tokens and cost, acceptance rate (how much of a draft doctors kept), flagged outputs        |

### Workflows

**Draft a discharge summary**

1.  IPD calls aig.draft(task='DISCHARGE_SUMMARY', encounterId) when a discharge is planned and again on each significant event ("living draft").

2.  AIG collects the facts through module APIs: diagnoses, procedures, notes, key results, medications on discharge, course in hospital, allergies, follow-up — only for this encounter and only what the requesting user may see.

3.  Identifiers are replaced with tokens (name, UHID, phone, address); facts carry source ids.

4.  The prompt template version and model route are applied; the model is hosted in an Indian region.

5.  The output is checked: every sentence must cite at least one source id; drug names and doses must match the discharge medication list; unsupported sentences are removed or marked for review.

6.  The draft returns to IPD with citations; the doctor edits and signs. AIG records accepted vs edited text.

### Business rules

- **BR-AIG-01** AI never finalises clinical content; a clinician signs every output.

- **BR-AIG-02** Only AIG may call external models; other services call AIG.

- **BR-AIG-03** Patient identifiers are masked before leaving the platform; data residency India for clinical tasks.

- **BR-AIG-04** Every call logs prompt version, model, input fact ids (not raw text), output hash, tokens, latency, user, cost.

- **BR-AIG-05** Groundedness check: sentences without a source are dropped or flagged; doses must match orders exactly.

- **BR-AIG-06** Per-tenant monthly token budget (ENT); at 100% AI features degrade to manual templates, never block discharge.

- **BR-AIG-07** A prompt change requires an evaluation run on the golden set (≥ 50 anonymised cases) with no drop in accuracy before publishing.

- **BR-AIG-08** Tenants can turn AI off per task; the manual workflow remains complete.

### Data and events

Tables: prompt_template, model_route, ai_request_log. Publishes aig.request.completed.v1 (metering). Consumes ipd.discharge.planned.v1 and discharge events to refresh the living draft.

### Other planned tasks

ICD-10 coding suggestions for MRD, pre-auth clinical summary for INS, referral letter, patient-friendly discharge instructions in regional languages, radiology report drafting (Phase 3).

### Edge cases

- Model provider slow or down: fallback route; if all fail, the doctor gets a structured template pre-filled with facts (no prose).

- Contradictory notes in the record: draft lists both with sources and flags for doctor review.

- Sensitive conditions (HIV, psychiatric): included only if the requesting user may see them; patient copy follows privacy settings.

### Acceptance tests

| ID        | Given / When / Then                                                                                                                         |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| TC-AIG-01 | Given an admission with notes and results, when a draft is requested, then it returns in under 30 seconds with a source for every sentence. |
| TC-AIG-02 | Given a dose in the draft differing from the discharge orders, when checked, then the line is flagged and not auto-accepted.                |
| TC-AIG-03 | Given an outbound model call, when inspected, then no patient name, UHID or phone is present.                                               |
| TC-AIG-04 | Given the token budget exhausted, when a discharge is planned, then a fact-filled template appears and discharge proceeds.                  |
| TC-AIG-05 | Given a new prompt version scoring lower on the golden set, when publishing is attempted, then it is blocked.                               |
