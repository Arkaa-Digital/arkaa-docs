# Arkaa HMS — Module Specs 6: Revenue Cycle

Dec 4, 2026 · @Pramod

How the hospital gets paid: charges captured from clinical events, bills and receipts, deposits and refunds, packages, cashless insurance under IRDAI timelines, government schemes, accounts and charitable funds. Specs 1 template; fields in the Data Dictionary.

## BILL — Billing and revenue cycle

Service and tariff masters, packages, automatic charge capture from clinical events, OP and IP bills, receipts with split payment modes, deposits, refunds and credit notes, discount approvals, cashier sessions and day-end, doctor revenue share, unbilled-services control, POS and payment gateway. Service billing-service, schema billingservice. Phase 1.

### Screens

| Code     | Screen                           | Users                               | What they do                                                                                                         |
|----------|----------------------------------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| BILL-S01 | Payment Collection               | Cashiers                            | Collect against bills or deposits; split modes (cash, card, UPI, NEFT, cheque, wallet); receipt                      |
| BILL-S02 | OP Bill                          | Cashiers                            | OP services and consultation; payer price; discounts; finalise and collect                                           |
| BILL-S03 | IP Running Bill                  | Billing executives                  | Live charges by date and category, deposit balance, package utilisation, estimates vs actual                         |
| BILL-S04 | IP Final Bill                    | Billing executives, billing manager | Review, package adjustments, discounts, payer split (patient vs insurer), finalise, approve                          |
| BILL-S05 | Bill Search and Reprint          | Billing staff                       | Search by bill no., UHID, date, status; duplicate print                                                              |
| BILL-S06 | Deposits and Advances            | Cashiers                            | Collect, transfer between encounters, adjust against final bill, refund balance                                      |
| BILL-S07 | Refunds and Credit Notes         | Billing manager                     | Refund requests with approval; credit notes against finalised invoices (GST)                                         |
| BILL-S08 | Package Master                   | Billing manager                     | Packages with included services and limits, LOS, room category, exclusions, over-limit rules                         |
| BILL-S09 | Price Lists / Tariffs            | Billing manager                     | Tariffs per payer (cash, corporate, TPA, scheme) and room class; effective dates; bulk % revisions                   |
| BILL-S10 | Service Master                   | Billing manager                     | Billable services, department, revenue head, SAC/HSN, tax category, doctor share eligibility                         |
| BILL-S11 | Tax Categories                   | Finance                             | GST rates and exemptions (healthcare services exempt; room rent above threshold, pharmacy and certain items taxable) |
| BILL-S12 | Discount Approval Queue          | Approvers                           | Pending discount requests with bill context; approve/reject                                                          |
| BILL-S13 | Cash Session and Day-end         | Cashiers, accounts                  | Open/close session with denomination count, mode-wise totals, handover, variance                                     |
| BILL-S14 | Doctor Share and Payouts         | Accounts                            | Rules per doctor/service (% or fixed, on collection or billing), monthly statement, TDS                              |
| BILL-S15 | Unbilled Services Report         | Billing manager                     | Clinical events without charges (orders completed, OT, consumables) for revenue leakage control                      |
| BILL-S16 | POS Terminal and Payment Gateway | Tenant admin                        | Configure POS devices and gateway; reconciliation                                                                    |

### Workflows

**Charge capture (no manual entry for clinical services)**

1.  Clinical events (order placed/completed, bed day, medication issued, OT case, diet) arrive by event.

2.  BILL finds the service and the price for the encounter's payer and room class on that date.

3.  Package check: if the encounter has a package, covered services are posted at zero within limits; excess posts as "over package".

4.  Charge line created (DRAFT on IP running bill or immediately billable on OP).

**IP final bill**

1.  D-1: billing reviews running bill and unbilled services report; resolves gaps.

2.  On discharge order: final bill generated; payer split computed (insurer share per approval, co-pay, non-payables).

3.  Discounts above cashier limit go to the queue (HUB workflow).

4.  Finalise: invoice number (gap-free), GST computed for taxable lines, deposits adjusted.

5.  Approve (billing manager) for IP; settle balance or refund excess deposit; bill.final-bill.settled.v1 closes the billing lane.

**Day-end**

Cashier closes session with counted cash; system compares mode-wise totals (cash, card from POS, UPI from gateway); variance requires reason; supervisor approves; FIN receives the day's summary.

### Business rules

- **BR-BILL-01** Price = tariff of encounter payer + room class + date; if no payer tariff, cash tariff with flag.

- **BR-BILL-02** Invoice numbers gap-free per facility and FY (NUM); finalised invoices are never edited — corrections via credit note or cancel and rebill with reason.

- **BR-BILL-03** Discount limits by user/role (IAM); above limit requires approval; no self-approval.

