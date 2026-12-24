# Phase 1 feature 2 - OPD queue and consultation

Status: complete; open questions decided under owner delegation (24 Dec 2026, section 9) for the owner's later review.

## 1. Problem statement
- **Who:** front office (creates the visit, runs the token queue), nurses (vitals), doctors (consultation and prescription), patients waiting outside the doctor's room, and the pharmacist who reads the prescription.
- **What hurts today:** patients do not know their turn and crowd the doctor's door; doctors work from paper slips; vitals written by the nurse are lost before the patient reaches the doctor; prescriptions are handwritten and misread at the pharmacy; nobody can say how long patients waited.
- **Outcome wanted:** every visit gets a token number for its doctor for the day; the doctor's worklist shows who is waiting, whose vitals are done and who has an abnormal value; the consultation is recorded in a short structured note with an ICD-10 diagnosis; a printed prescription with a QR reaches the pharmacy as a structured list; waiting and consultation times are measured from the timestamps.

## 2. Scope
**In scope (Phase 1)**
- OPD visit creation for a registered patient: department, doctor, visit type, payer class, priority with reason. A visit opens an OP encounter (CORE-020).
- Walk-in token per doctor per facility per day, starting at 1; priority tokens jump the queue with a reason (BR-APT-05).
- Token console: call next, skip, recall, transfer to another doctor of the same department, mark "left without being seen".
- Live queue refresh on the console and the doctor worklist (server push, SSE).
- Vitals entry with reject limits and abnormal flags (BR-OPD-04).
- Doctor worklist for the signed-in doctor: waiting, vitals done, in consultation, completed; red flag for abnormal vitals.
- Consultation note: chief complaints, history, examination, diagnoses (ICD-10 or free text, provisional or final), advice, follow-up date. Sign locks the note; corrections are addenda.
- Prescription: medicines by generic name (brand optional), strength, form, dose, frequency, route, duration, quantity, instructions; printed as A5 with a QR through the document service; published as an event for the pharmacy (feature 4).
- Follow-up flag: a visit with the same doctor within the free follow-up window is marked so billing (feature 3) can waive the fee (BR-APT-02).
- "Create OPD visit now" button in the registration success panel (PAT-S01).

**Out of scope (later phases)**
- Appointment booking, doctor schedules, slots, reminders, no-show automation (APT-S01, S02, S03).
- Waiting-area display board and audio calls (APT-S05).
- Lab and radiology orders from the consultation (the orders contract CORE-020 is ready; the fulfilling modules are later).
- Internal and external referrals (OPD-S04), admission advice (BR-OPD-06), teleconsultation.
- Clinical templates per specialty, decision support, drug interaction checks, digital signature.
- Offline consultation (the front line offline mode comes with its own story).
- Fee collection: billing (feature 3) prices and collects from the `opd.visit.started.v1` event.

## 3. Description and user roles
| Role | Permissions | Can do |
|---|---|---|
| Front office | `OPD.VISIT.CREATE`, `OPD.VISIT.CANCEL`, `OPD.QUEUE.MANAGE`, `OPD.VISIT.VIEW` | Create and cancel visits, run the token console, transfer tokens |
| Nurse | `OPD.VITALS.RECORD`, `OPD.QUEUE.MANAGE`, `OPD.VISIT.VIEW` | Record and correct vitals, call tokens for the doctor |
| Doctor | `OPD.CONSULT.WRITE`, `OPD.PRESCRIPTION.PRINT`, `OPD.QUEUE.MANAGE`, `OPD.VISIT.VIEW` | Own worklist, call next, write and sign consultations, prescribe, print |
| Pharmacist, cashier | `OPD.VISIT.VIEW` | See visit and signed prescription (read only) |
| Medical records | `OPD.VISIT.VIEW`, `OPD.PRESCRIPTION.PRINT` | Reprint a prescription with reason |

Only a practitioner of type `DOCTOR` with status `ACTIVE` in the practitioner registry (CORE-018), mapped to the visit's facility and department, and linked to the signed-in user (PRC-101) can write or sign a consultation, and only for visits assigned to them.

### Main flows
**A. Create visit and token (front office)**
1. From the registration success panel or the OPD visit screen, staff picks the patient (selector PAT-S09), department and doctor. The doctor list shows only active doctors mapped to that department at the current facility, with the number waiting.
2. Visit type defaults to `NEW`, or `FOLLOW_UP` when the patient had a completed visit with the same doctor in the last `opd.followup_window_days`; staff may change it.
3. Payer class defaults to `CASH` (Phase 1 supports `CASH` only for billing; the field is stored for later phases).
4. Optional priority: `SENIOR_CITIZEN`, `EMERGENCY`, `DIFFERENTLY_ABLED`, `PREGNANT`, `VIP` with a reason text for `VIP` and `EMERGENCY`.
5. Save. The service checks BR-OPD-01 (one active visit per patient per doctor per day), opens an OP encounter (CORE-020), allocates the next token for doctor + facility + date, and publishes `opd.visit.started.v1`. The screen shows "Token 14 - Dr. Meera Iyer, Room 3" with **Print token slip** (A7/thermal 80 mm through the document service).

