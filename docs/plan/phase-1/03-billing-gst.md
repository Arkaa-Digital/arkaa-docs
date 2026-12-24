# Phase 1 feature 3 - Billing with GST

Status: complete; open questions decided under owner delegation (24 Dec 2026, section 9) for the owner's later review.

## 1. Problem statement
- **Who:** cashiers and billing staff, the billing manager who keeps prices, accounts staff who check the day's cash, the hospital's auditor and tax adviser, and patients who pay.
- **What hurts today:** charges are typed by hand and missed; GST is computed wrongly or not split; exempt and taxable items are mixed on one paper; invoice numbers have gaps or repeat; cancellations leave no trail; discounts are given without approval; the day-end cash does not match the drawer.
- **Outcome wanted:** registration and consultation charges arrive automatically from the earlier steps; every bill line carries its SAC or HSN code and the right GST treatment; tax invoices, bills of supply and credit notes are numbered without gaps per GST registration per financial year; every rupee received or refunded has a numbered receipt or refund voucher; discounts above a limit need a second person; the day-end summary per cashier matches the counted cash.

## 2. Scope
**In scope (Phase 1)**
- Tax category master (exempt, nil, 5 %, 18 %, 40 % and any rate the tax adviser adds) with effective dates.
- Service master: billable service code, name, department, SAC or HSN code, tax category, revenue head, active flag.
- Cash tariff per facility with effective dates; price per service, optionally per doctor (consultation fees differ by doctor).
- Automatic charges from events: registration fee (`pat.patient.registered.v1`), consultation fee and after-hours surcharge (`opd.visit.started.v1`), free follow-up at zero, repricing on transfer (`opd.visit.transferred.v1`), release on cancellation (`opd.visit.cancelled.v1`).
- Manual charge lines for other OP services from the service master (permission-controlled).
- OP invoice: tax invoice (any taxable line) or bill of supply (all lines exempt), GST computed per line with the CGST + SGST or IGST split from the place of supply, rounding to the rupee with a round-off line.
- Invoices requested by other modules through the API (the pharmacy bill of feature 4).
- Discounts per line or per bill with reason; above the user's limit the discount goes to an approval task; no self-approval.
- Receipts with one or more payment modes (cash, card, UPI) and the cash receipt limit of the Income-tax Act.
- Same-day invoice cancel with approval; credit note after that; refunds with approval.
- Cashier session: open with float, close with cash denomination count, variance with reason and supervisor approval, day-end summary.
- Print of invoice, bill of supply, receipt, credit note and refund voucher through the document service with a verification QR; amounts in INR `numeric(19,4)`, shown with Indian grouping (1,23,456.00) and in words (lakh, crore).

**Out of scope (later phases)**
- GST e-invoice (IRN) with the Invoice Registration Portal and the B2C dynamic payment QR (needed only above the turnover thresholds; a hospital crossing them needs a later story).
- Insurance, TPA, corporate and government scheme billing (PM-JAY and state schemes), payer split and pre-authorisation.
- IP running bills, deposits and advances, packages, room rent.
- Payment gateway and card terminal integration (card and UPI are recorded with their reference numbers only).
- Doctor revenue share and payouts, accounting export, GSTR-1 file generation (the GST outward register report is in scope and gives the figures).

## 3. Description and user roles
| Role | Permissions | Can do |
|---|---|---|
| Billing manager | `BILL.MASTER.MANAGE`, `BILL.TARIFF.MANAGE`, `BILL.INVOICE.VIEW`, `BILL.REPORT.VIEW` | Keep tax categories, services and tariffs; see all bills and reports |
| Cashier | `BILL.CHARGE.ADD`, `BILL.INVOICE.CREATE`, `BILL.RECEIPT.CREATE`, `BILL.REFUND.REQUEST`, `BILL.SESSION.OPERATE`, `BILL.INVOICE.VIEW` | Open and close own cash session, add charges, finalise invoices, collect, request cancel and refund, reprint with reason |
| Billing supervisor / accounts | `BILL.DISCOUNT.APPROVE`, `BILL.INVOICE.CANCEL`, `BILL.REFUND.APPROVE`, `BILL.SESSION.APPROVE`, `BILL.REPORT.VIEW`, `BILL.INVOICE.VIEW` | Approve discounts, cancellations, refunds and session variances (never their own requests) |
| Pharmacist | `BILL.INVOICE.CREATE` (source `PHARMACY` only), `BILL.RECEIPT.CREATE`, `BILL.SESSION.OPERATE` | Bill and collect for a dispensation from the pharmacy counter (feature 4) |
| Front office, doctor | `BILL.INVOICE.VIEW` | See whether a visit is paid |

Discount limits per role are settings, not code: `bill.discount_limit_percent` (default 10) and `bill.discount_limit_amount` (default Rs 500); the lower of the two applies (Q4).

### Main flows
**A. Masters (billing manager)**
1. Tax categories are seeded (`EXEMPT_HEALTHCARE` 0 % exempt, `NIL` 0 %, `GST_5`, `GST_18`, `GST_40`) for the platform tenant; the tenant's tax adviser confirms or edits them (Q2). A change takes an effective-from date; past invoices keep the rate they were billed with.
2. Services are created with code, name, department, SAC or HSN, tax category and revenue head. Seeded services: `REG_FEE` (registration), `OPD_CONSULT_NEW`, `OPD_CONSULT_FOLLOWUP`, `OPD_CONSULT_REVIEW`, `OPD_CONSULT_EMERGENCY`, `OPD_AFTER_HOURS`, `CARD_REPRINT` (inactive while Q6 of feature 1 says reprints are free).
3. The cash tariff of a facility lists a price per service, optionally per doctor; a doctor-specific price wins over the general one. Prices take an effective-from date; a future price can be entered in advance. A bulk revision by percentage creates new rows with a new effective date.

**B. Automatic charges (system)**
1. `pat.patient.registered.v1` arrives: if the facility tariff has a price above zero for `REG_FEE`, a charge line `PENDING` is created for the patient.
2. `opd.visit.started.v1` arrives: the consultation service is chosen from the visit type; the price is the doctor's price or the general price on the visit date (BR-BILL-01). If `freeFollowUp` is true the line is created at zero with reason `FREE_FOLLOW_UP`. If `afterHours` is true an `OPD_AFTER_HOURS` line is added. No tariff row found: the line is created at zero with status `PRICE_MISSING` and the cashier desk shows it in red; it cannot be invoiced until priced by a user with `BILL.TARIFF.MANAGE`.
3. `opd.visit.transferred.v1`: pending lines of the visit are repriced for the new doctor. If the old line is already invoiced, a new line for the difference is created when the new price is higher; when lower, a refund request for the difference is raised for approval (OPD Q10).
4. `opd.visit.cancelled.v1`: pending lines of the visit are released (`CANCELLED`). If already invoiced, a "cancel or refund needed" item appears on the cashier desk; nothing is refunded automatically.
5. Every consumer is idempotent through the inbox table; the same event twice creates one line.

