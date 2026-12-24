# Phase 1 feature 4 - Pharmacy dispensing

Status: complete; open questions decided under owner delegation (24 Dec 2026, section 9) for the owner's later review.

## 1. Problem statement
- **Who:** pharmacists at the hospital pharmacy counter, the pharmacist-in-charge who answers to the drug inspector, doctors whose prescriptions are dispensed, patients and walk-in buyers.
- **What hurts today:** prescriptions are re-typed from paper and misread; expired or near-expiry batches are sold while older stock lies on the shelf; stock on the screen does not match the shelf; GST on medicines is worked out by hand from MRP; the Schedule H1 register is written by hand and is incomplete at inspection.
- **Outcome wanted:** the doctor's signed prescription appears at the counter as a list; the system offers the earliest-expiry batch that is not expired; the bill carries HSN, batch, expiry and the GST inside the MRP; stock falls on dispense and returns put it back; the H1 register fills itself; stock never goes negative.

## 2. Scope
**In scope (Phase 1)**
- Pharmacy outlet per facility with drug licence numbers (retail sale licences) and validity; sales blocked at an outlet whose licence has expired (BR-PHR-07).
- Medicine master: generic name, brand, manufacturer, form, strength, pack size and dispensing unit, HSN, tax category (GST rate), schedule (H, H1, X, G or none), NDPS flag, cold-chain flag, returnable flag. The same master feeds the doctor's medicine search in OPD (feature 2).
- Stock per outlet by batch, expiry and MRP; opening stock import from a spreadsheet; manual stock adjustment with approval (Q3).
- Dispensing against a signed OPD prescription (`opd.prescription.issued.v1`), full or partial, with substitution only by the same generic, strength and form (with reason).
- Counter sale to a walk-in buyer (name and mobile) or a registered patient without a prescription in the system; Schedule H and H1 items need the prescriber's name and registration number recorded (Q5).
- Earliest-expiry-first batch selection (FEFO) with override and reason; expired batches blocked; near-expiry warning.
- Pharmacy bill through billing (feature 3): MRP inclusive of GST, tax back-calculated; payment collected at the pharmacy counter.
- Sales return within the return window, same batch, with credit note and refund through billing (BR-PHR-06).
- Schedule H1 register entries written automatically and printable (BR-PHR-01).

**Out of scope (later phases)**
- Purchase orders, goods receipt from suppliers, supplier returns, inter-store transfers, reorder alerts (INV module).
- IP indents and ward issues, discharge medicines, IP returns.
- Schedule X and NDPS dispensing (items with these flags cannot be sold in Phase 1).
- Generic substitution rules beyond same generic, strength and form; drug interaction and allergy checks.
- Cold-chain temperature logs (cold-chain items are flagged and not returnable only).
- Loyalty, credit sales, home delivery, online orders.

## 3. Description and user roles
| Role | Permissions | Can do |
|---|---|---|
| Pharmacist | `PHM.DISPENSE.CREATE`, `PHM.STOCK.VIEW`, `PHM.MEDICINE.VIEW`, `PHM.RETURN.REQUEST`, plus billing `BILL.INVOICE.CREATE` (pharmacy source), `BILL.RECEIPT.CREATE`, `BILL.SESSION.OPERATE` | Dispense prescriptions and counter sales, bill and collect, request returns |
| Pharmacist-in-charge | All pharmacist permissions plus `PHM.MEDICINE.MANAGE`, `PHM.STOCK.IMPORT`, `PHM.STOCK.ADJUST.APPROVE`, `PHM.RETURN.APPROVE`, `PHM.FEFO.OVERRIDE`, `PHM.REGISTER.PRINT`, `PHM.OUTLET.MANAGE` | Keep the medicine master and outlet, load opening stock, approve adjustments and returns, print the H1 register |
| Store keeper | `PHM.STOCK.VIEW`, `PHM.STOCK.ADJUST.REQUEST` | See stock, request adjustments (breakage, count difference) |
| Doctor | `PHM.MEDICINE.VIEW` | Search medicines while prescribing; see dispensed status on own prescriptions |

Only a practitioner of type `PHARMACIST` with status `ACTIVE` in the practitioner registry (CORE-018), mapped to the facility and linked to the signed-in user (PRC-101), can complete a dispensation; the pharmacist's name and State Pharmacy Council registration are printed on the bill.

### Main flows
**A. Set-up (pharmacist-in-charge)**
1. Create the outlet for the facility: name, drug licence numbers (form 20 and 21, or 20B and 21B), licence valid-to date, pharmacist-in-charge.
2. Create medicines one by one or import the master from a spreadsheet (same import pattern as opening stock).
3. **Opening stock import**: download the template, fill one row per batch (medicine code, batch, expiry MM/YYYY, MRP per pack, quantity in packs and loose units, purchase rate optional), upload through the file service. The service validates every row and shows a report (row, field, error). The import is all-or-nothing: with any error nothing is loaded. On success each row becomes a batch with an `OPENING` ledger entry.
4. **Stock adjustment**: store keeper or pharmacist requests an increase or decrease for a batch with a reason (`COUNT_DIFFERENCE`, `BREAKAGE`, `EXPIRED_WRITE_OFF`, `OTHER`); the pharmacist-in-charge approves (not their own request); stock changes only on approval.

