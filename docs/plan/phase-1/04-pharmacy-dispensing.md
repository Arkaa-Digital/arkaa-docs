# Phase 1 feature 4 - Pharmacy dispensing

Status: problem, scope, story outline and open questions written; remaining sections to be completed in later runs. Source rules: module spec PHM ([specs-5](../../specs/specs-5-pharmacy-supply.md)).

## 1. Problem statement
- **Who:** pharmacists at the hospital pharmacy counter, doctors whose prescriptions are dispensed, patients buying medicines.
- **What hurts today:** prescriptions are re-typed, expired or near-expiry batches are sold first, stock on the screen does not match the shelf, and GST on medicines is computed by hand.
- **Outcome wanted:** the doctor's prescription appears at the counter, the system picks the earliest-expiry batch, the bill carries HSN and GST per batch, stock drops on dispense and returns put it back.

## 2. Scope
**In scope:** medicine master (generic, brand, form, strength, HSN, GST rate, schedule H / H1 / X flag, unit and pack), stock per facility store by batch, expiry and MRP, opening stock import, dispense against an OPD prescription or a counter sale (walk-in with name and mobile), earliest-expiry-first batch selection with override and reason, block of expired batches, pharmacy bill through billing, sales return within a set number of days, Schedule H1 register entries.
**Out of scope:** purchase orders, goods receipt from suppliers, inter-store transfers, IPD indents, narcotics (Schedule X) dispensing, substitution rules beyond same generic and strength.

## 3-7. Description, field-level data, screens, acceptance criteria, technical evaluation
To be completed in a later run.

## 8. Stories (outline)
| ID | Title | Repo | Size | Squad | Depends on |
|---|---|---|---|---|---|
| PHM-101 | Medicine master and batch stock with opening stock import | arkaa-pharmacy (new) | M | squad:beta | CORE-010, TPL-002 |
| PHM-102 | Dispensing service: prescription and counter sale, FEFO, returns, H1 register | arkaa-pharmacy (new) | M | squad:beta | PHM-101, OPD-101, BILL-102 |
| PHM-103 | Pharmacy screens: medicine master, stock view, dispense counter, returns | arkaa-web | M | squad:alpha | PHM-102, PAT-102 |

## 9. Open questions (owner)
| # | Question | Recommended answer |
|---|---|---|
| Q1 | Create `arkaa-pharmacy` from the module template? | Yes. |
| Q2 | Selling price: MRP inclusive of GST (retail practice) or price plus GST? | MRP inclusive of GST; tax back-calculated per line and shown on the bill. |
| Q3 | Without purchase and goods receipt in Phase 1, is stock loaded only by opening-stock import and manual adjustment with approval? | Yes. |
| Q4 | Sales return window and conditions? | 7 days, same batch, unopened strips only, pharmacist approval; Schedule H1 and cold-chain items not returnable. |
| Q5 | Is a prescription mandatory for Schedule H / H1 items on counter sales? | Yes; counter sale of these items needs the prescriber name and registration number recorded. |