**C. Bill and collect (cashier)**
1. The cashier must have an open cash session for the facility (flow F).
2. The cashier picks the patient (selector PAT-S09) or opens a visit from the "waiting to pay" list; the patient banner (PAT-S02) and all `PENDING` lines of the patient at this facility are shown, oldest first.
3. The cashier may add lines from the service master (`BILL.CHARGE.ADD`), change quantity of manual lines, remove a manual line, and give a discount per line or for the bill with a reason code.
4. The screen shows the document type it will create: **Tax invoice** when any line is taxable, **Bill of supply** when all lines are exempt or nil (Q3), and the GST split per line.
5. **Finalise** checks: every line priced; discount within the cashier's limit or an approved discount request exists; the patient is active. The service takes the next number from the matching gap-free series of the facility's GST registration, stores the invoice as `FINALISED` and publishes `bill.invoice.finalised.v1`. Finalised invoices are never edited (BR-BILL-02).
6. **Collect** opens the receipt panel with the balance due. The cashier enters one or more modes: cash (amount tendered, change shown), card (amount, last 4 digits, approval code), UPI (amount, 12-digit UTR or reference). Save takes the next `RECEIPT` number of the facility, links the receipt to the invoice, publishes `bill.payment.received.v1`, and offers **Print invoice and receipt** (one PDF).
7. Partial payment is allowed only with `bill.allow_partial_payment` on (default off); otherwise the receipt must equal the balance.

**D. Discount above the limit**
1. The cashier enters a discount above the limit and a reason; the screen shows "Needs approval" and **Request approval**.
2. The service creates a discount request and starts the `BILL_DISCOUNT_APPROVAL` human task in the workflow hub (CORE-017) for users with `BILL.DISCOUNT.APPROVE` at the facility; publishes `bill.discount.requested.v1`.
3. The approver approves or rejects with a comment in "My Tasks"; the requester cannot approve their own request. On approval the cashier can finalise with that discount; the approved amount is a ceiling.

**E. Cancel, credit note and refund**
1. **Cancel invoice** is allowed on the invoice date while the cashier session that finalised it is open: the cashier requests with a reason; a supervisor approves; the invoice becomes `CANCELLED` (number kept, never reused), its lines return to `PENDING` or `CANCELLED` as chosen, and the receipt amount becomes refundable.
2. After that, a correction needs a **credit note** for the full invoice or chosen lines with a reason; it takes the next number of the `CREDIT_NOTE` series of the same GST registration and financial year, reverses the tax in the same split, and publishes `bill.credit-note.issued.v1`. A bill of supply is corrected by a credit note of the same series with zero tax.
3. A **refund** is requested by the cashier against a receipt with an amount up to the refundable balance and a reason. Default mode is the original mode; cash refund of a card or UPI payment, or any cash refund above `bill.cash_refund_limit` (default Rs 5,000), needs supervisor approval (Q6). Approved refunds are paid from an open session; a `REFUND` voucher number is taken and `bill.refund.paid.v1` published.

**F. Cash session and day-end**
1. **Open session**: cashier, facility, counter name, opening float (0 or more). One open session per cashier per facility.
2. All receipts and refunds of the cashier attach to the open session.
3. **Close session**: the cashier enters the cash denomination count (Rs 500, 200, 100, 50, 20, 10, coins); the system shows expected cash (float + cash receipts - cash refunds), card and UPI totals, and the variance. A variance other than zero needs a reason and supervisor approval (TC-BILL-05). Closed sessions are read only; `bill.session.closed.v1` is published.
4. **Day-end summary** per facility and date: collections by mode and cashier, invoices and bills of supply issued (first and last number per series), cancelled numbers, credit notes, refunds, discounts by reason and approver.

**G. Invoice for another module (pharmacy)**
1. The pharmacy service calls `POST /api/v1/invoices` with `source = PHARMACY`, the dispensation id as source reference and goods lines (HSN, quantity, MRP-inclusive unit price, tax category). The billing service computes tax with the same rules and finalises the invoice in one call (idempotent on the source reference).
2. The pharmacist collects in the same receipt panel (flow C step 6). Returns use credit notes and refunds (flow E) requested by the pharmacy service.

### Place of supply and GST split
- Phase 1 sells OP health services performed at the facility and medicines handed over at the counter. The place of supply of both is the facility's location (services performed in the patient's presence, and goods delivered at the counter), so every Phase 1 line is intra-state: **CGST + SGST** (or **CGST + UTGST** in a Union Territory without a legislature), each half of the rate (Q7).
- The engine still holds the IGST path: when a future module sends a place-of-supply state different from the facility state, the line is taxed as **IGST** at the full rate. This is covered by unit tests now.
- Tax per line = taxable value x rate, rounded to 2 decimals and stored at 4; CGST and SGST are each half of the line tax, with any odd paisa put on CGST so they add up exactly. Invoice total is rounded to the nearest rupee with a `ROUND_OFF` line of at most ± 0.50 (Q5).
- MRP-inclusive prices (pharmacy) are back-calculated: taxable value = MRP amount / (1 + rate), tax = MRP amount - taxable value.