**B. Dispense a prescription (pharmacist)**
1. The counter's "Prescriptions" list shows issued prescriptions of the facility for today and the last `phm.prescription_validity_days` days that are not fully dispensed, newest first; search by UHID, mobile, prescription number or by scanning the prescription QR.
2. Opening a prescription creates a dispensation `DRAFT` with the patient banner and one line per prescription item: generic name, strength, form, prescribed quantity, already dispensed quantity.
3. For each line the system proposes the medicine (the doctor's pick or the medicines with the same generic, strength and form) and batches in FEFO order: earliest expiry first, expired batches never shown, batches expiring within `phm.near_expiry_days` (90) marked amber. The pharmacist may lower the quantity (partial), choose another medicine of the same generic, strength and form (substitution reason required) or another batch (FEFO override, reason required, permission `PHM.FEFO.OVERRIDE` or the in-charge's approval on the spot).
4. **Confirm** reserves the stock of the chosen batches (BR-PHR-03: refused if not enough unreserved stock) and moves the dispensation to `READY`.
5. **Bill** sends the lines to billing (`POST /api/v1/invoices`, source `PHARMACY`, MRP-inclusive prices, HSN and tax category, batch and expiry); billing returns the finalised invoice (feature 3, flow G). The dispensation becomes `BILLED`. If billing is unavailable, the dispensation stays `READY` and nothing is deducted.
6. **Collect** opens the billing collect drawer (BILL-S01) at the counter.
7. **Hand over** is enabled when the invoice is paid (setting `phm.require_payment_before_handover`, default on). It moves reserved stock to issued (`DISPENSE` ledger entries), writes H1 register entries for H1 items, sets the dispensation `DISPENSED`, updates the prescription line quantities and publishes `phr.dispensation.completed.v1`; OPD marks the prescription lines dispensed (feature 2).
8. A `READY` dispensation not billed by the end of the day is cancelled automatically and its reservation released.

**C. Counter sale (pharmacist)**
1. **New counter sale**: pick a registered patient (selector PAT-S09) or enter a walk-in name and mobile.
2. Add medicines by name, generic or barcode; batches proposed by FEFO as in flow B.
3. For a Schedule H or H1 item the screen asks for the prescriber's name, registration number and the prescription date, and optionally a scan of the paper prescription (file service). Without them the line cannot be confirmed (BR-PHR-01).
4. Schedule X and NDPS items cannot be added in Phase 1.
5. Confirm, Bill, Collect and Hand over as in flow B steps 4-7.

**D. Sales return (pharmacist, approved by the pharmacist-in-charge)**
1. Find the dispensation by bill number, UHID or mobile; only dispensations within `phm.return_days` (7) are returnable.
2. Choose lines and quantities to return; only the same batch, at most the quantity sold less earlier returns; items flagged H1, cold-chain or not returnable are refused (Q4). Reason required.
3. The pharmacist-in-charge approves (not their own request). The service puts the quantity back on the batch (`RETURN` ledger entry; a batch now expired goes to `EXPIRED_WRITE_OFF` instead), asks billing for a credit note for the returned lines and a refund request in the original mode (feature 3, flow E), and publishes `phr.return.accepted.v1`.

**E. Registers and stock view**
1. **Stock view**: per outlet, medicine, batch, expiry, MRP, on hand, reserved, available; filters for near expiry and expired; export.
2. **Schedule H1 register**: per outlet and date range: date, patient name (or walk-in name), prescriber name and registration number, medicine and batch, quantity, bill number, pharmacist. Entries are written only by the system and cannot be edited; print or export for the drug inspector; kept at least 3 years.
3. **Stock ledger**: every movement of a batch with type, quantity, reference and user.

