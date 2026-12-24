# Phase 1 feature 1 - Patient registration

Status: complete; open questions decided under owner delegation (24 Dec 2026, section 9) for the owner's later review.

## 1. Problem statement
- **Who:** front-desk staff at a hospital or clinic, and every later user who needs to know which patient they are looking at (nurse, doctor, cashier, pharmacist).
- **What hurts today:** registration in older systems takes several minutes, creates duplicate records for the same person (same mobile, slightly different spelling), stores Aadhaar in plain text, and gives the patient nothing to carry. Later screens show the wrong or incomplete patient header, so mix-ups happen at billing and pharmacy.
- **Outcome wanted:** a returning patient is found from the mobile number in seconds; a new patient is registered in under 60 seconds with a UHID; duplicates are blocked or flagged; Aadhaar is never shown beyond the last 4 digits; the patient leaves with a printed card (UHID, QR) and slip; every later screen shows the same patient banner.

## 2. Scope
**In scope (Phase 1)**
- Everything already defined in Phase 0 stories CORE-019 (patient service: record, relations, flags, documents, registration event, duplicate check, list, export, import) and WEB-007 (registration drawer PAT-S01, list PAT-S05, details PAT-S06, import PAT-S07, selector PAT-S09). These are prerequisites, not repeated here.
- Registration card and registration slip print (PAT-S08) through the Phase 0 document service, with a QR that verifies the card.
- Patient banner (PAT-S02), one shared component used by OPD, billing and pharmacy screens.
- Search by ABHA number (exact match on the search hash) in the existing list and selector.

**Out of scope (later phases)**
- ABHA creation and verification with ABDM (OTP, Scan & Share, kiosk PAT-S10) - ABDM integration phase. In Phase 1 the ABHA number and address are typed in and format-checked only.
- Duplicate review and merge screen (PAT-S04). Phase 1 records suspected duplicates in `patient_duplicate_candidate`; reviewing and merging comes later.
- Registration fee collection: delivered by feature 3 (billing) through the `pat.patient.registered.v1` event.
- "Create OPD visit now" in the drawer: delivered by feature 2 (OPD).
- Newborn and unknown-patient registration from IPD / ER.

## 3. Description and user roles
| Role | Can do |
|---|---|
| Front office (`PAT.PATIENT.CREATE`, `PAT.PATIENT.EDIT`, `PAT.CARD.PRINT`) | Register, edit, search, print card and slip |
| Doctor, nurse, cashier, pharmacist (`PAT.PATIENT.VIEW`) | Search, view banner and details; print nothing |
| MRD / medical records (`PAT.PATIENT.VIEW`, `PAT.CARD.PRINT`) | Reprint card (reprint is audited with a reason) |
| Privacy officer (`PAT.IDENTIFIER.REVEAL`) | View a full identifier with a reason (CORE-019); not part of this feature's screens |

### Main flows
**A. Register and print (happy path)**
1. Front office opens the drawer (Ctrl+N), types the mobile number; matches appear (CORE-019 / WEB-007).
2. No match chosen; staff fills mandatory fields and saves. The service allocates the UHID from the `UHID` number series of the facility and publishes `pat.patient.registered.v1`.
3. The drawer shows "Registered: UHID ..." with buttons **Print card** and **Print slip**; Print card is focused.
4. Print card calls the render endpoint; the document service returns a PDF (CR80 card size 85.6 x 54 mm) that opens in the browser print dialog.
5. Print slip returns an A5 portrait PDF with patient details and registration date/time.

**B. Reprint**
1. User opens patient details (PAT-S06) and presses **Reprint card**.
2. A reason is mandatory (lost card, damaged, other + text). The reprint is recorded as a new document with `reprint = true` and appears in the audit trail.

**C. Verify a card**
1. Anyone scans the QR on the card; it opens the document service public verification page (CORE-014).
2. The QR carries an opaque verification reference. The page shows only "Genuine card issued by <facility name> on <date>" (or not genuine); UHID, name and masked mobile show only after sign-in with patient view access (decision Q4).

**D. Banner**
1. Any screen that works on one patient shows the banner at the top: photo, full name, UHID, age/sex, masked mobile, blood group, flags (VIP, MLC, allergy, emergency), and, when supplied by the host screen, encounter number and payer.
2. Clicking the UHID opens the details drawer if the user has `PAT.PATIENT.VIEW`.