### Errors
| Situation | Code | What the user sees |
|---|---|---|
| No open cash session | `BILL_SESSION_NOT_OPEN` (409) | "Open your cash session first" with **Open session** |
| A line has no price | `BILL_PRICE_MISSING` (422) | Line in red: "No price for this service on this date" |
| Discount above limit without approval | `BILL_DISCOUNT_APPROVAL_REQUIRED` (422) | Discount field highlighted with **Request approval** |
| Approver is the requester | `BILL_SELF_APPROVAL` (403) | "You cannot approve your own request" |
| Facility has no GST registration and a taxable line is billed | `BILL_GST_REGISTRATION_MISSING` (422) | "Set the GST registration of this facility before billing taxable items" (Q8) |
| Number series missing for the GST registration | `NUMBER_SERIES_NOT_FOUND` (422) | "Invoice series not set up for GSTIN 27ABCDE1234F1Z5" |
| Change to a finalised invoice | `BILL_INVOICE_FINALISED` (409) | "Finalised. Cancel or issue a credit note." |
| Cancel after the session closed or on another date | `BILL_CANCEL_WINDOW_CLOSED` (409) | "Issue a credit note instead" |
| Receipt amount differs from balance (partial off) | `BILL_AMOUNT_MISMATCH` (422) | "Collect Rs 1,250.00" |
| Cash from one person today would reach Rs 2,00,000 | `BILL_CASH_LIMIT` (422) | "Cash limit reached for today. Use card or UPI." |
| UPI reference not 12 digits, card last 4 not 4 digits | `VALIDATION_FAILED` (422) | Field error |
| Refund above the refundable balance | `BILL_REFUND_EXCEEDS_BALANCE` (422) | "Refundable: Rs 300.00" |
| Same request retried | - | Same result returned once (Idempotency-Key, BR-BILL-09) |
| Concurrent edit | `CONCURRENT_UPDATE` (409) | "Changed by someone else. Reload to see the latest." |
| Document service unavailable at print | `DOCUMENT_SERVICE_UNAVAILABLE` (503) | "Saved. Printing is not available now; print later from bill search." |

## 4. Field-level data

### 4.1 Tax category (`bill_tax_category`, screen BILL-S11)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| code | varchar | 30 | Y | Upper snake case, unique per tenant | - | Billing manager | - |
| name | varchar | 100 | Y | - | - | Billing manager | e.g. "Healthcare services - exempt" |
| treatment | varchar | 10 | Y | `TAXABLE`, `EXEMPT`, `NIL`, `NON_GST` | `TAXABLE` | Billing manager | CGST Act terms |
| gst_rate | numeric(5,2) | - | Y | 0 when not `TAXABLE`; else 0.10-40.00 | - | Billing manager | Total rate; split computed |
| cess_rate | numeric(5,2) | - | N | 0-100 | 0 | Billing manager | Not used for Phase 1 items |
| notification_ref | varchar | 100 | N | - | - | Billing manager | e.g. "12/2017-CT(Rate) entry 74" |
| effective_from | date | - | Y | Not before an invoiced date for this code | Today | Billing manager | DD-MM-YYYY |

### 4.2 Service (`bill_service`, screen BILL-S10)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| code | varchar | 30 | Y | Upper snake case, unique per tenant | - | Billing manager | - |
| name | varchar | 150 | Y | - | - | Billing manager | Printed on the bill |
| print_name_local | varchar | 150 | N | - | - | Billing manager | Facility language |
| department_id | uuid | - | N | Active department | - | Organisation (CORE-006) | - |
| sac_hsn_code | varchar | 8 | Y | Digits only; SAC 6 digits starting `99`; HSN 4, 6 or 8 digits | - | Billing manager | SAC `999311` / `999312` for hospital and medical services; HSN `3004` for medicines |
| tax_category_code | varchar | 30 | Y | Active tax category | `EXEMPT_HEALTHCARE` | Billing manager | - |
| revenue_head | varchar | 30 | Y | Global Indicator `REVENUE_HEAD` | `CONSULTATION` | Configuration (CORE-010) | - |
| allow_manual | boolean | - | Y | - | true | Billing manager | Event-only services set false |
| allow_quantity | boolean | - | Y | - | false | Billing manager | - |
| status | varchar | 8 | Y | `ACTIVE`, `INACTIVE` | `ACTIVE` | Billing manager | - |

### 4.3 Tariff rate (`bill_tariff` per facility and payer class; `bill_tariff_rate`, screen BILL-S09)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| tariff.facility_id | uuid | - | Y | Facility of the tenant | Current facility | Shell | - |
| tariff.payer_class | varchar | 12 | Y | `CASH` only in Phase 1 | `CASH` | System | - |
| service_code | varchar | 30 | Y | Active service | - | Billing manager | - |
| practitioner_id | uuid | - | N | Active doctor mapped to the facility | - | Practitioner registry (PRC-101 search) | - |
| price | numeric(19,4) | - | Y | 0 - 99,99,999.0000 | - | Billing manager | INR; shown 1,23,456.00 |
| price_includes_tax | boolean | - | Y | - | false (services); true (medicines, from pharmacy) | Billing manager | - |
| effective_from | date | - | Y | One row per service + doctor + date | Tomorrow | Billing manager | DD-MM-YYYY |
| effective_to | date | - | N | After effective_from | Open | System (closed by the next row) | - |

### 4.4 Charge line (`bill_charge`)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| patient_id | uuid | - | Y | Active patient | From event or cashier | Patient (CORE-019) | UHID shown |
| facility_id | uuid | - | Y | - | From event | Event | - |
| encounter_id, source_type, source_ref | uuid, varchar(20), varchar(60) | - | source Y | `source_type`: `REGISTRATION`, `OPD_VISIT`, `MANUAL`, `PHARMACY`; unique (source_type, source_ref, service_code) for events | - | Event or cashier | - |
| service_code | varchar | 30 | Y | Active service | - | Event mapping or cashier | - |
| service_date | date | - | Y | Not in future | Event date | Event | DD-MM-YYYY |
| quantity | numeric(9,3) | - | Y | > 0; 1 unless `allow_quantity` | 1 | Cashier | - |
| unit_price | numeric(19,4) | - | Y | >= 0 | Tariff on service date | Tariff | INR |
| zero_reason | varchar | 20 | Y if price 0 | `FREE_FOLLOW_UP`, `PRICE_MISSING`, `WAIVED` | - | Service | - |
| status | varchar | 14 | Y | `PENDING`, `PRICE_MISSING`, `INVOICED`, `CANCELLED` | `PENDING` | Service | - |
| invoice_line_id | uuid | - | Y if invoiced | - | - | Service | - |