- **BR-BILL-04** GST: healthcare services by clinical establishments exempt; room rent (non-ICU) above ₹5,000/day taxable per current notification (configured in tax categories, not code); pharmacy per HSN rate.

- **BR-BILL-05** Refunds go back in the original mode where possible; cash refund above cfg:bill.cash_refund_limit needs approval.

- **BR-BILL-06** Cash receipts above ₹1,99,999 from one person per day/event are refused (Income Tax s.269ST); PAN required above ₹50,000 cash where applicable per policy.

- **BR-BILL-07** Package over-limit and exclusions are clearly shown before finalisation.

- **BR-BILL-08** Doctor share computed on collection by default; reversals when bills are cancelled.

- **BR-BILL-09** Every money operation is idempotent (Idempotency-Key) and audited.

- **BR-BILL-10** Bills cannot finalise while unbilled completed orders exist for the encounter (warning with override permission).

### Data and events

Tables: service_master, tax_category_master, tariff_master, tariff_rate, package_master, charge_line, invoice, deposit_account, receipt, receipt_payment_mode, refund, credit_note, discount_request, cashier_session, doctor_share.

Lifecycle: invoice DRAFT → FINALISED → APPROVED (IP) → SUBMITTED (to payer); DRAFT/FINALISED → CANCELLED.

Publishes bill.invoice.finalised.v1, bill.payment.received.v1, bill.final-bill.settled.v1, bill.discount.requested.v1, bill.refund.paid.v1. Consumes ord.\*, ipd.\*, phr.dispensation.completed.v1, phr.return.accepted.v1, nur.medication.administered.v1, ot.case.completed.v1, ins.\*-auth.approved.v1.

### Reports and KPIs

Collections by mode/cashier/day, revenue by department/doctor/service, discounts by reason and approver, refunds, outstanding by payer, unbilled leakage, average revenue per bed day (ARPOB), IP bill TAT, GST outward register.

### Edge cases

- Price change mid-stay: charges use the price on the service date; packages keep the price on admission date.

- Payer changes from cash to insurance mid-stay: repricing of unbilled lines; deposits kept.

- Card payment declined after receipt printed: receipt voided automatically from gateway callback; cashier alerted.

- Bill for deceased patient: settles with next of kin; refunds to the depositor.

### Acceptance tests

| ID         | Given / When / Then                                                                                                                  |
|------------|--------------------------------------------------------------------------------------------------------------------------------------|
| TC-BILL-01 | Given a completed CBC order for a TPA patient, when the event arrives, then a charge at the TPA tariff appears without manual entry. |
| TC-BILL-02 | Given a package with 3 included days, when the stay is 5 days, then 2 days post as over-package.                                     |
| TC-BILL-03 | Given a finalised invoice, when an edit is attempted, then it is refused and a credit note is offered.                               |
| TC-BILL-04 | Given ₹2,50,000 cash from one patient in a day, when receipting, then the receipt is refused under s.269ST.                          |
| TC-BILL-05 | Given a cashier session with ₹500 short, when closing, then a reason and supervisor approval are required.                           |
| TC-BILL-06 | Given a payment retried with the same Idempotency-Key, when processed, then only one receipt exists.                                 |
| TC-BILL-07 | Given a room at ₹6,000/day non-ICU, when billed, then GST applies per the configured tax category.                                   |

## INS — Insurance, TPA and government schemes

Cashless and reimbursement insurance: coverage capture, pre-authorisation, enhancements, final authorisation, claim submission (NHCX or payer portals), settlement and deductions, plus PM-JAY and state scheme cases. Tracks the IRDAI timelines: decision on cashless pre-auth within 1 hour and final discharge authorisation within 3 hours of the hospital's request. Service insurance-service, schema insuranceservice. Phase 1.

### Screens

| Code    | Screen                      | Users                      | What they do                                                                                           |
|---------|-----------------------------|----------------------------|--------------------------------------------------------------------------------------------------------|
| INS-S01 | Coverage Capture            | Insurance desk             | Payer, TPA, policy, member id, sum insured, balance, co-pay, room rent limits, card/e-card upload      |
| INS-S02 | Pre-auth Builder            | Insurance desk             | Pre-auth form from EMR data (diagnosis, plan, estimate, documents); AI clinical summary option; submit |
| INS-S03 | Cashless Case Board         | Insurance desk, management | All active cases with status, approved amount, clocks (1 h / 3 h), queries pending                     |
| INS-S04 | Final Authorisation         | Insurance desk             | Final bill + discharge summary + documents sent; approved amount; patient payable                      |
| INS-S05 | Claim Submission            | Claims team                | Claim packet (bills, reports, summary, approvals); submit; acknowledgment                              |
| INS-S06 | Settlement and Deductions   | Claims team, accounts      | Payment received (UTR), deductions with reasons, short-payment follow-up, write-off approval           |
| INS-S07 | PM-JAY / State Scheme Cases | Arogya Mitra, scheme desk  | Beneficiary verification, package selection (HBP), pre-auth, claims on scheme portal (TMS)             |
| INS-S08 | Payer and TPA Master        | Billing manager            | Payers, TPAs, contracts, tariffs, document checklists, NHCX ids, submission channels                   |