### Errors
| Situation | Code | What the user sees |
|---|---|---|
| Print requested for a patient of another tenant or unknown id | `PATIENT_NOT_FOUND` (404) | "Patient not found" |
| Card template missing for the facility and no tenant default | `DOCUMENT_TEMPLATE_MISSING` (422) | "Card format not set up. Ask your administrator." |
| Reprint without reason | `REPRINT_REASON_REQUIRED` (422) | Reason field highlighted |
| User lacks `PAT.CARD.PRINT` | `FORBIDDEN` (403) | Print buttons hidden; direct call refused |
| Patient status `MERGED` or `INACTIVE` | `PATIENT_NOT_ACTIVE` (409) | "This record is not active" with link to the surviving record when merged |
| Document service unavailable | `DOCUMENT_SERVICE_UNAVAILABLE` (503) | "Printing is not available now. The patient is registered; print later from patient details." |

## 4. Field-level data

### 4.1 Patient record (owned by CORE-019; listed here for the Indian standards the card, slip and banner rely on)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| uhid | varchar | 30 | Y (system) | Unique per tenant, never reused | Next value of facility `UHID` series | CORE-011 number series | Hospital UHID; pattern per tenant, e.g. `HSP-2026-000123` |
| first_name | varchar | 100 | Y | Letters, space, `.` `'` `-` | - | User | - |
| middle_name, last_name | varchar | 100 | N | As first name | - | User | - |
| gender | varchar | 10 | Y | Global Indicator `GENDER` (MALE, FEMALE, OTHER) | None | User | - |
| date_of_birth | date | - | DOB or age | Not in future; age 0-150 | - | User or computed from age (`dob_estimated = true`) | Display DD-MM-YYYY |
| primary_mobile | varchar | 13 | Y (guardian mobile for minors; "no mobile" with reason for emergency) | 10 digits starting 6-9, stored E.164 `+91XXXXXXXXXX` | - | User | +91 mobile |
| present_pincode | char | 6 | N | 6 digits, first digit 1-9 | - | User | India Post PIN code |
| present_state | varchar | 2 | N | GST state code list (01-38, 97) via Global Indicator `STATE` | Facility state | User | GST state codes |
| aadhaar | bytea (encrypted) + blind index | 12 digits input | N | 12 digits, Verhoeff check digit, never mandatory | - | User | Display `XXXX XXXX 1234` (last 4 only) everywhere |
| abha_number | bytea (encrypted) + search hash | 14 digits input | N | 14 digits, displayed `XX-XXXX-XXXX-XXXX` | - | User (typed; ABDM verification later) | ABDM ABHA number |
| abha_address | varchar | 64 | N | `^[a-zA-Z0-9._]{4,32}@(abdm|sbx)$`, lower-cased | - | User | ABDM ABHA address |
| blood_group | varchar | 3 | N | Global Indicator `BLOOD_GROUP` | - | User | - |
| photo_file_id | uuid | - | Y if MLC | JPEG, max 200 KB | - | CORE-013 file service | - |
| flags | set | - | N | VIP, MLC, EMERGENCY, ALLERGY | none | User / allergy text | - |

### 4.2 Registration card (new, rendered document `PATIENT_CARD`)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| facility_name | text | 200 | Y | - | - | organisation `facility_master.name` | - |
| facility_logo | image | - | N | - | Tenant logo | organisation `logo_file_id` | - |
| patient_name | text | 100 (truncated with ellipsis) | Y | Title + first + last | - | patient | - |
| uhid | text | 30 | Y | - | - | patient | - |
| uhid_barcode | Code 128 | - | Y | Encodes UHID only | - | rendered | - |
| age_sex | text | 12 | Y | e.g. `34 Y / F` | - | patient (age computed on print date) | - |
| mobile_masked | text | 14 | Y | `+91 XXXXXX7890` | - | patient | +91 |
| blood_group | text | 3 | N | - | blank | patient | - |
| registered_on | date | 10 | Y | - | Registration date | patient_registration | DD-MM-YYYY |
| verification_qr | QR | - | Y | Encodes the public verification URL only, no personal data | - | document service | - |
| reprint_marker | text | 10 | Y on reprint | `REPRINT n` | - | document | - |

### 4.3 Registration slip (new, rendered document `PATIENT_REG_SLIP`, A5)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| All card fields | - | - | - | - | - | as 4.2 | - |
| relation | text | 120 | N | e.g. `S/O Ramesh Kumar` | - | patient relation | S/O, D/O, W/O, C/O |
| address | text | 300 | N | Present address, one line | - | patient | PIN code |
| aadhaar_masked | text | 14 | N | `XXXX XXXX 1234` or blank | - | patient | Last 4 only |
| abha_number_masked | text | 17 | N | `XX-XXXX-XXXX-1234` | - | patient | ABHA |
| registered_by | text | 100 | Y | User display name | - | auth `/me` | - |
| registered_at | datetime | 16 | Y | - | - | patient_registration | DD-MM-YYYY HH:mm, facility time zone |