### 4.5 Invoice (`bill_invoice`, screens BILL-S02, BILL-S05)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| document_type | varchar | 16 | Y | `TAX_INVOICE`, `BILL_OF_SUPPLY` | From lines | Service | Rule 46 / 46A / 49 CGST Rules |
| invoice_no | varchar | 16 | Y (at finalise) | Max 16 characters, letters, digits, `-` and `/` only; unique per GSTIN and financial year | Next value of `INVOICE` or `BILL_OF_SUPPLY` series of the GSTIN | CORE-011 (gap-free, financial-year reset) | e.g. `INV/26-27/000123` |
| invoice_date | date | - | Y | Facility local date | Today | Service | DD-MM-YYYY |
| financial_year | varchar | 7 | Y | `2026-27` form | From date (April-March) | Service | Indian FY |
| supplier_gstin | varchar | 15 | Y for tax invoice | 15 characters, state code 01-38 matches facility state, check digit valid | Facility GST registration | CORE-011 `facility_billing_registration` | GSTIN |
| supplier_state_code | varchar | 2 | Y | GST state code | Facility state | Organisation (CORE-006) | e.g. `27` Maharashtra |
| place_of_supply_state_code | varchar | 2 | Y | GST state code | Facility state (Phase 1) | Service | Printed "Place of supply: 27-Maharashtra" |
| patient_id | uuid | - | Y for clinical bills | - | - | Charge lines | UHID printed |
| bill_to_name | varchar | 150 | Y | - | Patient full name; walk-in name for counter sales | Patient / pharmacy | - |
| bill_to_mobile | varchar | 13 | N | `+91` and 10 digits starting 6-9 | Patient mobile | Patient | Printed masked `+91 98XXXXX210` |
| bill_to_address, bill_to_pin | varchar(250), char(6) | - | N | PIN 6 digits, not starting 0 | Patient address | Patient | PIN code |
| recipient_gstin | varchar | 15 | N | GSTIN format and check digit | - | Cashier (when a registered business pays) | B2B invoice then |
| source_type, source_ref | varchar(20), varchar(60) | - | Y | `OP`, `PHARMACY`; unique per source for `PHARMACY` | `OP` | Service | - |
| gross_amount, discount_amount, taxable_amount, cgst_amount, sgst_amount, igst_amount, round_off, net_amount | numeric(19,4) | - | Y | Sums of lines; round_off within ± 0.50; net = taxable + taxes + round_off | Computed | Service | INR, Indian grouping, net in words |
| amount_paid, balance_due | numeric(19,4) | - | Y | 0 <= paid <= net | 0, net | Service | - |
| status | varchar | 12 | Y | `DRAFT`, `FINALISED`, `PAID`, `PART_PAID`, `CANCELLED` | `DRAFT` | Service | - |
| cancel_reason, cancel_approved_by | varchar(200), uuid | - | Y if cancelled | 5-200 characters; approver ≠ requester | - | Users | - |
| session_id | uuid | - | Y | Open session of the finalising user | - | Service | - |

### 4.6 Invoice line (`bill_invoice_line`)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| line_no | smallint | 1-200 | Y | Sequential | - | Service | - |
| charge_id | uuid | - | Y for clinical lines | One invoice line per charge | - | Charge | - |
| description | varchar | 200 | Y | - | Service name (+ doctor name for consultation; medicine, batch and expiry for pharmacy) | Service | - |
| sac_hsn_code | varchar | 8 | Y | As 4.2 | From service or medicine | Master | Printed per line |
| quantity, unit, unit_price | numeric(9,3), varchar(10), numeric(19,4) | - | Y | > 0 | - | Charge | Unit e.g. `NOS`, `TAB` (UQC) |
| discount_amount | numeric(19,4) | - | Y | 0 <= discount <= quantity x unit_price | 0 | Cashier | Discount shown on invoice reduces taxable value |
| discount_reason_code | varchar | 20 | Y if discount | Global Indicator `DISCOUNT_REASON` (`STAFF`, `SENIOR_CITIZEN`, `MANAGEMENT`, `HARDSHIP`, `OTHER`) | - | Cashier | - |
| tax_category_code, treatment, gst_rate | varchar(30), varchar(10), numeric(5,2) | - | Y | Copied at finalise, never re-read | Tax category on service date | Master | - |
| taxable_amount | numeric(19,4) | - | Y | quantity x unit_price - discount (or back-calculated when price includes tax) | Computed | Service | - |
| cgst_rate, cgst_amount, sgst_rate, sgst_amount, igst_rate, igst_amount | numeric(5,2) / numeric(19,4) | - | Y | Intra-state: CGST = SGST = rate/2, IGST 0; inter-state: IGST = rate | Computed | Service | CGST/SGST/IGST split |
| line_total | numeric(19,4) | - | Y | taxable + taxes | Computed | Service | - |
| batch_no, expiry_date | varchar(30), date | - | Y for pharmacy lines | - | From dispensation | Pharmacy | Expiry printed MM/YYYY |

### 4.7 Receipt (`bill_receipt`, `bill_receipt_payment`, screen BILL-S01)
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| receipt_no | varchar | 30 | Y | Unique per tenant | Next value of facility `RECEIPT` series | CORE-011 | e.g. `RC-2026-004512` |
| receipt_date | timestamptz | - | Y | - | now | Service | DD-MM-YYYY HH:mm |
| invoice_id | uuid | - | Y | Finalised, balance > 0 | - | Cashier | - |
| amount | numeric(19,4) | - | Y | Sum of modes; = balance unless partial allowed | Balance due | Cashier | INR, in words |
| payment.mode | varchar | 6 | Y | `CASH`, `CARD`, `UPI` (Global Indicator `PAYMENT_MODE`) | `CASH` | Cashier | - |
| payment.amount | numeric(19,4) | - | Y | > 0 | Balance | Cashier | - |
| payment.cash_tendered | numeric(19,4) | - | N | >= cash amount | - | Cashier | Change shown, not stored as income |
| payment.card_last4 | char | 4 | Y for card | 4 digits | - | Cashier | Never the full card number |
| payment.approval_code | varchar | 12 | Y for card | Letters and digits | - | Cashier | - |
| payment.upi_reference | varchar | 12 | Y for UPI | 12 digits (UTR) | - | Cashier | - |
| payer_name | varchar | 150 | N | - | bill_to_name | Cashier | - |
| session_id | uuid | - | Y | Open session of the user | - | Service | - |
| status | varchar | 10 | Y | `VALID`, `CANCELLED` | `VALID` | Service | - |
Cash limit: the sum of cash receipts for the same patient (or the same walk-in mobile) on the same date must stay below `bill.cash_receipt_limit` (default Rs 2,00,000, i.e. at most Rs 1,99,999.99) (BR-BILL-06).