### Workflows

**Cashless admission**

1.  Coverage captured and verified (eligibility check via NHCX coverage eligibility or portal).

2.  Pre-auth prepared from clinical data and estimate; submitted (ins.preauth.submitted.v1); 1-hour clock starts.

3.  Payer responds: approved, partial, query, rejected. Queries are answered from the case board; each response restarts tracking with history.

4.  During stay: enhancement requests when the running bill nears the approved amount (cfg:ins.enhancement_trigger_pct, default 80%).

5.  Discharge: final bill and summary sent for final authorisation (ins.final-auth.requested.v1); 3-hour clock starts; board shows time remaining.

6.  Approval: insurer share, patient share (co-pay, non-payables, deductions) computed in BILL; patient settles their share; discharge completes.

7.  Claim packet submitted within payer timeline; settlement recorded with deductions; reasons coded for analysis.

### Business rules

- **BR-INS-01** Pre-auth decision clock: 1 hour from submission; final authorisation: 3 hours from request. Breaches are recorded and reported; per IRDAI, delays beyond 3 hours mean any extra charge for the delay is borne by the insurer — the system records the evidence (timestamps).

- **BR-INS-02** Approved amount caps the insurer share; excess moves to patient payable with an itemised explanation.

- **BR-INS-03** Room rent eligibility (policy limit) drives proportionate deduction calculation and is shown at admission to avoid surprises.

- **BR-INS-04** Mandatory documents per payer checklist must be attached before submission.

- **BR-INS-05** Scheme cases (PM-JAY): only HBP packages; no extra charge to beneficiaries for covered services.

- **BR-INS-06** Claim submission deadline per payer contract (e.g. 15–30 days after discharge); alerts at 5 days before.

- **BR-INS-07** Write-offs of deductions above cfg:ins.writeoff_limit need finance approval.

### Data and events

Tables: payer_master, coverage, preauth, enhancement, final_authorisation, claim, claim_deduction. Lifecycles: pre-auth DRAFT → SUBMITTED → APPROVED / PARTIAL / REJECTED / QUERY; final authorisation REQUESTED → APPROVED / PARTIAL / REJECTED; claim SUBMITTED → ACKNOWLEDGED → SETTLED / SHORT_SETTLED / REJECTED.

Publishes ins.preauth.submitted.v1, ins.preauth.approved.v1, ins.final-auth.requested.v1, ins.final-auth.approved.v1, ins.claim.settled.v1. Consumes ipd.admission.created.v1, ipd.discharge.ordered.v1, bill.invoice.finalised.v1.

### Integrations

NHCX (FHIR-based claims exchange) where payer is onboarded; TPA portals via HUB connectors or manual upload; PM-JAY TMS (manual or integration as permitted); AIG for clinical summaries.

### Reports and KPIs

Pre-auth TAT vs 1 h, final auth TAT vs 3 h, approval rate, query rate per payer, deduction % and top reasons, days sales outstanding by payer, claim submission TAT, rejected claims.

### Acceptance tests

| ID        | Given / When / Then                                                                                                               |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------|
| TC-INS-01 | Given a pre-auth submitted at 10:00, when no response by 11:00, then the case board shows breach and records the timestamp.       |
| TC-INS-02 | Given an approved amount ₹1,00,000 and bill ₹1,20,000, when final bill splits, then ₹20,000 is patient payable with items listed. |
| TC-INS-03 | Given the running bill at 80% of approval, when the threshold passes, then an enhancement task is created.                        |
| TC-INS-04 | Given a missing mandatory document, when submitting, then submission is blocked with the list.                                    |
| TC-INS-05 | Given a settlement with deductions, when recorded, then each deduction has a coded reason and the balance moves to follow-up.     |

## FIN — Finance and accounts

General ledger fed automatically from billing, pharmacy, purchase and payroll; receivables by payer, payables, bank reconciliation, day book, statements (trial balance, P&L, balance sheet), GST reports, fixed assets and depreciation, and export to Tally or SAP for hospitals that keep their books there. Service finance-service, schema financeservice. Phase 3.

### Screens