### 4.4 Reprint request
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| document_type | enum | - | Y | `PATIENT_CARD` or `PATIENT_REG_SLIP` | - | button | - |
| reason_code | enum | - | Y on reprint | `LOST`, `DAMAGED`, `OTHER` | - | user | - |
| reason_text | varchar | 200 | Y if `OTHER` | 5-200 characters | - | user | - |

### 4.5 Patient banner (display only)
| Field | Source | Rule |
|---|---|---|
| Photo | file service signed URL (60 s) | Placeholder initials when none |
| Name | patient | Full name, `Baby of ...` shown as stored |
| UHID | patient | Copy button |
| Age / sex | patient | Computed today; `(est.)` when `dob_estimated` |
| Mobile | patient | Masked `+91 XXXXXX7890` |
| Blood group | patient | Hidden when empty |
| Flags | patient_flag | VIP only for roles allowed by BR-PAT-06; MLC red; allergy amber with tooltip text |
| Encounter, payer | host screen input | Optional slots filled by OPD / billing |

## 5. Screens
Layout follows the approved registration design (Registration Screen sheet, PAT-S01/S05/S06) and the approved white and orange theme (WEB-024).

| Screen | Change in Phase 1 | Actions | Permission |
|---|---|---|---|
| PAT-S01 Registration drawer (WEB-007) | After save: success panel with UHID, **Print card** (focused, Enter), **Print slip**, **Close** | Print card, print slip | `PAT.CARD.PRINT` |
| PAT-S06 Patient details (WEB-007) | Header becomes the patient banner; **Reprint card**, **Reprint slip** in the actions menu; "Printed documents" tab lists prints with date, user, reason | Reprint with reason | `PAT.CARD.PRINT` |
| PAT-S05 Patient list and PAT-S09 selector (WEB-007) | "Search by" gains **ABHA number** | Search | `PAT.PATIENT.VIEW` |
| PAT-S02 Patient banner (new shared component) | Used by details drawer now, OPD / billing / pharmacy later | Copy UHID, open details | `PAT.PATIENT.VIEW` |

## 6. Acceptance criteria
| ID | Given / When / Then |
|---|---|
| AC-PAT1-01 | Given a patient just registered at facility F, when the user presses Print card, then a PDF of 85.6 x 54 mm opens showing F's name, the patient's name, UHID, Code 128 barcode of the UHID, age/sex, masked mobile and a QR. |
| AC-PAT1-02 | Given a printed card, when its QR is scanned, then the public page shows "Genuine", the facility and the issue date and nothing else; the QR holds an opaque verification reference, not the UHID; the UHID, name and masked mobile show only after sign-in with patient view access. |
| AC-PAT1-03 | Given a patient with a valid synthetic Aadhaar ending 0124 and ABHA number 91-1234-5678-9012, when the slip is printed, then it shows `XXXX XXXX 0124` and `XX-XXXX-XXXX-9012` and the PDF text contains no other digits of either number. |
| AC-PAT1-04 | Given a patient with a card already printed, when the user reprints without a reason, then the request is refused with `REPRINT_REASON_REQUIRED`; with reason `LOST`, the new card shows `REPRINT 1` and an audit entry records user, time and reason. |
| AC-PAT1-05 | Given a user without `PAT.CARD.PRINT`, when they open the drawer or details, then no print buttons show, and a direct call to the print endpoint returns 403. |
| AC-PAT1-06 | Given a patient of tenant A, when a user of tenant B calls the print endpoint with that id, then the response is 404 `PATIENT_NOT_FOUND` (cross-tenant test). |
| AC-PAT1-07 | Given a patient with VIP and allergy flags, when a nurse without VIP visibility opens the banner, then the allergy flag shows and the VIP flag does not. |
| AC-PAT1-08 | Given a patient registered with age 34 and no DOB, when the banner shows, then age reads `34 Y (est.)`. |
| AC-PAT1-09 | Given an ABHA number stored for a patient, when the user selects "ABHA number" and types the 14 digits with or without dashes, then that patient is the only result. |
| AC-PAT1-10 | Given the document service is down, when the user prints after registering, then the patient stays registered and the message tells them to print later from details. |
| AC-PAT1-11 | Given a facility with no card template and no tenant default, when printing, then `DOCUMENT_TEMPLATE_MISSING` is returned; the seeded default template makes this case not occur in a fresh install. |