### 4.8 Credit note (`bill_credit_note`, `bill_credit_note_line`) and refund (`bill_refund`), screen BILL-S07
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| credit_note_no | varchar | 16 | Y | Gap-free per GSTIN and FY | Next value of `CREDIT_NOTE` series | CORE-011 (CFG-101) | Section 34 CGST Act; e.g. `CN/26-27/000004` |
| invoice_id | uuid | - | Y | Finalised, not cancelled | - | Cashier | Original invoice no and date printed |
| reason_code | varchar | 20 | Y | `SERVICE_NOT_RENDERED`, `EXCESS_CHARGED`, `RETURN`, `OTHER` | - | Cashier / pharmacy | - |
| lines: invoice_line_id, quantity, taxable, cgst, sgst, igst | - | - | Y | Quantity <= remaining uncredited; tax in the original split and rate | Whole line | Cashier | - |
| refund_no | varchar | 30 | Y (at payment) | Unique per tenant | Next `REFUND` facility series | CORE-011 | e.g. `RF-2026-000031` |
| refund.receipt_id, amount, mode | uuid, numeric(19,4), varchar(6) | - | Y | amount <= refundable; mode default original | - | Cashier | - |
| refund.upi_reference / card reversal reference | varchar(20) | - | Y for UPI or card | - | - | Cashier | - |
| refund.status | varchar | 10 | Y | `REQUESTED`, `APPROVED`, `REJECTED`, `PAID` | `REQUESTED` | Service | - |
| refund.reason, approved_by | varchar(200), uuid | - | Y | Approver ≠ requester | - | Users | - |

### 4.9 Discount request (`bill_discount_request`) and cash session (`bill_cashier_session`), screens BILL-S12, BILL-S13
| Field | Type | Length | Mandatory | Validation | Default | Source | Indian standard |
|---|---|---|---|---|---|---|---|
| discount.patient_id, draft lines, amount, percent | uuid, jsonb, numeric(19,4), numeric(5,2) | - | Y | Amount > cashier limit | - | Cashier | - |
| discount.reason_code, reason_text | varchar(20), varchar(200) | - | Y | Text 5-200 characters | - | Cashier | - |
| discount.status, task_id | varchar(10), uuid | - | Y | `PENDING`, `APPROVED`, `REJECTED`, `USED`, `EXPIRED` (end of day) | `PENDING` | Service / workflow hub | - |
| session.counter_name | varchar | 30 | Y | - | Last used | Cashier | - |
| session.opening_float | numeric(19,4) | - | Y | >= 0 | 0 | Cashier | INR |
| session.denominations | jsonb | - | Y at close | Counts >= 0 for 500, 200, 100, 50, 20, 10, coins (amount) | - | Cashier | Indian notes |
| session.expected_cash, counted_cash, variance | numeric(19,4) | - | Y at close | variance = counted - expected | Computed | Service | - |
| session.variance_reason, approved_by | varchar(200), uuid | - | Y if variance ≠ 0 | Approver ≠ cashier | - | Users | - |
| session.status | varchar | 16 | Y | `OPEN`, `CLOSED`, `PENDING_APPROVAL` | `OPEN` | Service | - |

### 4.10 Printed documents (document service templates)
| Document | Size | Content | Rule |
|---|---|---|---|
| `BILL_TAX_INVOICE` | A5 portrait (A4 option per facility) | Title "Tax Invoice" (or "Invoice-cum-Bill of Supply" when exempt lines are present), facility legal name, address, GSTIN, state name and code, invoice no and date, place of supply, patient name, UHID, masked mobile, recipient GSTIN if any, lines (description, SAC/HSN, qty, rate, discount, taxable, CGST %/amount, SGST %/amount or IGST, total), tax summary by rate, round-off, net in figures and words, receipt summary, verification QR, "Computer generated, no signature required" line | Reprint marked `DUPLICATE FOR RECIPIENT` / `REPRINT n` with reason |
| `BILL_OF_SUPPLY` | A5 | As above with title "Bill of Supply" and no tax columns | Same |
| `BILL_RECEIPT` | A6 or 80 mm thermal | Receipt no, date and time, received from, against invoice no, modes with references (card last 4, UPI reference), amount in figures and words, cashier | - |
| `BILL_CREDIT_NOTE`, `BILL_REFUND_VOUCHER` | A5 | Original invoice no and date, lines and tax reversed, reason; refund amount, mode, reference, approver | - |
| `BILL_DAY_END` | A4 | Day-end summary (flow F step 4) | Supervisor only |

## 5. Screens
Layout follows the approved theme and component kit (WEB-024, WEB-026), the app shell (WEB-027), the number series screen pattern (WEB-019) and the patient banner and selector (PAT-102, WEB-007). Billing screens have no approved mock-up yet: story BILL-103 starts with mock-ups in `docs/design/screens/14-billing-*.html` that the owner approves by merging before the screens are built (same rule as WEB-007).