| Code    | Screen                            | Users                   | What they do                                                                               |
|---------|-----------------------------------|-------------------------|--------------------------------------------------------------------------------------------|
| FIN-S01 | Journals and Ledgers              | Accountants             | Chart of accounts, auto and manual journals, ledger view, period close                     |
| FIN-S02 | Receivables by Payer              | Accounts, claims team   | Outstanding by payer and ageing; receipts matching; follow-up                              |
| FIN-S03 | Bank Reconciliation               | Accountants             | Import bank statements, auto-match receipts/payments (UTR, amount, date), manual match     |
| FIN-S04 | Day Book and Cash Flow            | Accountants, management | Daily transactions, cash and bank position                                                 |
| FIN-S05 | Trial Balance, P&L, Balance Sheet | Finance head            | Statements by facility, cost centre and period                                             |
| FIN-S06 | GST Reports                       | Accountants             | Outward (GSTR-1 data), inward ITC, HSN summary, reconciliation with e-invoices             |
| FIN-S07 | Fixed Assets and Depreciation     | Accountants             | Asset register (from BME/INV), depreciation (SLM/WDV, Companies Act and IT Act), disposals |
| FIN-S08 | Tally and SAP Export              | Accountants             | Voucher export in Tally XML / SAP formats with mapping, export log                         |

### Workflows

1.  Posting rules map business events to journal entries (e.g. bill.invoice.finalised.v1 → Dr Patient/Payer receivable, Cr Revenue by department, Cr GST output).

2.  Postings are created automatically and summarised per day where configured.

3.  Month close: reconcile banks, receivables and payables; lock the period; adjustments only by journal in an open period.

### Business rules

- **BR-FIN-01** Every automatic journal traces back to its source document.

- **BR-FIN-02** Debits equal credits for every journal; unbalanced journals are refused.

- **BR-FIN-03** Closed periods are locked; reopening needs finance head approval.

- **BR-FIN-04** Exported vouchers are marked and never exported twice.

### Data and events

Tables (outline): ledger_account, journal_entry, bank_reconciliation, fixed_asset, depreciation_run. Consumes bill.\*, phr.\*, inv.grn.posted.v1, ins.claim.settled.v1, hr.payroll.posted.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                                               |
|-----------|-------------------------------------------------------------------------------------------------------------------|
| TC-FIN-01 | Given a finalised invoice, when posted, then a balanced journal with revenue by department and GST output exists. |
| TC-FIN-02 | Given a closed March period, when a journal dated March is entered, then it is refused.                           |
| TC-FIN-03 | Given a bank statement line with a matching UTR, when imported, then it auto-matches the receipt.                 |
| TC-FIN-04 | Given vouchers exported to Tally, when export runs again, then the same vouchers are not repeated.                |

## GRT — Grants and funds

Charitable funds, government grants and CSR funds that pay part of a patient's bill: fund master with eligibility and limits, application to bills with approvals, and utilisation reports for donors and auditors. Service grant-service, schema grantservice. Phase 3. Requires BILL.

### Screens

| Code    | Screen                   | Users                          | What they do                                                                                                                                        |
|---------|--------------------------|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| GRT-S01 | Grant and Fund Master    | Finance, medical social worker | Fund name, source (donor, CSR, government), total, balance, validity, eligibility rules (income, disease, age), per-patient cap, documents required |
| GRT-S02 | Apply Grant to Bill      | Medical social worker, billing | Assess eligibility, attach documents, request allocation, approval, apply to invoice as a payer share                                               |
| GRT-S03 | Grant Utilisation Report | Finance, donors                | Utilisation by fund, patient (masked for donors), diagnosis, period; balance                                                                        |

### Workflows

1.  Social worker assesses the patient (income proof, diagnosis) against fund rules.

2.  Allocation request with amount; approval by fund committee (HUB) within limits.

3.  Approved amount applied to the bill as a separate payer line; patient pays the rest.

4.  Fund balance reduces; utilisation report updates; FIN posts the fund liability movement.

### Business rules

- **BR-GRT-01** Allocation cannot exceed fund balance or per-patient cap.

- **BR-GRT-02** Expired funds cannot be allocated; unused commitments released on bill cancellation.

- **BR-GRT-03** Donor reports never show patient identity unless consent is recorded.

### Data and events

Tables: grant_fund, grant_allocation; outline grant_utilisation_report. Publishes grt.allocation.approved.v1. Consumes bill.invoice.finalised.v1, bill.invoice.cancelled.v1.

### Acceptance tests

| ID        | Given / When / Then                                                                               |
|-----------|---------------------------------------------------------------------------------------------------|
| TC-GRT-01 | Given a fund balance ₹50,000, when ₹60,000 is requested, then it is refused.                      |
| TC-GRT-02 | Given an approved allocation, when the bill is cancelled, then the amount returns to the fund.    |
| TC-GRT-03 | Given a donor utilisation report, when generated, then patient names are masked unless consented. |