**B. Queue (front office, nurse or doctor)**
1. Token console lists tokens for the chosen doctor and date in queue order: priority tokens first by creation time, then normal tokens by number.
2. **Call next** sets the first `WAITING` (or `VITALS_DONE`) token to `CALLED`; only one token per doctor can be `CALLED` or `IN_CONSULT` at a time.
3. **Skip** returns a `CALLED` token to the queue after the next 3 tokens (setting `opd.skip_requeue_after`); after 2 skips it is shown as `SKIPPED` and only **Recall** brings it back.
4. **Transfer** moves a waiting token to another doctor of the same department with a reason; the patient gets a new token at the end of that doctor's queue; the encounter's attending practitioner changes; `opd.visit.transferred.v1` is published.
5. **Left without being seen** closes a waiting visit with that status; the encounter is cancelled; billing is informed by `opd.visit.cancelled.v1`.

**C. Vitals (nurse)**
1. Nurse opens the visit from the queue and enters vitals. BMI is computed from height and weight.
2. Values outside the reject limits are refused with the limit shown; values outside the normal range are flagged amber or red and need a tick "value confirmed" when red.
3. Save sets the visit to `VITALS_DONE` (unless already in consultation) and publishes `opd.vitals.recorded.v1`. A later correction stores a new vitals row; the previous row stays in history.

**D. Consultation and prescription (doctor)**
1. Doctor opens the worklist (own visits for today at the current facility), presses **Call next** or opens a visit; the visit becomes `IN_CONSULT` and `consult_started_at` is stored.
2. The consultation screen shows the patient banner (PAT-S02) with token and visit type, the latest vitals with flags, and the last 5 visits' diagnoses and prescriptions for this patient.
3. Doctor writes complaints, history, examination, adds one or more diagnoses (search ICD-10 by code or words, or free text; marks one as primary; provisional or final), advice, follow-up after N days or on a date, and prescription lines. Drafts save automatically every 10 seconds and on leaving.
4. **Sign and complete** checks BR-OPD-03 (at least one diagnosis, provisional allowed, when `opd.require_diagnosis` is on) and that every prescription line is complete. On success the note and prescription are locked, the visit becomes `COMPLETED`, the encounter is finished, `opd.visit.completed.v1` and (when there are lines) `opd.prescription.issued.v1` are published, and the prescription PDF opens for printing.
5. After signing, the doctor can add an **addendum** (text, time-stamped, signed) but cannot change the note or prescription. A wrong prescription is withdrawn with a reason (published as `opd.prescription.withdrawn.v1`) and a new one issued in an addendum, while the pharmacy has not dispensed it.

**E. Verify a prescription**
1. The QR on the prescription opens the document service public verification page (CORE-014): "Genuine prescription issued by <facility> on <date> by Dr <name>, <council> registration <no>" and the medicine count, reached through an opaque verification reference. No patient details, medicines or diagnoses are shown; patient details only after sign-in (same rule as registration Q4).

### Errors
| Situation | Code | What the user sees |
|---|---|---|
| Patient already has an active visit with this doctor today | `OPD_VISIT_DUPLICATE` (409) | "Token 7 already open with this doctor today." with **Open it** and **Create anyway (reason)** |
| Patient merged or inactive | `PATIENT_NOT_ACTIVE` (409) | "This record is not active" with link to the surviving record |
| Doctor not active or not mapped to the department at this facility | `PRACTITIONER_NOT_AVAILABLE` (422) | "This doctor is not available in this department" |
| Another token already called or in consultation for the doctor | `OPD_QUEUE_BUSY` (409) | "Finish token 12 first" |
| Vital value outside the reject limit | `OPD_VITAL_OUT_OF_RANGE` (422) | Field error "Pulse must be between 20 and 300 /min" |
| Red-flag value not confirmed | `OPD_VITAL_CONFIRMATION_REQUIRED` (422) | Confirmation tick highlighted |
| Sign without diagnosis (setting on) | `OPD_DIAGNOSIS_REQUIRED` (422) | Diagnosis section highlighted |
| Incomplete prescription line | `OPD_PRESCRIPTION_INCOMPLETE` (422) | Line highlighted with missing fields |
| Change to a signed note | `OPD_CONSULTATION_SIGNED` (409) | "Signed. Add an addendum instead." |
| Withdraw a prescription already dispensed | `OPD_PRESCRIPTION_DISPENSED` (409) | "Already dispensed. Ask the pharmacy for a return." |
| Visit belongs to another doctor | `FORBIDDEN` (403) | Visit opens read only |
| Concurrent edit (stale version) | `CONCURRENT_UPDATE` (409) | "Changed by someone else. Reload to see the latest." |
| Encounter service unavailable at visit creation | `ENCOUNTER_SERVICE_UNAVAILABLE` (503) | "Visit not created. Try again." (no token allocated) |
| Document service unavailable at print | `DOCUMENT_SERVICE_UNAVAILABLE` (503) | "Printing is not available now. The visit is saved; print later." |

## 4. Field-level data