### Errors
| Situation | Code | What the user sees |
|---|---|---|
| Outlet licence expired | `PHM_LICENCE_EXPIRED` (409) | "Drug licence of this outlet expired on 31-12-2026. Sales are blocked." |
| Not enough stock on the chosen batches | `PHM_STOCK_INSUFFICIENT` (409) | "Only 8 available in batch B123" with the next batch offered |
| Batch expired (including one that expired since the draft was opened) | `PHM_BATCH_EXPIRED` (422) | Line in red: "Batch expired on 30-11-2026" |
| Non-FEFO batch without reason or permission | `PHM_FEFO_OVERRIDE_REQUIRED` (422) | Reason field and approval highlighted |
| Substitute with a different generic, strength or form | `PHM_SUBSTITUTION_NOT_ALLOWED` (422) | "Only the same generic, strength and form can replace this item" |
| Schedule H/H1 counter line without prescriber details | `PHM_PRESCRIPTION_REQUIRED` (422) | Prescriber fields highlighted |
| Schedule X or NDPS item | `PHM_ITEM_NOT_SALEABLE` (422) | "This item cannot be sold from this counter" |
| Quantity above the prescribed remainder | `PHM_QTY_EXCEEDS_PRESCRIPTION` (422) | "Prescribed 10, already given 6, at most 4" |
| Prescription withdrawn by the doctor or past validity | `PHM_PRESCRIPTION_NOT_VALID` (409) | "Prescription withdrawn on 23-12-2026" / "Prescription older than 30 days" |
| Return outside the window or not returnable | `PHM_RETURN_NOT_ALLOWED` (422) | Reason shown per line |
| Hand over before payment (setting on) | `PHM_PAYMENT_PENDING` (409) | "Collect Rs 245.00 first" |
| Billing unavailable at Bill | `BILLING_SERVICE_UNAVAILABLE` (503) | "Bill not created. Stock is still reserved; try again." |
| Import file with errors | `PHM_IMPORT_INVALID` (422) | Error report with row and field; nothing loaded |
| Concurrent edit or stock change | `CONCURRENT_UPDATE` (409) | "Stock changed. Reload to see the latest." |

## 4. Field-level data

### 4.1 Outlet (`phm_outlet`, screen PHM-S07)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| facility_id | uuid | - | Y | One active outlet per facility in Phase 1 | Current facility | Shell | - |
| name | varchar | 100 | Y | - | "Pharmacy" | In-charge | Printed on the bill |
| drug_licence_nos | varchar | 120 | Y | 1-4 numbers separated by commas | - | In-charge | Retail licences (forms 20/21 or 20B/21B) printed on every bill |
| licence_valid_to | date | - | Y | Today or later at creation | - | In-charge | DD-MM-YYYY; alert 30 days before (BR-PHR-07) |
| in_charge_practitioner_id | uuid | - | Y | `PHARMACIST`, `ACTIVE`, mapped to the facility | - | Practitioner registry | State Pharmacy Council registration printed |
| status | varchar | 8 | Y | `ACTIVE`, `INACTIVE` | `ACTIVE` | In-charge | - |

### 4.2 Medicine (`phm_medicine`, screen PHM-S01)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| code | varchar | 20 | Y | Unique per tenant | Next value of tenant `MEDICINE` series | CORE-011 | - |
| generic_name | varchar | 200 | Y | Upper case, not blank | - | In-charge | Matches the prescription generic name (feature 2 Q7) |
| brand_name | varchar | 200 | N | - | - | In-charge | - |
| manufacturer | varchar | 150 | N | - | - | In-charge | - |
| dosage_form | varchar | 12 | Y | Same list as the prescription (`TABLET`, `CAPSULE`, `SYRUP`, ...) | - | In-charge | - |
| strength | varchar | 50 | Y unless `OTHER` | e.g. `500 mg`, `250 mg/5 mL` | - | In-charge | - |
| dispensing_unit | varchar | 10 | Y | `TAB`, `CAP`, `BTL`, `TUBE`, `VIAL`, `AMP`, `SACHET`, `NOS` | From form | In-charge | GST unit quantity code printed |
| pack_size | integer | 1-1000 | Y | Units per pack (strip of 10 = 10; bottle = 1) | 1 | In-charge | - |
| loose_sale_allowed | boolean | - | Y | False for bottles, tubes | true for tablets and capsules | In-charge | - |
| hsn_code | varchar | 8 | Y | 4, 6 or 8 digits | `3004` | In-charge | HSN; 8 digits when the turnover rule needs it |
| tax_category_code | varchar | 30 | Y | Active billing tax category | `GST_5` | Billing (feature 3) | Rate confirmed by the tax adviser |
| schedule | varchar | 4 | Y | `NONE`, `G`, `H`, `H1`, `X` | `NONE` | In-charge | Drugs and Cosmetics Rules schedules |
| is_ndps | boolean | - | Y | - | false | In-charge | NDPS Act items not saleable in Phase 1 |
| cold_chain | boolean | - | Y | - | false | In-charge | Not returnable |
| returnable | boolean | - | Y | False when H1 or cold chain | true | In-charge | - |
| barcode | varchar | 30 | N | Unique per tenant when present | - | In-charge | GTIN / EAN-13 |
| status | varchar | 8 | Y | `ACTIVE`, `INACTIVE` | `ACTIVE` | In-charge | - |