## 7. Technical evaluation and architecture
- **Services touched:** patient (`arkaa-platform/services/patient`, schema `patient_service`, from CORE-019), document (CORE-014, render and verification), file (photo), configuration (number series; template choice setting `pat.card.template_code`), organisation (facility name, logo). Web: `arkaa-web` patient feature plug-in from WEB-007, plus the banner in `shared/ui`.
- **New tables / migrations:** `patient_service.patient_printed_document` (id uuid v7, tenant_id, facility_id, patient_id, document_type, document_id (from document service), reprint_no int, reason_code, reason_text, audit columns, version, RLS policy `rls_patient_printed_document__tenant_isolation`). Migration `V<yyyyMMddHHmm>__create_patient_printed_document.sql`. No change to CORE-019 tables. Default templates `PATIENT_CARD` and `PATIENT_REG_SLIP` seeded for the platform tenant through the document service template seed.
- **API (contract first, `contracts/openapi.yaml`):**
  - `POST /api/v1/patients/{id}/documents` body `{documentType, reasonCode?, reasonText?}` with `Idempotency-Key`; returns `201 {documentId, downloadUrl, reprintNo}`; download URL from the file service (60 s).
  - `GET /api/v1/patients/{id}/documents?cursor=` lists printed documents.
  - Patient list search type `ABHA_NUMBER` added to the CORE-019 list endpoint (additive, non-breaking).
- **Events:** consumes none new. Publishes `pat.patient.document-issued.v1` `{patientId, documentType, reprintNo}` for audit and reporting.
- **Reuse:** UHID from CORE-011; QR verification, rendering and storage from CORE-014 and CORE-013; flags, masking and search hash from CORE-019. No new service.
- **Risks:** browser print scaling breaks the card size - mitigated by fixed-size PDF and a print-at-100% hint; thermal card printers vary - card template configurable per facility; personal data on a public verification page - the page shows no patient identifiers (opaque reference; details only after sign-in).
- **Alternatives considered:** printing from HTML in the browser (rejected: no verifiable QR, layout drifts between browsers); storing the card as an image per patient (rejected: wasted storage, re-render is cheap).

## 8. Stories
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| PAT-101 | Registration card and slip documents with reprint audit | arkaa-platform | S | squad:beta | CORE-019, CORE-014 |
| PAT-102 | Patient banner, print and reprint actions, ABHA search option | arkaa-web | S | squad:alpha | WEB-007, PAT-101 |

The Phase 0 stories CORE-019 and WEB-007 must be merged first; they carry the registration itself.

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | The Registration Screen sheet stores the full Aadhaar number (encrypted). Under the Aadhaar Act and UIDAI rules a hospital that is not an authorised requesting entity should not store full Aadhaar numbers. Store full number or last 4 only? | Store only the last 4 digits plus a keyed hash for duplicate search; do not keep the full number. Change CORE-019 before it is built. |
| Q2 | Caste category is in the approved sheet. Keep it? | Remove it from registration; collect only where a government scheme form requires it, in that scheme's module. |
| Q3 | Card size and printer: CR80 plastic/thermal card or A6 paper card? | CR80 PDF as default, A6 paper as a second seeded template chosen per facility. |
| Q4 | What may the public QR page show? | (Superseded by the decision below.) Genuine/not genuine, facility, issue date, UHID, first name, masked mobile. No age, address or identifiers. |
| Q5 | Should the gender default stay empty (spec) or MALE (current app)? | Empty; the user must choose. |
| Q6 | Is a reprint charged? | No charge in Phase 1; reprint is free and audited. |

### Decisions (owner-delegated, conservative, 24 Dec 2026; for the owner's later review)
- Q1: store only the last 4 Aadhaar digits plus a keyed hash for the duplicate search; the full number is not kept. CORE-019 (arkaa-platform#72) currently stores the full number encrypted, so it is changed to this before PAT-101 starts; until then no screen captures Aadhaar.
- Q2: caste category is not collected at registration.
- Q3: CR80 card PDF as the default template; A6 paper card seeded as a second template, chosen per facility.
- Q4: the QR carries an opaque verification reference, not the UHID; the public page answers only genuine or not, the facility and the issue date. Patient details (UHID, name, masked mobile) show only after sign-in with patient view access. AC-PAT1-02 changes accordingly.
- Q5: gender has no default; the user must choose.
- Q6: reprints are free in Phase 1 and every reprint is audited with a reason.