### 4.1 OPD visit (`opd_visit`, screen OPD-S01)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| visit_no | varchar | 30 | Y (system) | Unique per tenant | Next value of facility `OPD_VISIT` series | CORE-011 number series | e.g. `OP-2026-000451` |
| patient_id | uuid | - | Y | Patient active in the tenant | - | Patient selector (CORE-019) | UHID shown |
| facility_id | uuid | - | Y | User has a grant for it | Current facility | Shell facility switcher | - |
| department_id | uuid | - | Y | Active clinical department of the facility | Last used by this user | organisation service (CORE-006) | - |
| practitioner_id | uuid | - | Y | `DOCTOR`, `ACTIVE`, mapped to facility + department, valid today | - | practitioner registry (CORE-018, PRC-101 search) | NMC / state council registration shown |
| encounter_id | uuid | - | Y (system) | - | Created at save | encounter service (CORE-020) | - |
| visit_type | varchar | 12 | Y | `NEW`, `FOLLOW_UP`, `REVIEW`, `EMERGENCY` | `FOLLOW_UP` when eligible, else `NEW` | User | - |
| follow_up_of_visit_id | uuid | - | N | Completed visit, same patient and doctor, within window | Set by service when eligible | Service | - |
| free_follow_up | boolean | - | Y | True only when `follow_up_of_visit_id` is set | false | Service | - |
| payer_class | varchar | 12 | Y | `CASH` in Phase 1 (`INSURANCE`, `CORPORATE`, `SCHEME` refused) | `CASH` | User | - |
| priority_code | varchar | 20 | N | `SENIOR_CITIZEN`, `EMERGENCY`, `DIFFERENTLY_ABLED`, `PREGNANT`, `VIP` | none | User | Senior citizen: age >= 60 (checked from DOB) |
| priority_reason | varchar | 200 | Y if `VIP` or `EMERGENCY` | 5-200 characters | - | User | - |
| duplicate_reason | varchar | 200 | Y if overriding BR-OPD-01 | 5-200 characters | - | User | - |
| status | varchar | 24 | Y | `WAITING`, `VITALS_DONE`, `IN_CONSULT`, `COMPLETED`, `CANCELLED`, `LEFT_WITHOUT_SEEN` | `WAITING` | Service | - |
| visit_date | date | - | Y | Facility local date | Today | Service | Display DD-MM-YYYY |
| after_hours | boolean | - | Y | Created outside `opd.hours` of the facility | Computed | Service, for the billing surcharge (BR-OPD-02) | - |
| created_at, vitals_at, consult_started_at, completed_at, cancelled_at | timestamptz | - | Status dependent | Stored UTC | - | Service | Display DD-MM-YYYY HH:mm in facility time zone |
| cancel_reason | varchar | 200 | Y when cancelled or left | 5-200 characters | - | User | - |

### 4.2 Queue token (`opd_queue_token`, screen OPD-S05 token console)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| visit_id | uuid | - | Y | One live token per visit | - | Service | - |
| practitioner_id, facility_id, queue_date | uuid, uuid, date | - | Y | Queue key | From visit | Service | - |
| token_no | integer | 1-9999 | Y | Unique per queue key; starts at 1 each day; no reuse | Next number for the queue key | Service (row-locked counter `opd_queue_counter`) | - |
| priority_rank | smallint | - | Y | 0 normal, 1 priority | From visit priority | Service | - |
| status | varchar | 16 | Y | `WAITING`, `CALLED`, `SKIPPED`, `IN_CONSULT`, `DONE`, `TRANSFERRED`, `CLOSED` | `WAITING` | Service | - |
| skip_count | smallint | 0-2 | Y | Max 2 | 0 | Service | - |
| called_at, called_by | timestamptz, uuid | - | When called | - | - | Service | - |
| transferred_to_token_id | uuid | - | Y if `TRANSFERRED` | - | - | Service | - |
| transfer_reason | varchar | 200 | Y if transferred | 5-200 characters | - | User | - |

### 4.3 Vitals (`opd_vitals`, screen OPD-S03). Units are UCUM. Limits are proposals for clinical sign-off (open question Q5).
| Field | Type | Unit | Mandatory | Reject outside | Flag amber | Flag red | Default | Source |
|---|---|---|---|---|---|---|---|---|
| height | numeric(5,1) | cm | N | 30-250 | - | - | Last value within 1 year for adults | Nurse |
| weight | numeric(5,2) | kg | N | 0.5-350 | - | - | - | Nurse |
| bmi | numeric(4,1) | kg/m2 | System | - | < 18.5 or 25-29.9 | >= 30 | Computed when both present | Service (Asian cut-offs per Q5) |
| temperature | numeric(4,1) | Cel | N | 30.0-45.0 | 37.6-38.9 | >= 39.0 or < 35.0 | - | Nurse (entry in °F converted, stored °C) |
| pulse | smallint | /min | N | 20-300 | 101-120 or 50-59 | > 120 or < 50 | - | Nurse |
| systolic_bp | smallint | mm[Hg] | N (pair) | 50-300 | 140-179 | >= 180 or < 90 | - | Nurse |
| diastolic_bp | smallint | mm[Hg] | N (pair) | 20-200, less than systolic | 90-109 | >= 110 | - | Nurse |
| respiratory_rate | smallint | /min | N | 4-80 | 21-29 | >= 30 or < 10 | - | Nurse |
| spo2 | smallint | % | N | 50-100 | 92-94 | < 92 | - | Nurse |
| pain_score | smallint | 0-10 | N | 0-10 | 4-6 | 7-10 | - | Nurse |
| blood_glucose | numeric(5,1) | mg/dL | N | 10-1000 | 141-199 (random) | >= 200 or < 70 | - | Nurse |
| glucose_context | varchar(8) | - | Y if glucose | `FASTING`, `RANDOM`, `PP` | `RANDOM` | - | - | Nurse |
| red_confirmed | boolean | - | Y if any red | Must be true to save a red value | false | - | - | Nurse |
| recorded_at, recorded_by | timestamptz, uuid | - | Y | Not in future | now, current user | - | - | Service |
At least one vital must be entered to save. Paediatric limits (age < 12) are a separate table to be approved (Q5).