### 4.3 Batch stock (`phm_stock_batch`) and ledger (`phm_stock_ledger`), screen PHM-S02
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| outlet_id, medicine_id | uuid | - | Y | Active | - | Import / adjustment | - |
| batch_no | varchar | 30 | Y | Unique per outlet + medicine; letters, digits, `-` and `/` | - | Import | As printed on the pack |
| expiry_date | date | - | Y | Entered MM/YYYY, stored as the last day of the month; future at import | - | Import | Displayed MM/YYYY |
| mfg_date | date | - | N | Before expiry | - | Import | MM/YYYY |
| mrp_per_pack | numeric(19,4) | - | Y | > 0 | - | Import | INR, inclusive of GST |
| unit_mrp | numeric(19,4) | - | Y (system) | mrp_per_pack / pack_size, kept at 4 decimals | Computed | Service | - |
| purchase_rate_per_pack | numeric(19,4) | - | N | <= MRP | - | Import | Not shown at the counter |
| quantity_on_hand | numeric(12,3) | - | Y | >= 0 (check constraint) | - | Service | In dispensing units |
| quantity_reserved | numeric(12,3) | - | Y | 0 <= reserved <= on hand | 0 | Service | - |
| ledger.movement_type | varchar | 20 | Y | `OPENING`, `ADJUST_IN`, `ADJUST_OUT`, `RESERVE`, `RELEASE`, `DISPENSE`, `RETURN`, `EXPIRED_WRITE_OFF` | - | Service | - |
| ledger.quantity, balance_after | numeric(12,3) | - | Y | Signed; balance never negative | - | Service | - |
| ledger.reference_type, reference_id | varchar(20), uuid | - | Y | Import, adjustment, dispensation or return | - | Service | - |

### 4.4 Opening stock import row (template `phm-opening-stock.xlsx`, screen PHM-S03)
| Column | Type | Mandatory | Validation |
|---|---|---|---|
| medicine_code | text | Y | Existing active medicine of the tenant |
| batch_no | text 30 | Y | As 4.3; not already present for the outlet |
| expiry | MM/YYYY | Y | Later than the current month |
| mrp_per_pack | number, 2 decimals | Y | > 0 |
| packs | integer | Y | >= 0 |
| loose_units | integer | N | 0 to pack_size - 1; only when loose sale is allowed |
| purchase_rate_per_pack | number | N | <= MRP |
At most 20,000 rows per file; the whole file is validated before anything is loaded.

### 4.5 Dispensation (`phm_dispensation`, screens PHM-S04, PHM-S05)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| dispensation_no | varchar | 30 | Y | Unique per tenant | Next value of facility `DISPENSATION` series | CORE-011 | e.g. `DS-2026-001245` |
| outlet_id | uuid | - | Y | Active, licence valid | Facility outlet | Service | - |
| source | varchar | 12 | Y | `PRESCRIPTION`, `COUNTER` | - | Pharmacist | - |
| prescription_id | uuid | - | Y for `PRESCRIPTION` | Issued, not withdrawn, within validity | - | OPD event copy (feature 2) | Prescription no printed |
| patient_id | uuid | - | Y for `PRESCRIPTION`; N for counter | Active patient | From prescription | Patient (CORE-019) | UHID printed |
| walk_in_name | varchar | 150 | Y for counter without patient | 2-150 characters | - | Pharmacist | - |
| walk_in_mobile | varchar | 13 | Y for counter without patient | `+91` and 10 digits starting 6-9 | - | Pharmacist | Printed masked |
| prescriber_name, prescriber_reg_no, prescription_date | varchar(150), varchar(30), date | - | Y for counter lines of schedule H/H1 | Date not in future, within validity | From prescription for `PRESCRIPTION` | Pharmacist | Medical council registration |
| prescription_scan_file_id | uuid | - | N | PDF or image, max 5 MB | - | File service (CORE-013) | - |
| status | varchar | 10 | Y | `DRAFT`, `READY`, `BILLED`, `DISPENSED`, `CANCELLED` | `DRAFT` | Service | - |
| invoice_id, invoice_no | uuid, varchar(16) | - | Y from `BILLED` | - | From billing | Billing (feature 3) | - |
| pharmacist_practitioner_id | uuid | - | Y at hand over | `PHARMACIST`, linked to the user | Current user's practitioner | Practitioner registry (PRC-101) | Name and council registration printed |
| dispensed_at | timestamptz | - | Y at hand over | - | now | Service | DD-MM-YYYY HH:mm |

### 4.6 Dispensation line (`phm_dispensation_line`) and batch allocation (`phm_dispensation_batch`)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| prescription_line_id | uuid | - | Y for prescription source | One dispensation line per prescription line per dispensation | - | OPD event | - |
| medicine_id | uuid | - | Y | Active, same generic + strength + form as prescribed | Doctor's pick or first match | Pharmacist | - |
| substitution_reason | varchar | 200 | Y if medicine differs from the doctor's pick | 5-200 characters | - | Pharmacist | - |
| quantity | numeric(12,3) | - | Y | > 0; whole packs when loose sale not allowed; <= prescribed remainder | Prescribed remainder | Pharmacist | - |
| batch.batch_id, quantity | uuid, numeric(12,3) | - | Y | Not expired; available stock; sum = line quantity | FEFO allocation | Service | - |
| batch.unit_mrp | numeric(19,4) | - | Y | Copied from the batch at confirm; selling price <= MRP (BR-PHR-05) | Batch MRP | Service | DPCO |
| fefo_override_reason | varchar | 200 | Y when a later-expiry batch is chosen over an earlier one | 5-200 characters | - | Pharmacist | - |
| line_amount | numeric(19,4) | - | Y | Sum of quantity x unit_mrp | Computed | Service | Tax back-calculated by billing |