| Screen | Layout | Actions | Permission |
|---|---|---|---|
| BILL-S10 Service master (Administration > Billing) | List with search and filters (department, tax category, status); edit drawer with the fields of 4.2 | New, Edit, Deactivate, Import (CSV through the file service) | `BILL.MASTER.MANAGE` |
| BILL-S11 Tax categories | List with effective-dated history per code | New, New version (effective from) | `BILL.MASTER.MANAGE` |
| BILL-S09 Tariff | Facility and effective date pickers; grid of services with general price and per-doctor prices; future rows marked | Edit price, Add doctor price, Bulk revise %, Export | `BILL.TARIFF.MANAGE` |
| BILL-S02 Cashier desk (page, the cashier's home) | Session strip on top (counter, opened at, cash so far); left: "waiting to pay" list (patient, visit, amount, waiting minutes, red for price missing); centre: patient banner, charge lines grid with add-line row, discount column, document type badge (Tax invoice / Bill of supply), GST split and totals panel; bottom action bar | Add line, Discount, Request approval, Finalise (Ctrl+Enter), Collect (F9), Print | `BILL.INVOICE.CREATE`; add line `BILL.CHARGE.ADD` |
| BILL-S01 Collect (drawer from the desk, invoice search or the pharmacy counter) | Balance due large; rows per mode with amount and reference fields; change to return; payer name | Save receipt (Ctrl+S), Save and print | `BILL.RECEIPT.CREATE` |
| BILL-S05 Bill search and reprint | Filters: number, UHID, mobile, date range, document type, status, cashier; results with amount and status | Open, Reprint (reason), Request cancel, Credit note, Refund | `BILL.INVOICE.VIEW`; actions per permission |
| BILL-S07 Credit notes and refunds | Tabs Requests / Approved / Paid; detail drawer with original invoice | Approve, Reject (comment), Pay refund | `BILL.REFUND.REQUEST`, `BILL.REFUND.APPROVE` |
| BILL-S12 Discount approvals | Served by "My Tasks" (workflow hub) with a billing detail card (patient, lines, amount, reason, cashier) | Approve, Reject | `BILL.DISCOUNT.APPROVE` |
| BILL-S13 Cash session and day-end | Open session form; close form with denomination grid, expected vs counted, variance; day-end summary per facility and date | Open, Close, Approve variance, Print day-end | `BILL.SESSION.OPERATE`; approve `BILL.SESSION.APPROVE`; day-end `BILL.REPORT.VIEW` |
| GST outward register (report) | Date range and GSTIN; rows per invoice and credit note with taxable value and tax by rate; totals | Export CSV | `BILL.REPORT.VIEW` |
| OPD worklist and visit list (change) | "Paid" / "Due" badge per visit | - | `BILL.INVOICE.VIEW` |

## 6. Acceptance criteria
| ID | Given / When / Then |
|---|---|
| AC-BILL-01 | Given the cash tariff has `REG_FEE` Rs 100 at facility F, when a patient is registered at F, then exactly one `PENDING` charge of Rs 100 exists for that patient, even if the event is delivered twice. |
| AC-BILL-02 | Given Dr A's `OPD_CONSULT_NEW` price is Rs 600 and the general price Rs 500, when a new visit with Dr A starts, then a pending charge of Rs 600 is created; for Dr B with no own price, Rs 500. |
| AC-BILL-03 | Given a visit event with `freeFollowUp` true, when it arrives, then the consultation line is Rs 0 with reason `FREE_FOLLOW_UP`; with `afterHours` true an `OPD_AFTER_HOURS` line is added at its tariff price. |
| AC-BILL-04 | Given no tariff row for the service on the visit date, when the event arrives, then the line is `PRICE_MISSING`, shown red on the desk, and Finalise returns `BILL_PRICE_MISSING` until it is priced. |
| AC-BILL-05 | Given a price change effective tomorrow, when a visit is billed today, then today's price is used; a visit tomorrow uses the new price. |
| AC-BILL-06 | Given all lines are exempt, when the invoice is finalised, then the document type is `BILL_OF_SUPPLY`, the number comes from the `BILL_OF_SUPPLY` series of the facility's GSTIN, and no tax column is printed. |
| AC-BILL-07 | Given one exempt line Rs 500 and one 18 % taxable line Rs 1,000 at a Maharashtra facility, when finalised, then the document type is `TAX_INVOICE`, the taxable line has CGST 9 % Rs 90.00 and SGST 9 % Rs 90.00, IGST is 0, and the total is Rs 1,680.00. |
| AC-BILL-08 | Given a line with a place-of-supply state different from the facility state (engine unit test), when tax is computed, then IGST at the full rate is charged and CGST and SGST are 0. |
| AC-BILL-09 | Given taxable value Rs 99.99 at 5 %, when tax is computed, then the tax is Rs 5.00 stored as 5.0000, CGST 2.50 and SGST 2.50, and a total with paise is rounded to the nearest rupee with a round-off line within ± 0.50. |
| AC-BILL-10 | Given 50 invoices finalised in parallel for one GSTIN, when numbers are taken, then they are consecutive with no gap and no duplicate; on 01-04 the next number restarts at 1 for the new financial year with the new year in the prefix. |
| AC-BILL-11 | Given a finalised invoice, when any line or amount change is attempted through the API, then `BILL_INVOICE_FINALISED` is returned (TC-BILL-03). |
| AC-BILL-12 | Given a cashier limit of 10 % or Rs 500, when the cashier gives Rs 600 discount on a Rs 10,000 bill, then Finalise returns `BILL_DISCOUNT_APPROVAL_REQUIRED`; after a supervisor approves the task, finalising with Rs 600 succeeds; the requester approving their own task returns `BILL_SELF_APPROVAL`. |
| AC-BILL-13 | Given a line discount of Rs 100 on an 18 % line of Rs 1,000, when finalised, then taxable value is Rs 900 and tax Rs 162. |
| AC-BILL-14 | Given an invoice of Rs 1,250, when the cashier collects Rs 1,000 cash and Rs 250 UPI with a 12-digit reference, then one receipt with two modes is created, the invoice is `PAID`, and `bill.payment.received.v1` is published once even if the request is retried with the same Idempotency-Key (TC-BILL-06). |
| AC-BILL-15 | Given a patient paid Rs 1,90,000 in cash today, when a further Rs 10,000 cash receipt is attempted, then it is refused with `BILL_CASH_LIMIT`; Rs 10,000 by card is accepted (TC-BILL-04). |
| AC-BILL-16 | Given an invoice finalised today in an open session, when the cashier requests cancel and a supervisor approves, then the invoice is `CANCELLED`, its number is not reused and is listed as cancelled in the day-end; after the session closes the cancel returns `BILL_CANCEL_WINDOW_CLOSED`. |
| AC-BILL-17 | Given a paid tax invoice from yesterday, when a credit note is issued for one line, then it takes the next `CREDIT_NOTE` number of the GSTIN, reverses that line's CGST and SGST exactly, and appears in the GST outward register as a negative entry. |
| AC-BILL-18 | Given a UPI receipt of Rs 600, when a refund of Rs 600 in cash is requested, then it needs supervisor approval; once approved and paid it takes a `REFUND` number and the session's expected cash falls by Rs 600. |
| AC-BILL-19 | Given an OPD visit already invoiced at Rs 500 is transferred to a doctor priced Rs 700, when the transfer event arrives, then a pending line of Rs 200 is created; to a doctor priced Rs 400, a refund request of Rs 100 is raised for approval. |
| AC-BILL-20 | Given a cashier with no open session, when they finalise or collect, then `BILL_SESSION_NOT_OPEN` is returned. |
| AC-BILL-21 | Given expected cash Rs 12,500 and a counted Rs 12,000, when the session is closed, then a reason is required, the session is `PENDING_APPROVAL` until a supervisor (not the cashier) approves, and the day-end shows the variance (TC-BILL-05). |
| AC-BILL-22 | Given the pharmacy calls `POST /api/v1/invoices` twice with the same dispensation id, when processed, then one invoice exists with HSN lines back-calculated from MRP (Rs 105 MRP at 5 % gives taxable Rs 100.00 and tax Rs 5.00). |
| AC-BILL-23 | Given a printed tax invoice, when it is checked, then it shows the facility GSTIN, state code, invoice number of at most 16 characters, date DD-MM-YYYY, SAC/HSN per line, the CGST and SGST split, the total in words in lakh/crore style (e.g. "Rupees One Lakh Twenty-Three Thousand Four Hundred Fifty-Six Only"), and a QR whose public page shows only genuine, facility, number, date and amount. |
| AC-BILL-24 | Given data of tenant A, when a user of tenant B requests any billing resource, then 404 is returned (cross-tenant test on every endpoint). |

## 7. Technical evaluation and architecture
- **Services touched**
  - New billing service in a new repository `arkaa-billing` generated from `arkaa-module-template` (ADR-026, TPL-002), schema `billing_service`, own owner and app roles.
  - Configuration (CORE-011): invoice, bill-of-supply and credit-note series per GST registration per financial year, gap-free; `RECEIPT` and `REFUND` series per facility. CORE-011 today allows a GST registration only on the `INVOICE` series (check `ck_number_series_master__invoice_registration`); CFG-101 extends it to `BILL_OF_SUPPLY` and `CREDIT_NOTE`, with the same gap-free and financial-year rules, and enforces the 16-character limit for these codes. Settings (CORE-009): `bill.discount_limit_percent` 10, `bill.discount_limit_amount` 500, `bill.cash_refund_limit` 5000, `bill.cash_receipt_limit` 200000, `bill.allow_partial_payment` false. Global Indicators (CORE-010): `PAYMENT_MODE`, `DISCOUNT_REASON`, `REVENUE_HEAD`.
  - Organisation (CORE-006): facility state code and GSTIN; GSTIN format and check digit validated there.
  - Workflow hub (CORE-017): human task `BILL_DISCOUNT_APPROVAL` (and `BILL_REFUND_APPROVAL`, `BILL_CANCEL_APPROVAL`, `BILL_SESSION_VARIANCE`) shown in "My Tasks"; billing listens for task completion.
  - Patient (CORE-019) and practitioner (CORE-018, PRC-101): names for print through their `-api` clients.
  - Document (CORE-014): templates of 4.10, rendering and QR verification; amount-in-words helper in the shared kernel (Indian system).
  - Audit (CORE-012): every money operation and reprint audited (BR-BILL-09).
- **New tables (migration folder `db/migration/billing_service/`)**: `bill_tax_category`, `bill_service`, `bill_tariff`, `bill_tariff_rate`, `bill_charge`, `bill_invoice`, `bill_invoice_line`, `bill_receipt`, `bill_receipt_payment`, `bill_credit_note`, `bill_credit_note_line`, `bill_refund`, `bill_discount_request`, `bill_cashier_session`, plus `outbox_event` and `inbox_event` from the template. Every business table carries `id uuid v7`, `tenant_id`, `facility_id`, the audit columns (`created_at`, `created_by`, `updated_at`, `updated_by`), the soft-delete columns `deleted_at timestamptz NULL` and `deleted_by uuid NULL` with `CONSTRAINT ck_<table>__deleted_consistency CHECK ((deleted_at IS NULL) = (deleted_by IS NULL))` (database standard 03 §4), `version`, and RLS policy `rls_<table>__tenant_isolation`; per-tenant unique keys are partial indexes `WHERE deleted_at IS NULL`. Soft delete is used only on masters (tax categories, services, tariffs). Financial records (`bill_charge`, `bill_invoice`, `bill_invoice_line`, `bill_receipt`, `bill_receipt_payment`, `bill_credit_note`, `bill_credit_note_line`, `bill_refund`, `bill_discount_request`, `bill_cashier_session`) carry the same columns but are never deleted: a trigger refuses `DELETE` and any update that sets `deleted_at` on them, so the columns stay null; corrections are made by cancellation, credit note or refund. Money columns `numeric(19,4)`; rates `numeric(5,2)`. Constraints: unique (tenant_id, supplier_gstin, financial_year, document_type, invoice_no); unique (tenant_id, source_type, source_ref, service_code) on charges from events; check `net_amount = taxable_amount + cgst_amount + sgst_amount + igst_amount + round_off`. A trigger refuses updates to finalised invoices and lines except status, paid amount and cancellation fields. Indexes: `(tenant_id, facility_id, patient_id, status)` on charges for the desk, `(tenant_id, facility_id, invoice_date)` for day-end and the register.
- **API (contract first in `arkaa-billing/contracts/openapi.yaml`, `/api/v1/<resource>`; every write takes `Idempotency-Key`, every update `If-Match`)**
  - Masters: `GET|POST /api/v1/tax-categories`, `POST /api/v1/tax-categories/{code}/versions`; `GET|POST /api/v1/billing-services`, `PUT /api/v1/billing-services/{code}`, `POST /api/v1/billing-services/imports`; `GET /api/v1/tariffs?facilityId&date`, `PUT /api/v1/tariffs/{tariffId}/rates`, `POST /api/v1/tariffs/{tariffId}/revisions` `{percent, effectiveFrom, serviceCodes?}`; `GET /api/v1/prices?facilityId&serviceCode&practitionerId&date`.
  - Charges: `GET /api/v1/charges?patientId&facilityId&status`, `POST /api/v1/charges` (manual), `DELETE /api/v1/charges/{id}` (manual, pending only); `GET /api/v1/billing-queue?facilityId` (patients waiting to pay).
  - Invoices: `POST /api/v1/invoices` `{patientId, chargeIds[], lineDiscounts[], billDiscount?, discountRequestId?}` or `{source: PHARMACY, sourceRef, billTo, lines[]}` → `201 FINALISED`; `POST /api/v1/invoices/preview` (tax computed, nothing saved); `GET /api/v1/invoices?…`, `GET /api/v1/invoices/{id}`; `POST /api/v1/invoices/{id}/cancel-requests`.
  - Money: `POST /api/v1/receipts`; `POST /api/v1/credit-notes`; `POST /api/v1/refunds`, `POST /api/v1/refunds/{id}/pay`; `POST /api/v1/discount-requests`.
  - Sessions and reports: `POST /api/v1/cashier-sessions`, `POST /api/v1/cashier-sessions/{id}/close`, `GET /api/v1/cashier-sessions/current`; `GET /api/v1/reports/day-end?facilityId&date`; `GET /api/v1/reports/gst-outward?gstin&from&to` (CSV).
  - Documents: `POST /api/v1/invoices/{id}/documents`, `POST /api/v1/receipts/{id}/documents` `{reasonCode?}` → `{documentId, downloadUrl}`.
- **Events (AsyncAPI in `arkaa-billing/contracts/asyncapi.yaml`, transactional outbox)**: publishes `bill.invoice.finalised.v1` `{invoiceId, documentType, invoiceNo, facilityId, patientId?, sourceType, sourceRef?, netAmount, taxAmount}`, `bill.invoice.cancelled.v1`, `bill.payment.received.v1` `{receiptId, invoiceId, amount, modes[], balanceDue}`, `bill.credit-note.issued.v1`, `bill.refund.paid.v1`, `bill.discount.requested.v1`, `bill.session.closed.v1`. Consumes `pat.patient.registered.v1`, `opd.visit.started.v1`, `opd.visit.transferred.v1`, `opd.visit.cancelled.v1` and the workflow hub task-completed event; every consumer is idempotent through the inbox table.
- **Reuse of Phase 0**: number series with gap-free financial-year invoice numbering per GSTIN (only extended), settings, Global Indicators, facility GSTIN and state, workflow human tasks and "My Tasks", document rendering and QR verification, audit, outbox and relay, RLS base, gateway routing, web shell, component kit, patient banner and selector.
- **Risks**: wrong GST treatment (rates and exemptions are data confirmed by the tax adviser, not code; every invoice copies the rate it used); number gaps under failure (number taken in the same transaction as the invoice insert through the gap-free series; a failed transaction rolls back the number); concurrency on the cash session and invoice payment (row lock on the invoice, optimistic version on the session); approval delay at a busy desk (limits are settings; approver sees the task live); rounding drift between lines and totals (one rounding rule in one shared class with property-based tests); legal rules changing (cash limit and thresholds are settings).
- **Alternatives considered**: computing GST in the web screen (rejected: tax must be computed once on the server and stored); one number series for all documents (rejected: bills of supply and credit notes need their own consecutive series under the CGST Rules); place of supply from the patient's home state (rejected for health services performed at the facility, see "Place of supply"); billing inside the OPD service (rejected: pharmacy and later IPD bill through the same desk and the same numbering, and billing is licensed separately); pharmacy keeping its own invoice numbering (rejected: one gap-free series per GSTIN is simpler to audit and file).

## 8. Stories
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| CFG-101 | Number series: GST-registration series for bills of supply and credit notes | arkaa-platform | S | squad:beta | CORE-011 |
| BILL-101 | Billing masters: tax categories, services with SAC/HSN, facility tariffs with doctor prices | arkaa-billing (new) | M | squad:beta | CORE-009, CORE-010, PRC-101, repository created (Q1) |
| BILL-102 | Billing service: automatic charges, GST invoice and bill of supply, receipts, discounts with approval, cancel, credit note, refund, cash session, day-end, GST register | arkaa-billing (new) | L | squad:beta | BILL-101, CFG-101, CORE-017, OPD-101 |
| BILL-103 | Billing screens: masters, tariff, cashier desk, collect, bill search, refunds, cash session and day-end (with design mock-ups for approval first) | arkaa-web | M | squad:alpha | BILL-102, PAT-102 |

Why four: the number series change belongs to the platform repository and cannot sit in the new billing repository; the masters are a separate medium story because every billing step needs prices and tax categories first and they can be built and reviewed while OPD is still in progress; the billing service is one data model (large, but splitting it would only add hand-offs); the screens are one medium story for the web squad.

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | Create `arkaa-billing` from the module template? | Yes, when this specification is approved. |
| Q2 | GST treatment: health care services by a clinical establishment are exempt (Notification 12/2017-CT(Rate)); medicines sold to OP patients are taxable at their HSN rate. Confirm rates are kept per service in the tax category master (no rate in code) and the hospital's tax adviser confirms the seeded defaults, including whether the registration fee is part of the exempt health care service. | Yes; seed `REG_FEE` and consultations as `EXEMPT_HEALTHCARE` under SAC 9993; tax adviser signs off before go-live. |
| Q3 | An invoice with only exempt lines is a "bill of supply"; an invoice with taxable and exempt lines is an "invoice-cum-bill of supply". Two series per GST registration (`INVOICE`, `BILL_OF_SUPPLY`), both gap-free per financial year? | Yes; needs CFG-101. Credit notes get a third series `CREDIT_NOTE`. |
| Q4 | Cashier discount limit default? | 10 % or Rs 500, whichever is lower; above goes to approval; limits are facility settings. |
| Q5 | Rounding: tax per line to 2 decimals, invoice total to the nearest rupee with a round-off line? | Yes. |
| Q6 | Refund modes and limits? | Same mode as the receipt by default; cash refund of a card or UPI payment, or any cash refund above Rs 5,000, needs supervisor approval. |
| Q7 | Place of supply: treat every Phase 1 OP service and counter sale as supplied in the facility's state (CGST + SGST), regardless of the patient's home state? | Yes, per the place-of-supply rules for services performed in person and goods delivered at the counter; tax adviser confirms. IGST path kept for later modules. |
| Q8 | Facilities without a GST registration (a clinic giving only exempt services need not register): bill them on a plain facility series `OP_BILL` with no tax, and block taxable items there? | Yes. |
| Q9 | Invoice cancellation: allow same-day cancel with approval while the session is open, and credit notes after that? | Yes. |
| Q10 | Partial payment of OP bills (patient pays part now)? | Off in Phase 1 (setting `bill.allow_partial_payment`); credit to patients belongs with IP and corporate billing. |

### Decisions (owner-delegated, conservative, 24 Dec 2026; for the owner's later review)
- Q1: the `arkaa-billing` repository is needed; creating it is an owner action. BILL-101 and BILL-102 stay blocked until it exists.
- Q2: rates live only in the tax category master; seeded defaults are marked unconfirmed and no invoice can be issued until the hospital's tax adviser confirms them in the master (including the registration fee treatment).
- Q3: separate gap-free `INVOICE`, `BILL_OF_SUPPLY` and `CREDIT_NOTE` series per GST registration and financial year (CFG-101).
- Q4: cashier limit 10 % or Rs 500, whichever is lower; above needs approval; facility setting.
- Q5: tax per line to 2 decimals; invoice total to the nearest rupee with a round-off line.
- Q6: refund in the receipt's mode by default; cash refund of a card or UPI payment, or any cash refund above Rs 5,000, needs supervisor approval.
- Q7: Phase 1 OP services and counter sales use the facility's state (CGST + SGST); the tax adviser confirms before go-live.
- Q8: facilities without a GST registration bill on `OP_BILL` with no tax and cannot bill taxable items.
- Q9: same-day cancel with approval while the session is open; credit note after that.
- Q10: no partial payment in Phase 1.