### 4.4 Consultation note (`opd_consultation`, screen OPD-S04 consultation)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| visit_id | uuid | - | Y | One note per visit | - | Service | - |
| chief_complaints | text | 1,000 | Y to sign | Trimmed, not blank | - | Doctor | - |
| history | text | 4,000 | N | - | - | Doctor | - |
| examination | text | 4,000 | N | - | - | Doctor | - |
| advice | text | 2,000 | N | - | - | Doctor | Printed in the facility language when a translation exists |
| follow_up_date | date | - | N | Today + 1 to today + 365 | - | Doctor (days or date) | Display DD-MM-YYYY |
| status | varchar | 8 | Y | `DRAFT`, `SIGNED` | `DRAFT` | Service | - |
| signed_at, signed_by_practitioner_id | timestamptz, uuid | - | Y when signed | Signer is the visit's doctor | - | Service | Printed: name, qualification, council and registration number |

### 4.5 Diagnosis (`opd_diagnosis`, 1 to 10 per note)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| icd10_code | varchar | 7 | N (code or text) | Exists in the ICD-10 list, 3 or 4 characters (`J06.9`) | - | ICD-10 search | WHO ICD-10 |
| diagnosis_text | varchar | 250 | Y | Filled from the code title when a code is picked; editable | Code title | Doctor | - |
| certainty | varchar | 12 | Y | `PROVISIONAL`, `FINAL` | `PROVISIONAL` | Doctor | - |
| is_primary | boolean | - | Y | Exactly one primary per note | First added | Doctor | - |

### 4.6 Prescription (`opd_prescription`, one per signed note; lines in `opd_prescription_item`, 1 to 30)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| prescription_no | varchar | 30 | Y (system, at sign) | Unique per tenant | Next value of facility `PRESCRIPTION` series | CORE-011 | e.g. `RX-2026-000812` |
| status | varchar | 12 | Y | `DRAFT`, `ISSUED`, `WITHDRAWN` | `DRAFT` | Service | - |
| medicine_id | uuid | - | N | Active medicine in the pharmacy master when that module is licensed | - | Pharmacy medicine search (feature 4); free text before | - |
| generic_name | varchar | 200 | Y | Not blank | From medicine master when picked | Doctor | NMC guidance: generic name prescribing (Q7) |
| brand_name | varchar | 200 | N | - | - | Doctor | - |
| strength | varchar | 50 | Y unless form is `OTHER` | e.g. `500 mg`, `250 mg/5 mL` | From master | Doctor | - |
| dosage_form | varchar | 12 | Y | `TABLET`, `CAPSULE`, `SYRUP`, `SUSPENSION`, `INJECTION`, `DROPS`, `OINTMENT`, `CREAM`, `INHALER`, `SACHET`, `OTHER` | From master | Doctor | - |
| dose | varchar | 30 | Y | e.g. `1 tab`, `5 mL` | `1` + form unit | Doctor | - |
| frequency_code | varchar | 12 | Y | `OD`, `BD`, `TDS`, `QID`, `HS`, `SOS`, `STAT`, `WEEKLY`, or pattern `n-n-n` / `n-n-n-n` (morning-afternoon-night, digits or ½) | `1-0-1` | Doctor | Indian `1-0-1` pattern printed with words in the facility language |
| route | varchar | 12 | Y | `ORAL`, `IV`, `IM`, `SC`, `TOPICAL`, `INHALATION`, `NASAL`, `EYE`, `EAR`, `PER_RECTAL`, `SUBLINGUAL`, `OTHER` | From form (`TABLET` → `ORAL`) | Doctor | - |
| duration_value | smallint | 1-365 | Y unless `SOS` or `STAT` | - | 5 | Doctor | - |
| duration_unit | varchar | 6 | Y with value | `DAYS`, `WEEKS`, `MONTHS` | `DAYS` | Doctor | - |
| quantity | numeric(7,2) | - | Y | > 0; computed for tablets and capsules from dose x frequency x duration, editable | Computed | Doctor | - |
| food_relation | varchar | 14 | N | `BEFORE_FOOD`, `AFTER_FOOD`, `WITH_FOOD`, `EMPTY_STOMACH`, `ANY` | `ANY` | Doctor | - |
| instructions | varchar | 200 | N | - | - | Doctor | Printed in the facility language when a translation exists |
| withdraw_reason | varchar | 200 | Y when withdrawn | 5-200 characters | - | Doctor | - |