### 4.7 Return (`phm_return`, `phm_return_line`), screen PHM-S06
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| return_no | varchar | 30 | Y | Unique per tenant | Next value of facility `PHARMACY_RETURN` series | CORE-011 | e.g. `PR-2026-000052` |
| dispensation_id | uuid | - | Y | `DISPENSED`, within `phm.return_days` | - | Pharmacist | - |
| line.dispensation_batch_id, quantity | uuid, numeric(12,3) | - | Y | <= sold less earlier returns; medicine returnable; whole strips when `phm.return_whole_strips_only` | - | Pharmacist | - |
| reason_code | varchar | 20 | Y | `NOT_NEEDED`, `DOCTOR_CHANGED`, `WRONG_ITEM`, `ADVERSE_REACTION`, `OTHER` | - | Pharmacist | - |
| status | varchar | 10 | Y | `REQUESTED`, `APPROVED`, `REJECTED` | `REQUESTED` | Service | - |
| approved_by | uuid | - | Y if approved | ≠ requester; `PHM.RETURN.APPROVE` | - | In-charge | - |
| credit_note_id, refund_id | uuid | - | Y after approval | - | From billing | Billing | - |

### 4.8 Schedule H1 register (`phm_h1_register`), screen PHM-S08
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| entry_date | date | - | Y | - | Hand-over date | Service | DD-MM-YYYY |
| patient_name | varchar | 150 | Y | - | Patient or walk-in name | Dispensation | - |
| prescriber_name, prescriber_reg_no | varchar(150), varchar(30) | - | Y | - | From prescription or counter entry | Dispensation | - |
| medicine_name, batch_no, quantity | varchar(200), varchar(30), numeric(12,3) | - | Y | - | From line | Dispensation | - |
| invoice_no, pharmacist_name | varchar(16), varchar(150) | - | Y | - | From dispensation | Service | - |
Rows are insert-only (trigger refuses update and delete); kept at least 3 years.

### 4.9 Printed documents
The pharmacy bill is the billing tax invoice template (feature 3, `BILL_TAX_INVOICE`) with the pharmacy block: outlet name, drug licence numbers, pharmacist name and registration, prescription number or prescriber details, and per line medicine, HSN, batch, expiry MM/YYYY, quantity, MRP, discount, taxable value, CGST and SGST. The H1 register prints on A4 landscape (`PHM_H1_REGISTER`).

## 5. Screens
Layout follows the approved theme and component kit (WEB-024, WEB-026), the app shell (WEB-027), the patient banner and selector (PAT-102, WEB-007) and the billing collect drawer (BILL-103). Pharmacy screens have no approved mock-up yet: story PHM-103 starts with mock-ups in `docs/design/screens/15-pharmacy-*.html` that the owner approves by merging before the screens are built.

