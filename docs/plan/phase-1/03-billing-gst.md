# Phase 1 feature 3 - Billing with GST

Status: problem, scope, story outline and open questions written; remaining sections to be completed in the next runs. Source rules: module spec BILL ([specs-6](../../specs/specs-6-revenue-cycle.md)), HLD section 5 (GST), CORE-011 invoice series.

## 1. Problem statement
- **Who:** cashiers and billing staff, accounts, the hospital's auditor.
- **What hurts today:** charges are typed by hand, GST is computed wrongly or not split, invoice numbers have gaps, cancellations leave no trail and the day-end cash does not match.
- **Outcome wanted:** registration and consultation charges arrive automatically, every invoice carries HSN/SAC and the correct CGST + SGST or IGST split, invoice numbers run gap-free per GST registration per financial year, every rupee received or refunded has a receipt, and the day-end summary matches the drawer.

## 2. Scope
**In scope:** service and tariff master (price per service, SAC/HSN, GST rate, exempt flag), charges from registration and OPD events (`pat.patient.registered.v1`, `opd.visit.started.v1`, `opd.visit.transferred.v1`, `opd.visit.cancelled.v1`), OP invoice with GST split by place of supply (facility state vs patient state), discount with reason and cashier limit, receipts (cash, card, UPI, multiple modes), advance not included, invoice cancel with approval and credit note, refund with approval, day-end collection summary per cashier, invoice and receipt print with QR, amounts in INR `numeric(19,4)` shown with Indian grouping.
**Out of scope:** GST e-invoice (IRN) with the IRP, insurance / TPA / PM-JAY billing, IPD running bills and deposits, packages, online payment gateway, accounting export.

## 3-7. Description, field-level data, screens, acceptance criteria, technical evaluation
To be completed in a later run.

## 8. Stories (outline)
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| BILL-101 | Service and tariff master with SAC/HSN and GST rate | arkaa-billing (new) | M | squad:beta | CORE-010, CORE-011 |
| BILL-102 | Billing service: charges, GST invoice, receipts, cancel, refund, day-end | arkaa-billing (new) | L | squad:beta | BILL-101, PAT-101, OPD-101 |
| BILL-103 | Billing screens: tariff master, cashier desk, invoice and receipt print, day-end | arkaa-web | M | squad:alpha | BILL-102, PAT-102 |

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | Create `arkaa-billing` from the module template? | Yes. |
| Q2 | GST treatment of healthcare services: clinical services by a clinical establishment are exempt (SAC 9993, Notification 12/2017-CT(Rate)); room rent above Rs 5,000 per day and non-clinical items are taxable. Confirm the tariff carries the rate per service and the hospital's tax adviser sets it? | Yes: rate per service in the tariff master, no rate hard-coded; owner's tax adviser confirms the seeded defaults. |
| Q3 | Is an exempt-only bill a "bill of supply" rather than a "tax invoice", with its own number series? | Yes: two series per GST registration (`INVOICE` and `BILL_OF_SUPPLY`), both gap-free per financial year. Needs a small CORE-011 extension. |
| Q4 | Cashier discount limit default? | 10 % or Rs 500, whichever is lower; above goes to approval (workflow task). |
| Q5 | Rounding: invoice total to the nearest rupee with a round-off line? | Yes, round-off line, tax computed per line to 2 decimals and stored at 4. |
| Q6 | Refund modes: same mode as receipt only? | Same mode by default; cash refund of card or UPI payments needs approval. |