### 4.7 Addendum (`opd_consultation_addendum`)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| text | text | 2,000 | Y | Not blank | - | Doctor | - |
| signed_at, signed_by_practitioner_id | timestamptz, uuid | - | Y | Signer is a doctor of the facility with `OPD.CONSULT.WRITE` | now | Service | DD-MM-YYYY HH:mm |

### 4.8 Printed documents (document service templates seeded for the platform tenant)
| Document | Size | Content | Rule |
|---|---|---|---|
| `OPD_TOKEN_SLIP` | 80 mm thermal or A7 | Facility, token number (large), doctor, room, date and time, UHID, patient first name | No mobile, no diagnosis |
| `OPD_PRESCRIPTION` | A5 portrait | Facility header and logo, doctor name, qualification, council and registration no, patient banner fields (name, UHID, age/sex, masked mobile), visit no, date, vitals summary, diagnoses (primary first), Rx lines (generic name in capitals, brand in brackets, strength, form, dose, frequency in pattern and words, duration, quantity, instructions), advice, follow-up date, signature block, verification QR | Reprint carries `REPRINT n` and needs a reason (`LOST`, `DAMAGED`, `OTHER`) |

## 5. Screens
Layout follows the approved theme and component kit (WEB-024, WEB-026), the app shell (WEB-027) and the approved patient designs for the banner and selector (docs/design/screens/12-patients.html, 12b, 12c). OPD screens have no approved mock-up yet: story OPD-102 starts with design mock-ups in `docs/design/screens/13-opd-*.html` that the owner approves by merging before the screens are built (same rule as WEB-007).