| Screen | Layout | Actions | Permission |
|---|---|---|---|
| PHM-S01 Medicine master (Pharmacy > Masters) | List with search by generic, brand, code, barcode; filters schedule, form, status; edit drawer with 4.2 fields | New, Edit, Deactivate, Import | `PHM.MEDICINE.MANAGE`; view `PHM.MEDICINE.VIEW` |
| PHM-S02 Stock view | Medicine search; table of batches (batch, expiry, MRP, on hand, reserved, available) with amber near-expiry and red expired rows; ledger drawer per batch | Export, Request adjustment, Approve adjustment | `PHM.STOCK.VIEW`; adjust per permission |
| PHM-S03 Opening stock import | Steps: download template, upload, validation report, confirm load | Upload, Download error report, Load | `PHM.STOCK.IMPORT` |
| PHM-S04 Dispense counter (page, the pharmacist's home) | Left: prescriptions waiting (patient, doctor, time, items, partial badge) with search and QR scan; right: patient banner, lines with prescribed / remaining / medicine / batch (FEFO, expiry shown) / quantity / amount, totals; action bar | Confirm (Ctrl+Enter), Bill, Collect (F9), Hand over, Cancel | `PHM.DISPENSE.CREATE` |
| PHM-S05 Counter sale (tab on PHM-S04) | Patient selector or walk-in name and mobile; item search by name or barcode; prescriber block shown when an H/H1 item is added | As PHM-S04 | `PHM.DISPENSE.CREATE` |
| PHM-S06 Returns | Find by bill no, UHID or mobile; returnable lines with sold and returned quantities; approval panel for the in-charge | Request return, Approve, Reject | `PHM.RETURN.REQUEST`, `PHM.RETURN.APPROVE` |
| PHM-S07 Outlet | Outlet form with licence numbers, validity and in-charge; licence expiry banner 30 days before | Save | `PHM.OUTLET.MANAGE` |
| PHM-S08 H1 register | Date range; read-only table of 4.8 | Print, Export | `PHM.REGISTER.PRINT` |
| OPD-S04 Consultation (change) | Medicine search in prescription lines uses the medicine master with stock available badge | Search | `PHM.MEDICINE.VIEW` |

## 6. Acceptance criteria
| ID | Given / When / Then |
|---|---|
| AC-PHM-01 | Given a valid opening stock file of 500 rows, when it is loaded, then 500 batches exist with `OPENING` ledger entries; given one row with expiry in the past, then nothing is loaded and the report names that row and field. |
| AC-PHM-02 | Given a signed prescription for PARACETAMOL 500 mg tablet quantity 10, when the pharmacist opens it, then a draft line proposes batch A (expiry 03/2027) before batch B (expiry 09/2027) and does not show batch C (expired 11/2026). |
| AC-PHM-03 | Given the pharmacist picks batch B while batch A has stock, when confirming without a reason or permission, then `PHM_FEFO_OVERRIDE_REQUIRED` is returned; with a reason and permission it is accepted and the reason is stored. |
| AC-PHM-04 | Given 8 units available in total, when 10 are confirmed, then `PHM_STOCK_INSUFFICIENT` is returned and no stock is reserved; two pharmacists confirming the last 8 units at the same moment result in one success and one refusal (concurrency test). |
| AC-PHM-05 | Given a confirmed dispensation, when Bill is pressed, then billing returns one finalised tax invoice whose lines carry HSN 3004, batch and expiry, and a 5 % line with MRP total Rs 105.00 shows taxable Rs 100.00, CGST Rs 2.50 and SGST Rs 2.50; pressing Bill again returns the same invoice. |
| AC-PHM-06 | Given the billing service is down, when Bill is pressed, then `BILLING_SERVICE_UNAVAILABLE` is returned, the dispensation stays `READY` and stock is still reserved, not deducted. |
| AC-PHM-07 | Given a billed and paid dispensation, when Hand over is pressed, then on-hand stock falls by the quantity, the reservation is cleared, the dispensation is `DISPENSED`, `phr.dispensation.completed.v1` is published, and the OPD prescription shows the line as dispensed; with payment pending, `PHM_PAYMENT_PENDING` is returned. |
| AC-PHM-08 | Given a prescription for 10 tablets, when 6 are dispensed, then the prescription appears again in the waiting list as partial with 4 remaining; a second dispensation of 5 returns `PHM_QTY_EXCEEDS_PRESCRIPTION`. |
| AC-PHM-09 | Given the doctor withdrew the prescription, when the pharmacist opens it, then `PHM_PRESCRIPTION_NOT_VALID` is returned. |
| AC-PHM-10 | Given a counter sale with a Schedule H1 item, when confirming without prescriber name and registration number, then `PHM_PRESCRIPTION_REQUIRED` is returned; with them, after hand over, one H1 register row exists with patient, prescriber, medicine, batch, quantity, bill number and pharmacist, and the row cannot be updated or deleted. |
| AC-PHM-11 | Given a Schedule X or NDPS medicine, when it is added to any sale, then `PHM_ITEM_NOT_SALEABLE` is returned. |
| AC-PHM-12 | Given a batch whose expiry month ended yesterday and a draft holding it, when the draft is confirmed today, then `PHM_BATCH_EXPIRED` is returned. |
| AC-PHM-13 | Given the outlet licence expired yesterday, when any sale is confirmed, then `PHM_LICENCE_EXPIRED` is returned; 30 days before expiry the in-charge sees a warning banner. |
| AC-PHM-14 | Given a sale 3 days ago of 2 strips of a returnable item, when 1 strip is returned and approved by the in-charge, then on-hand stock rises by one strip on the same batch, billing issues a credit note for that line with CGST and SGST reversed, a refund request is raised in the original mode, and `phr.return.accepted.v1` is published; an H1 or cold-chain item or a sale 8 days ago returns `PHM_RETURN_NOT_ALLOWED`; the requester cannot approve their own return. |
| AC-PHM-15 | Given a strip of 10 with MRP Rs 35.00, when 3 tablets are sold loose, then the line amount is Rs 10.50 and the selling price per unit never exceeds unit MRP. |
| AC-PHM-16 | Given a medicine is created in the master, when a doctor searches it in the consultation screen, then it appears with an "in stock" badge when available stock at the facility outlet is above zero. |
| AC-PHM-17 | Given a READY dispensation not billed by midnight, when the day closes, then it is `CANCELLED` and its reservation released with `RELEASE` ledger entries. |
| AC-PHM-18 | Given pharmacy data of tenant A, when a user of tenant B requests it, then 404 is returned (cross-tenant test on every endpoint). |

## 7. Technical evaluation and architecture
- **Services touched**
  - New pharmacy service in a new repository `arkaa-pharmacy` generated from `arkaa-module-template` (ADR-026, TPL-002), schema `pharmacy_service`, own owner and app roles. It owns the medicine master in Phase 1; when a tenant-wide drug master (MDM) arrives later, the master moves there behind the same API.
  - Billing (feature 3): `POST /api/v1/invoices` (source `PHARMACY`), credit notes and refunds; collect drawer reused at the counter.
  - OPD (feature 2): consumes `opd.prescription.issued.v1` and `opd.prescription.withdrawn.v1` into a local prescription copy; OPD consumes `phr.dispensation.completed.v1`.
  - Practitioner registry (CORE-018, PRC-101): pharmacist link to the user, council registration for print.
  - Patient (CORE-019): patient lookup and banner.
  - Configuration (CORE-009, CORE-011): settings `phm.near_expiry_days` 90, `phm.return_days` 7, `phm.return_whole_strips_only` true, `phm.prescription_validity_days` 30, `phm.require_payment_before_handover` true; series `MEDICINE` (tenant), `DISPENSATION`, `PHARMACY_RETURN`, `STOCK_ADJUSTMENT` (facility).
  - File (CORE-013) for imports and prescription scans; workflow hub (CORE-017) for adjustment and return approvals in "My Tasks"; audit (CORE-012).
- **New tables (migration folder `db/migration/pharmacy_service/`)**: `phm_outlet`, `phm_medicine`, `phm_stock_batch`, `phm_stock_ledger`, `phm_stock_adjustment`, `phm_stock_import` (file id, status, error report id), `phm_prescription` and `phm_prescription_item` (local copy from the OPD event, with dispensed quantities), `phm_dispensation`, `phm_dispensation_line`, `phm_dispensation_batch`, `phm_return`, `phm_return_line`, `phm_h1_register`, plus `outbox_event` and `inbox_event`. All business tables carry `id uuid v7`, `tenant_id`, `facility_id`, the audit columns (`created_at`, `created_by`, `updated_at`, `updated_by`), the soft-delete columns `deleted_at timestamptz NULL` and `deleted_by uuid NULL` with `CONSTRAINT ck_<table>__deleted_consistency CHECK ((deleted_at IS NULL) = (deleted_by IS NULL))` (database standard 03 §4), `version`, and RLS policy `rls_<table>__tenant_isolation`; per-tenant unique keys are partial indexes `WHERE deleted_at IS NULL`. Ledger, register, dispensation and return rows are never deleted: they are insert-only or status-driven, and a trigger refuses `DELETE` and any update that sets `deleted_at` on them (the columns stay null). Check constraints: `quantity_on_hand >= 0`, `quantity_reserved BETWEEN 0 AND quantity_on_hand`. Stock changes lock the batch rows (`SELECT ... FOR UPDATE` in batch-id order to avoid deadlocks) in the same transaction as the ledger insert. Indexes: `(tenant_id, outlet_id, medicine_id, expiry_date)` for FEFO; trigram index on `generic_name` and `brand_name`; unique `(tenant_id, barcode)` where present.
- **API (contract first in `arkaa-pharmacy/contracts/openapi.yaml`, `/api/v1/<resource>`; writes take `Idempotency-Key`, updates `If-Match`)**
  - `GET|POST /api/v1/pharmacy-outlets`, `PUT /api/v1/pharmacy-outlets/{id}`.
  - `GET /api/v1/medicines?q&barcode&schedule&status&facilityId&cursor` (search used by OPD, with available stock when `facilityId` is given), `POST /api/v1/medicines`, `PUT /api/v1/medicines/{id}`, `POST /api/v1/medicines/imports`.
  - `GET /api/v1/stock-batches?outletId&medicineId&expiringWithinDays`, `GET /api/v1/stock-batches/{id}/ledger`; `POST /api/v1/stock-imports` `{outletId, fileId}` → validation report, `POST /api/v1/stock-imports/{id}/load`; `POST /api/v1/stock-adjustments`, `POST /api/v1/stock-adjustments/{id}/approve|reject`.
  - `GET /api/v1/pharmacy-prescriptions?facilityId&status&q`; `POST /api/v1/dispensations` `{source, prescriptionId? , patientId?, walkIn?}`; `PUT /api/v1/dispensations/{id}` (lines); `POST /api/v1/dispensations/{id}/confirm`, `/bill`, `/hand-over`, `/cancel`; `GET /api/v1/dispensations/{id}/fefo?medicineId&quantity`.
  - `POST /api/v1/pharmacy-returns`, `POST /api/v1/pharmacy-returns/{id}/approve|reject`; `GET /api/v1/registers/h1?outletId&from&to` (JSON, CSV, PDF).
- **Events (AsyncAPI in `arkaa-pharmacy/contracts/asyncapi.yaml`, transactional outbox)**: publishes `phr.dispensation.completed.v1` `{dispensationId, prescriptionId?, patientId?, facilityId, invoiceId, lines[{prescriptionLineId?, medicineId, quantity}]}`, `phr.return.accepted.v1` `{returnId, dispensationId, creditNoteId, lines[]}`, `phr.medicine.changed.v1` (for OPD search caches). Consumes `opd.prescription.issued.v1`, `opd.prescription.withdrawn.v1`, `bill.payment.received.v1` (paid status for hand over), and the workflow hub task-completed event. Event names follow module spec PHR (`phr.*`); feature 2 is aligned to `phr.dispensation.completed.v1`.
- **Reuse of Phase 0 and Phase 1**: number series, settings, file storage and import pattern, workflow approvals, document rendering through billing's invoice, audit, outbox and relay, RLS base, gateway routing, web shell, component kit, patient banner and selector, practitioner registry, billing invoice and collect.
- **Risks**: stock drift under concurrent sales (row locks, check constraints, concurrency tests); wrong opening stock (all-or-nothing import with a report, adjustments only with approval); expiry boundaries (expiry stored as the last day of the month, checked again at confirm and hand over, nightly job releases stale reservations); pharmacy and billing out of step (billing call is idempotent on the dispensation id; stock is deducted only after a finalised invoice and payment); legal register gaps (H1 entries written in the hand-over transaction, insert-only); GST rate changes on medicines (rate kept in the billing tax category with effective dates, not on the medicine).
- **Alternatives considered**: deducting stock at Confirm instead of reserving (rejected: unpaid or abandoned sales would need manual reversal); pharmacy issuing its own invoice numbers (rejected: one gap-free series per GST registration in billing, see feature 3); medicine master in the configuration service as a code list (rejected: it needs stock, schedules and tax data, and grows into the drug master later); billing listening to a dispense event and creating the invoice later (rejected: the counter needs the invoice number and amount at once to collect).

## 8. Stories
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| PHM-101 | Pharmacy outlet, medicine master and batch stock with opening stock import and approved adjustments | arkaa-pharmacy (new) | M | squad:beta | CORE-010, CORE-011, CORE-013, CORE-017, BILL-101, repository created (Q1) |
| PHM-102 | Dispensing service: prescription and counter sale, FEFO with reservation, billing, hand over, returns, H1 register | arkaa-pharmacy (new) | M | squad:beta | PHM-101, OPD-101, BILL-102, PRC-101 |
| PHM-103 | Pharmacy screens: medicine master, stock, opening stock import, dispense counter, counter sale, returns, outlet, H1 register (with design mock-ups for approval first) | arkaa-web | M | squad:alpha | PHM-102, BILL-103, PAT-102 |

Why three: the master and stock are needed before any sale and can be built while OPD and billing are still in progress; dispensing is one data model around a dispensation; the screens are one medium story for the web squad.

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | Create `arkaa-pharmacy` from the module template? | Yes, when this specification is approved. |
| Q2 | Selling price: MRP inclusive of GST (retail practice) or price plus GST? | MRP inclusive of GST; tax back-calculated per line and shown on the bill. |
| Q3 | Without purchase and goods receipt in Phase 1, is stock loaded only by opening-stock import and manual adjustment with approval? | Yes. |
| Q4 | Sales return window and conditions? | 7 days, same batch, unopened whole strips only, in-charge approval; Schedule H1 and cold-chain items not returnable. |
| Q5 | Is a prescription mandatory for Schedule H / H1 items on counter sales? | Yes; the prescriber name, registration number and prescription date are recorded; a scan is optional. |
| Q6 | Prescription validity at the counter: for how many days after issue may a system prescription be dispensed? | 30 days (setting `phm.prescription_validity_days`); the medical director may set a shorter value. |
| Q7 | Payment before hand over: must every sale be paid before the medicines are given? | Yes in Phase 1 (setting on); credit sales come with IP and corporate billing. |
| Q8 | Discounts at the pharmacy counter: allow them through the billing discount limits, or none in Phase 1? | Allowed through the same billing limits and approval; never above MRP rules (selling price can only go down). |
| Q9 | Who confirms the GST rate per medicine (most medicines 5 %, some nil) in the seeded tax categories? | The hospital's tax adviser, together with feature 3 Q2. |

### Decisions (owner-delegated, conservative, 24 Dec 2026; for the owner's later review)
- Q1: the `arkaa-pharmacy` repository is needed; creating it is an owner action. PHM-101 and PHM-102 stay blocked until it exists.
- Q2: MRP inclusive of GST, tax back-calculated per line.
- Q3: stock only from opening-stock import and approved adjustments.
- Q4: 7 days, same batch, unopened whole strips, in-charge approval; Schedule H1 and cold-chain items not returnable.
- Q5: Schedule H and H1 counter sales need the prescriber name, registration number and prescription date.
- Q6: 30 days (`phm.prescription_validity_days`); the medical director may shorten it.
- Q7: payment before hand over in Phase 1.
- Q8: pharmacy discounts only through the billing limits and approval; price can only go down.
- Q9: medicine GST rates are confirmed by the tax adviser with billing Q2; no pharmacy sale is billed before that.