| Screen | Layout | Actions | Permission |
|---|---|---|---|
| OPD-S01 Create OPD visit (drawer, opened from the OPD menu, Ctrl+Shift+V, or from the registration success panel) | Patient selector or banner on top; department, doctor (with "n waiting"), visit type, priority; save bar at bottom | Save (Enter), Save and print token slip, Cancel | `OPD.VISIT.CREATE` |
| OPD-S05 Token console (page) | Doctor picker and date at top; left column queue list (token, name, age/sex, visit type, priority badge, status, waiting minutes, vitals flag); right panel current token with large number | Call next (F2), Skip, Recall, Transfer, Left without being seen, Open vitals | `OPD.QUEUE.MANAGE` |
| OPD-S03 Vitals (drawer from the console or worklist) | Patient banner; two-column grid of vitals with unit and normal range hint; flags shown beside the field; history table of previous entries for this visit | Save (Ctrl+S), Cancel | `OPD.VITALS.RECORD` |
| OPD-S02 Doctor worklist (page, the doctor's home when the user is a linked doctor) | Tabs Waiting / Vitals done / In consultation / Completed with counts; rows show token, patient, age/sex, visit type, waiting time, red flag; refreshed live | Call next (F2), Open | `OPD.CONSULT.WRITE` |
| OPD-S04 Consultation (page) | Patient banner with token and visit type; left: vitals card and previous visits; centre: complaints, history, examination, diagnoses, advice, follow-up; right: prescription lines table with add-line row and medicine search; sticky footer with draft-saved time | Save draft (auto), Sign and complete (Ctrl+Enter), Print prescription, Add addendum, Withdraw prescription | `OPD.CONSULT.WRITE`; print `OPD.PRESCRIPTION.PRINT`; others read only with `OPD.VISIT.VIEW` |
| OPD visit list (page) | Filter by date, doctor, department, status; columns visit no, token, patient, doctor, status, times | Open (read only), Cancel visit (with reason), Reprint prescription | `OPD.VISIT.VIEW`; cancel `OPD.VISIT.CANCEL`; reprint `OPD.PRESCRIPTION.PRINT` |
| PAT-S01 Registration success panel (change) | Adds **Create OPD visit** button next to the print buttons | Opens OPD-S01 with the patient filled | `OPD.VISIT.CREATE` |

## 6. Acceptance criteria
| ID | Given / When / Then |
|---|---|
| AC-OPD-01 | Given Dr A at facility F has tokens 1-13 today, when front office creates a visit for patient P with Dr A, then the visit gets token 14, status `WAITING`, an OP encounter exists for P with attending Dr A, and `opd.visit.started.v1` is published once with visit type, payer class, after-hours flag and free follow-up flag. |
| AC-OPD-02 | Given P has an active visit with Dr A today, when another visit with Dr A is created without a reason, then it is refused with `OPD_VISIT_DUPLICATE`; with a reason it is created and the reason is stored. |
| AC-OPD-03 | Given two front-office users create visits for Dr A at the same moment, when both save, then they get consecutive different token numbers and no number is skipped (concurrency test with 20 parallel requests). |
| AC-OPD-04 | Given a completed visit of P with Dr A 5 days ago and a window of 7 days, when a new visit is created, then visit type defaults to `FOLLOW_UP` and `free_follow_up` is true; with the last visit 8 days ago, it defaults to `NEW` and `free_follow_up` is false. |
| AC-OPD-05 | Given tokens 3 (normal) and 4 (priority `SENIOR_CITIZEN`, patient aged 67) waiting, when Call next is pressed, then token 4 is called first; a `SENIOR_CITIZEN` priority for a patient aged 45 is refused. |
| AC-OPD-06 | Given token 5 is `CALLED`, when Call next is pressed again before it is finished or skipped, then the request is refused with `OPD_QUEUE_BUSY`. |
| AC-OPD-07 | Given token 5 is called and skipped, when tokens 6, 7 and 8 have been called, then token 5 is next; after a second skip it shows `SKIPPED` and is only called by Recall. |
| AC-OPD-08 | Given a waiting token with Dr A, when it is transferred to Dr B of the same department with a reason, then it gets the next token of Dr B, the encounter's attending practitioner is Dr B, and `opd.visit.transferred.v1` is published; transfer to a doctor of another department is refused. |
| AC-OPD-09 | Given the nurse enters pulse 310, when saving, then `OPD_VITAL_OUT_OF_RANGE` is returned naming the 20-300 limit. |
| AC-OPD-10 | Given the nurse enters BP 190/110 and ticks "value confirmed", when saving, then the visit is `VITALS_DONE`, the doctor worklist shows a red BP flag within 5 seconds without reload, and BMI is computed when height and weight are present. Without the tick the save is refused with `OPD_VITAL_CONFIRMATION_REQUIRED`. |
| AC-OPD-11 | Given vitals were saved and later corrected, when the history is opened, then both rows show with time and user and the worklist uses the latest. |
| AC-OPD-12 | Given a signed-in doctor linked to practitioner Dr A, when the worklist opens, then only Dr A's visits for today at the current facility are listed; opening Dr B's visit is read only and a write call returns 403. |
| AC-OPD-13 | Given `opd.require_diagnosis` is on, when the doctor signs a note with no diagnosis, then `OPD_DIAGNOSIS_REQUIRED` is returned; with one provisional free-text diagnosis, signing succeeds. |
| AC-OPD-14 | Given ICD-10 search, when the doctor types `J06` or `upper respiratory`, then `J06.9 Acute upper respiratory infection, unspecified` is in the first 10 results within 300 ms (p95, 12,000 codes). |
| AC-OPD-15 | Given a prescription line PARACETAMOL 500 mg tablet, 1 tab, `1-0-1`, 5 days, when the line is added, then quantity defaults to 10; a line without frequency blocks signing with `OPD_PRESCRIPTION_INCOMPLETE`. |
| AC-OPD-16 | Given a complete note with 2 prescription lines, when Sign and complete is pressed, then the visit is `COMPLETED`, the encounter is `FINISHED`, the prescription has a number from the `PRESCRIPTION` series, `opd.visit.completed.v1` and `opd.prescription.issued.v1` (with 2 lines) are published, and an A5 PDF opens showing the doctor's council and registration number and a QR. |
| AC-OPD-17 | Given a signed note, when anyone tries to change it, then `OPD_CONSULTATION_SIGNED` is returned; an addendum is saved with time and signer and shows below the note and on reprints. |
| AC-OPD-18 | Given an issued prescription not yet dispensed, when the doctor withdraws it with a reason, then its status is `WITHDRAWN` and `opd.prescription.withdrawn.v1` is published; once the pharmacy has reported dispensing, withdrawal returns `OPD_PRESCRIPTION_DISPENSED`. |
| AC-OPD-19 | Given a printed prescription, when its QR is scanned, then the public page, reached through an opaque verification reference, shows genuine, facility, date, doctor name and registration number and the number of medicines, and no patient details, medicine names or diagnoses. |
| AC-OPD-20 | Given a visit of tenant A, when a user of tenant B requests it, its queue or its prescription, then the response is 404 (cross-tenant test on every endpoint). |
| AC-OPD-21 | Given a waiting visit, when front office marks it left without being seen with a reason, then the visit is `LEFT_WITHOUT_SEEN`, the token is `CLOSED`, the encounter is `CANCELLED` and `opd.visit.cancelled.v1` is published. |
| AC-OPD-22 | Given visits with created, called, consultation start and completion times, when the visit list is exported, then waiting minutes (created to consultation start) and consultation minutes (start to completion) are present for each visit. |
| AC-OPD-23 | Given the document service is down, when the doctor signs, then the visit is completed and the screen says to print later; Print prescription works once the service is back. |

## 7. Technical evaluation and architecture
- **Services touched**
  - New OPD service in a new repository `arkaa-opd` generated from `arkaa-module-template` (ADR-026, TPL-002), schema `opd_service`, own owner and app roles.
  - Encounter (CORE-020, `arkaa-platform/services/encounter`): create OP encounter, change attending practitioner, finish, cancel. OPD calls it through the encounter `-api` client.
  - Practitioner registry (CORE-018): doctor search by facility and department and the user link, added by PRC-101.
  - Patient (CORE-019): patient lookup through its `-api`; banner and selector from WEB-007 / PAT-102.
  - Configuration (CORE-009, CORE-011): settings `opd.followup_window_days` (7), `opd.require_diagnosis` (true), `opd.hours` (08:00-20:00), `opd.skip_requeue_after` (3); number series `OPD_VISIT` and `PRESCRIPTION` per facility per year.
  - Document (CORE-014) and file (CORE-013): token slip and prescription templates, rendering, QR verification.
  - Organisation (CORE-006): departments and room labels.
  - Audit (CORE-012): reads of signed notes and every reprint are access-audited.
- **New tables (migration folder `db/migration/opd_service/`)**: `opd_visit`, `opd_queue_counter` (tenant_id, facility_id, practitioner_id, queue_date, last_token_no; updated with `SELECT ... FOR UPDATE` in the visit transaction), `opd_queue_token`, `opd_vitals`, `opd_consultation`, `opd_diagnosis`, `opd_consultation_addendum`, `opd_prescription`, `opd_prescription_item`, `opd_printed_document`, and the reference table `icd10_code` (code, title, chapter, is_billable; platform tenant rows only, loaded by a versioned seed). Every business table carries `id uuid v7`, `tenant_id`, `facility_id`, the audit columns, `version`, soft delete and RLS policy `rls_<table>__tenant_isolation`; no foreign keys to other schemas (patient, practitioner, encounter ids stored as ids). Indexes: `(tenant_id, facility_id, practitioner_id, visit_date, status)` for the worklist, `(tenant_id, patient_id, created_at DESC)` for history, trigram index on `icd10_code.title`. Signed notes and prescriptions are protected by a trigger that refuses updates once `status = SIGNED` / `ISSUED` (except status to `WITHDRAWN`).
- **API (contract first in `arkaa-opd/contracts/openapi.yaml`, `/api/v1/<resource>` per backend standard; writes take `Idempotency-Key`, updates take `If-Match` with the version)**
  - `POST /api/v1/opd-visits` → `201 {id, visitNo, tokenNo, encounterId}`; `GET /api/v1/opd-visits?facilityId&practitionerId&date&status&cursor`; `GET /api/v1/opd-visits/{id}`.
  - `POST /api/v1/opd-visits/{id}/cancel` `{status: CANCELLED|LEFT_WITHOUT_SEEN, reason}`; `POST /api/v1/opd-visits/{id}/transfer` `{practitionerId, reason}`.
  - `POST /api/v1/opd-queues/{practitionerId}/call-next?date`; `POST /api/v1/opd-visits/{id}/token/skip`; `POST /api/v1/opd-visits/{id}/token/recall`; `GET /api/v1/opd-queues/{practitionerId}?date`; `GET /api/v1/opd-queues/stream?practitionerId` (SSE, tenant and permission filtered).
  - `POST /api/v1/opd-visits/{id}/vitals`; `GET /api/v1/opd-visits/{id}/vitals`.
  - `PUT /api/v1/opd-visits/{id}/consultation` (draft with diagnoses and prescription lines); `POST /api/v1/opd-visits/{id}/consultation/sign`; `POST /api/v1/opd-visits/{id}/consultation/addenda`.
  - `POST /api/v1/opd-prescriptions/{id}/withdraw` `{reason}`; `POST /api/v1/opd-visits/{id}/documents` `{documentType, reasonCode?, reasonText?}` → `{documentId, downloadUrl}`.
  - `GET /api/v1/icd10-codes?q&limit` ; `GET /api/v1/patients/{patientId}/opd-history?limit=5`.
  - PRC-101 adds to the practitioner API: `GET /api/v1/practitioners?facilityId&departmentId&type&status&cursor` and `GET /api/v1/practitioners/me`, plus `user_id` on the practitioner (set by an administrator).
- **Events (AsyncAPI in `arkaa-opd/contracts/asyncapi.yaml`, published through the transactional outbox)**: `opd.visit.started.v1` `{visitId, visitNo, encounterId, patientId, facilityId, departmentId, practitionerId, visitType, payerClass, afterHours, freeFollowUp, createdAt}`; `opd.visit.transferred.v1`; `opd.visit.cancelled.v1` `{visitId, status, reason}`; `opd.vitals.recorded.v1` `{visitId, flags[]}`; `opd.visit.completed.v1` `{visitId, encounterId, primaryDiagnosisCode, completedAt}`; `opd.prescription.issued.v1` `{prescriptionId, prescriptionNo, visitId, patientId, practitionerId, facilityId, items[{lineId, medicineId?, genericName, brandName?, strength, dosageForm, dose, frequencyCode, route, durationValue, durationUnit, quantity}]}`; `opd.prescription.withdrawn.v1`. Consumes `phr.dispensation.completed.v1` (feature 4) to mark lines dispensed; the consumer is idempotent through the inbox table.
- **Reuse of Phase 0**: number series (visit and prescription numbers), settings, encounter, practitioner registry, document rendering and QR verification, file storage, audit, outbox and relay, RLS base, gateway routing, web shell, component kit, patient banner and selector. No new platform service; only the practitioner additions in PRC-101.
- **Risks**: token numbering under concurrency (row lock on the counter, tested with parallel requests); queue screens on slow hospital networks (SSE with a 15-second polling fallback); doctors resisting typing (keyboard-first form, last prescription copy button, favourites later); ICD-10 licence terms for commercial redistribution (open question Q3); clinical limits wrongly set (clinician sign-off before build, values held in settings, not code); encounter service down blocks visit creation (clear retry message; no token is allocated without an encounter).
- **Alternatives considered**: putting OPD inside the patient service (rejected: ADR-026 keeps business modules in their own repositories and lets OPD be licensed separately); building appointments first (rejected for Phase 1: walk-in tokens cover the first journey with far less work); storing the prescription as a generic service order in CORE-020 (rejected for Phase 1: medication needs dose, frequency and duration fields the generic order item lacks; the prescription event carries them to the pharmacy; a later medication-order contract can wrap it); browser-printed prescriptions (rejected: no verifiable QR, inconsistent layout).

## 8. Stories
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| PRC-101 | Practitioner search by facility and department, and link to a sign-in user | arkaa-platform | S | squad:beta | CORE-018 |
| OPD-101 | OPD service: visits, token queue, vitals, consultation, prescription and documents | arkaa-opd (new) | L | squad:beta | CORE-019, CORE-020, PRC-101, repository created (Q1) |
| OPD-102 | Front office and nurse screens: create visit, token console, vitals (with design mock-ups for approval first) | arkaa-web | M | squad:alpha | OPD-101, PAT-102 |
| OPD-103 | Doctor screens: worklist, consultation, prescription, addendum and print | arkaa-web | M | squad:alpha | OPD-101, OPD-102 |

Why four: OPD needs one small change in the platform (doctor search and user link) that cannot sit in the new repository; one service story (large but one data model, split would only add hand-offs); two screen stories because the front-desk and doctor screens are each medium sized, used by different roles and can be reviewed separately.

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | Create a new repository `arkaa-opd` from the module template (ADR-026) for the OPD service? | Yes, create it when this specification is approved. |
| Q2 | Is appointment booking needed in Phase 1, or walk-in tokens only? | Walk-in tokens only; booking, schedules and display board in Phase 2. |
| Q3 | Diagnosis coding: ship the WHO ICD-10 list (about 12,000 codes) as a reference table? WHO licence terms for including ICD-10 in commercial software must be checked. | Yes, with free-text fallback and provisional diagnosis allowed (BR-OPD-03); owner confirms the WHO licence (or the Indian adaptation used by government programmes) before the seed is shipped. |
| Q4 | Free follow-up window (BR-APT-02): 7 days with the same doctor, set per facility? Counted from the last completed visit or the last paid visit? | 7 days, setting `opd.followup_window_days`, counted from the last completed paid (non-free) visit with the same doctor, so free follow-ups do not chain. |
| Q5 | Vitals reject limits, amber and red flags (table 4.3), BMI cut-offs and a paediatric table: who approves them? | The proposed adult table, with Asian BMI cut-offs (overweight from 23, obese from 25) if the medical director prefers them; the medical director signs off adult and paediatric tables before OPD-101 starts. |
| Q6 | Prescription signature: printed name and council registration only, or a digital signature? | Printed name, qualification, council and registration number from the practitioner registry plus a wet signature space; digital signature in a later phase. |
| Q7 | Generic names: make the generic name mandatory and the brand optional on every line, in line with the National Medical Commission guidance on generic prescribing? | Yes: generic name mandatory and printed in capitals first; brand optional in brackets. |
| Q8 | Priority categories and who may use VIP: is the list Senior citizen (60+), Emergency, Differently abled, Pregnant, VIP acceptable, and is VIP restricted to a role? | Yes; VIP priority only for users with `OPD.QUEUE.VIP`; every priority is audited and reported. |
| Q9 | Should doctors see the last 5 visits of the patient across all doctors of the facility, or only their own? | All doctors of the same facility, read only, access-audited; across facilities only for doctors with a grant to both. |
| Q10 | When a waiting patient is transferred to another doctor whose fee differs, who settles the difference? | Billing (feature 3) re-prices on `opd.visit.transferred.v1`: extra amount billed, excess refunded through the normal refund approval. |

### Decisions (owner-delegated, conservative, 24 Dec 2026; for the owner's later review)
- Q1: the `arkaa-opd` repository is needed; creating it is an owner action. OPD-101 stays blocked until it exists.
- Q2: walk-in tokens only in Phase 1.
- Q3: free-text and provisional diagnosis only until the owner confirms the ICD-10 licence; no ICD-10 seed ships before that.
- Q4: 7 days (`opd.followup_window_days`), counted from the last completed paid visit with the same doctor.
- Q5: OPD-101 records vitals with the proposed adult table, shows no amber or red flag, and shows a visible note next to the vitals that reference ranges are not yet confirmed, so a missing flag is never read as a normal value; no paediatric limits until the medical director signs the tables off.
- Q6: printed name, qualification, council and registration number with a wet-signature space; no digital signature.
- Q7: generic name mandatory and printed first in capitals; brand optional.
- Q8: the listed priority categories; VIP priority only with `OPD.QUEUE.VIP`; every priority audited.
- Q9: a doctor sees a patient's earlier visits (read-only, access-audited) only while that doctor has an open visit or consultation with the patient at the facility, or through audited emergency access with a reason; facility membership alone is not enough, and other facilities need a grant to both.
- Q10: billing re-prices on transfer; any refund goes through the normal refund approval.
