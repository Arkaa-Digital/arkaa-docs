# 13. Module catalogue

29 sellable modules sit on Core. Each entry below is the contract for that module's repo: what it does, what it owns, what it emits and listens to, what it needs, and the Indian rules it must meet. Field-level detail goes in the module's spec/ folder, seeded from v1 where v1 covered it.

### 13.1 Registry

| Code | Module                        | Group        | Requires (besides Core) | Works better with    | Phase        |
|------|-------------------------------|--------------|-------------------------|----------------------|--------------|
| APT  | Appointments & Queue          | Front office | —                       | OPD, Telemedicine    | 1            |
| OPD  | Outpatient                    | Front office | —                       | APT, EMR, BILL       | 1            |
| IPD  | Inpatient / ADT & Bed         | Front office | —                       | EMR, NUR, BILL, INS  | 1            |
| ER   | Emergency & MLC               | Front office | —                       | IPD, EMR             | 2            |
| EMR  | Clinical Records & Orders     | Clinical     | —                       | LAB, RAD, PHR        | 1            |
| NUR  | Nursing & eMAR                | Clinical     | IPD                     | PHR, EMR             | 2            |
| OT   | Operation Theatre             | Clinical     | IPD                     | CSSD, INV, BILL      | 3            |
| ICU  | Critical Care                 | Clinical     | IPD, NUR                | LAB                  | 3            |
| DCU  | Day Care & Dialysis           | Clinical     | —                       | BILL                 | 3            |
| MRD  | Medical Records & Coding      | Clinical     | —                       | IPD, EMR             | 2            |
| LAB  | Laboratory (LIS)              | Diagnostics  | —                       | EMR, BILL            | 2            |
| RAD  | Radiology (RIS + PACS bridge) | Diagnostics  | —                       | EMR, BILL            | 3            |
| BBK  | Blood Bank & Transfusion      | Diagnostics  | —                       | LAB, OT              | 3            |
| PHR  | Pharmacy (OP + IP)            | Supply       | —                       | EMR, INV, BILL       | 1            |
| INV  | Inventory & Procurement       | Supply       | —                       | PHR, OT, FIN         | 2            |
| CSSD | Sterile Supply                | Supply       | —                       | OT, INV              | 3            |
| DIET | Diet & Kitchen                | Supply       | IPD                     | NUR                  | 3            |
| BME  | Assets & Biomedical           | Supply       | —                       | INV                  | 4            |
| BILL | Billing & Revenue Cycle       | Revenue      | —                       | All clinical modules | 1            |
| INS  | Insurance, TPA & Schemes      | Revenue      | BILL                    | IPD, NHCX via ABDM   | 1            |
| FIN  | Finance & Accounts            | Revenue      | BILL                    | INV, HR              | 3            |
| HR   | HR, Payroll & Roster          | People       | —                       | FIN                  | 2            |
| CRM  | Patient Engagement & Feedback | Engagement   | —                       | APT, BILL            | 3            |
| PRT  | Patient Portal & App          | Engagement   | —                       | APT, LAB, BILL       | 3            |
| TEL  | Telemedicine                  | Engagement   | APT                     | EMR, PHR, BILL       | 3            |
| ABDM | ABDM HIP/HIU & DHIS reporting | Interop      | —                       | All clinical modules | 2            |
| QLT  | Quality, Incidents & NABH     | Intelligence | —                       | All                  | 2            |
| RPT  | Reports & Dashboards          | Intelligence | —                       | All                  | 1 (basic), 2 |
| AMB  | Ambulance & Transport         | Operations   | —                       | ER                   | 4            |

Housekeeping, laundry, linen and facility tasks run as Hub workflows over Core masters until a customer needs a full module.

### 13.2 Front office

**APT — Appointments & Queue.** Doctor and resource calendars, slot rules, online and walk-in booking, tokens, display boards, SMS/WhatsApp reminders, no-show tracking.

- Owns: schedule, slot, appointment, token, queue.

- Emits: apt.appointment.booked/cancelled/checked-in.v1, apt.token.called.v1. Listens: pat.patient.registered.v1, ABDM Scan & Share callbacks.

- India: Scan & Share QR → auto-registration → token in one step; counter-wise tokens; revisit-fee rules by days since last visit.

**OPD — Outpatient.** Visit creation, vitals station, consultation worklist, referrals between departments, follow-up scheduling, OP case sheet print.

- Owns: OP visit, vitals capture at triage desk, referral.

- Emits: opd.visit.started/completed.v1, opd.referral.created.v1. Listens: apt.appointment.checked-in.v1, bill.payment.received.v1 (pay-first unlock).

- India: pay-first, pay-after and credit modes; free follow-up window; camp and outreach OPD mode.

**IPD — Inpatient, ADT & Bed.** Admission request, bed board, admission, transfer, bed-class change, attendant passes, discharge planning, discharge, bed release; living discharge summary host.

- Owns: admission, bed assignment history, transfer, discharge plan, discharge summary record.

- Emits: ipd.admission.created.v1, ipd.bed.assigned/released.v1, ipd.transfer.completed.v1, ipd.discharge.planned/ordered/completed.v1. Listens: clinical events for the living summary, bill.final-bill.settled.v1, ins.final-auth.approved.v1.

- India: estimate and deposit at admission by bed class and payer; MLC flag carried from ER; attendant management; LAMA/DAMA and absconded discharge types; death and brought-dead flow with certificate.

**ER — Emergency & MLC.** Triage (colour categories), unknown-patient registration, ER board, MLC register with police intimation details, wound certificate, disposition (admit, refer, discharge, death).

- Owns: ER visit, triage, MLC record.

- Emits: er.triage.recorded.v1, er.mlc.registered.v1, er.disposition.recorded.v1.

- India: MLC numbering and police station fields; free emergency care obligations configurable by state scheme.

### 13.3 Clinical

**EMR — Clinical Records & Orders (CPOE).** Problem list, allergies, history, specialty templates, SOAP and progress notes, e-prescription, investigation and procedure orders, order sets, clinical documents, patient timeline.

- Owns: clinical note, problem, allergy, medication order, service order, order set.

- Emits: emr.order.placed/cancelled.v1, emr.prescription.signed.v1, emr.allergy.recorded.v1, emr.diagnosis.recorded.v1, emr.note.signed.v1.

- India: prescriptions with generic names per NMC guidance, brand optional; Schedule H1 and X checks; printed prescription with doctor council number; regional-language advice text.

**NUR — Nursing & eMAR.** Nursing assessment, care plans, vitals charting, intake-output, medication administration record with barcode check, shift handover, nursing notes, fall and pressure-sore risk scores, early warning score.

- Owns: nursing assessment, eMAR entry, I/O chart, handover.

- Emits: nur.medication.administered/missed.v1, nur.vitals.recorded.v1, nur.ews.triggered.v1. Listens: emr.prescription.signed.v1, phr.indent.issued.v1.

- India: NABH nursing indicators captured automatically; ward indent to pharmacy.

**OT — Operation Theatre.** OT scheduling, pre-op checklist, WHO surgical safety checklist, anaesthesia record, surgical notes, implant and consumable capture, OT utilisation.

- Owns: surgery booking, checklist, anaesthesia record, operation note, implant usage.

- Emits: ot.surgery.scheduled/completed.v1, ot.consumable.used.v1.

- India: package-linked surgeries; implant sticker capture with MRP for billing and claims.

**ICU — Critical Care.** Hourly flowsheets, ventilator and infusion records, scores (APACHE II, SOFA, GCS), ICU-specific orders and bundles.

- Owns: flowsheet entries, device settings, score results. Emits: icu.score.recorded.v1.

**DCU — Day Care & Dialysis.** Day-care admissions without bed-days, dialysis machine scheduling, session records, chemotherapy day care.

- Owns: day-care session, machine slot. Emits: dcu.session.completed.v1.

- India: PM-JAY and state dialysis scheme package codes.

**MRD — Medical Records & Coding.** Record completion tracking, ICD-10 and procedure coding, record requests and release, birth and death registers, statutory returns.

- Owns: coding record, record request, statutory register entries. Emits: mrd.record.coded.v1.

- India: Form 2/4 style birth and death reporting fields; notifiable disease reporting via Hub.

### 13.4 Diagnostics

**LAB — Laboratory (LIS).** Test and panel catalogue, sample collection with barcode labels, accession, worklists by bench, analyser interfaces, result entry and auto-validation rules, delta checks, pathologist verification, reports, critical values, QC (Levey-Jennings, Westgard rules), outsourced tests, walk-in lab billing.

- Owns: lab order item, sample, test, parameter result, report version, QC run.

- Emits: lab.sample.collected.v1, lab.result.verified.v1, lab.result.critical.v1, lab.report.released.v1. Listens: emr.order.placed.v1.

- India: home collection; reference-lab outsourcing through Hub; NABL-style QC records; reports on WhatsApp with QR verification.

**RAD — Radiology (RIS + PACS bridge).** Modality scheduling, DICOM worklist, study status from PACS, reporting templates, report sign-off, image links in the chart. Images stay in the customer's PACS.

- Owns: imaging order item, study reference, radiology report. Emits: rad.report.signed.v1.

- India: PC-PNDT Form F capture for obstetric ultrasound.

**BBK — Blood Bank & Transfusion.** Donor registration and screening, component separation, inventory with expiry, cross-match, issue, transfusion reaction reporting.

- Owns: donor, unit, component, cross-match, issue. Emits: bbk.unit.issued.v1, bbk.reaction.reported.v1.

- India: licence and register formats per Drugs and Cosmetics rules; NACO-style reports.

### 13.5 Supply

**PHR — Pharmacy (OP + IP).** Drug master use, OP counter sales, prescription dispensing, IP indents and ward issues, returns at discharge, batch and expiry (FEFO), substitutions with authorisation, narcotic and H1 registers, stock and reorder.

- Owns: dispensation, sale, indent, return, pharmacy stock and batch, statutory registers.

- Emits: phr.dispensation.completed.v1, phr.return.accepted.v1, phr.stock.below-reorder.v1, phr.batch.expiring.v1. Listens: emr.prescription.signed.v1, ipd.discharge.planned.v1.

- India: GST by HSN, MRP cap, Schedule H/H1/X rules, NDPS register, generic substitution logging. Without INV, pharmacy keeps its own purchase and goods receipt.

**INV — Inventory & Procurement.** Stores hierarchy, item master, indents, purchase requisition, quotations, purchase orders, goods receipt (GRN), vendor master, stock transfer, consumption, physical verification, ABC/VED analysis.

- Owns: store, item, PO, GRN, stock ledger. Emits: inv.grn.posted.v1, inv.issue.posted.v1.

**CSSD — Sterile Supply.** Instrument sets, wash and sterilisation cycles, load records, biological indicator results, issue and return to OT and wards, recall by load.

- Owns: set, cycle, load. Emits: cssd.load.released.v1.

**DIET — Diet & Kitchen.** Diet orders from doctors, therapeutic diet plans, kitchen production lists by ward and meal, delivery tracking, attendant meal billing.

- Owns: diet order, meal plan. Listens: ipd.bed.assigned.v1, emr.order.placed.v1 (diet).

**BME — Assets & Biomedical.** Asset register, AMC/CMC contracts, preventive maintenance calendar, breakdown tickets, calibration records.

- Owns: asset, contract, maintenance ticket.

### 13.6 Revenue

**BILL — Billing & Revenue Cycle.** Service and price master, price lists per payer, packages with inclusions and exclusions, charge capture from events, OP bills, IP running bill, deposits and refunds, interim bills, final bill, discounts with approval, credit notes, receipts, doctor fee shares, day-end and cash handover.

- Owns: price list, package, charge line, invoice, receipt, deposit, refund, credit note, doctor share.

- Emits: bill.invoice.finalised/submitted.v1, bill.payment.received.v1, bill.final-bill.settled.v1, bill.discount.requested.v1. Listens: every \*.completed, \*.dispensation.\*, \*.consumable.used, ipd.bed.assigned/released for bed-day charges.

- India: GST per service (many healthcare services exempt, some items taxable; rules held in the tax engine, not hard-coded); UPI, card, cash, cheque, NEFT; e-invoice for B2B corporate bills where required; v1 invoice lifecycle and snapshot rules kept.

**INS — Insurance, TPA & Schemes.** Payer and TPA masters, policy capture, eligibility, pre-auth packet, enhancement requests, final authorisation request, query handling, claim submission, settlement and deduction reconciliation; scheme claims (PM-JAY, CGHS, ECHS, state schemes).

- Owns: coverage, pre-auth, enhancement, claim, settlement, deduction.

- Emits: ins.preauth.submitted/approved/rejected.v1, ins.final-auth.requested/approved.v1, ins.claim.settled.v1.

- India: IRDAI 1-hour and 3-hour clocks per case; NHCX adapter (FHIR claim bundles); PM-JAY package codes; document checklist per payer; deduction analytics by payer.

**FIN — Finance & Accounts.** Chart of accounts, automatic journal posting from billing, pharmacy, inventory and payroll events, receivables by payer, payables, bank reconciliation, cost centres, GST returns data, Tally and Zoho Books export.

- Owns: ledger, journal, voucher. Listens: billing, inventory, HR posting events.

### 13.7 People, engagement, interop, intelligence, operations

**HR — HR, Payroll & Roster.** Employee master, contracts, attendance (biometric import), leave, shift roster with duty swaps, payroll with PF, ESI, PT and TDS, credentialing and licence expiry for clinical staff.

- Owns: employee, roster, attendance, leave, payslip. Emits: hr.employee.created.v1, hr.roster.published.v1.

- Practitioners exist in Core without HR; HR links an employee to a practitioner when both exist.

**CRM — Patient Engagement & Feedback.** Campaigns, follow-up reminders, health-check package sales, referral partner tracking, feedback and complaints with turnaround, NPS.

**PRT — Patient Portal & App (Next.js, PWA).** Booking, payments, reports, bills, discharge summary, ABHA linking, family accounts, teleconsult join.

**TEL — Telemedicine.** Video consults with waiting room, e-prescription, payment, follow-up booking; follows India's Telemedicine Practice Guidelines on consent and prescription limits.

**ABDM — HIP/HIU & DHIS.** M2 care-context linking and FHIR bundle generation from every clinical module, M3 consent requests and record viewing, HFR and HPR lookups, DHIS transaction reporting. M1 lives in Core (PAT).

**QLT — Quality, Incidents & NABH.** Incident and near-miss reporting, root-cause analysis, quality indicators (computed from events, not typed in), clinical audits, document control for SOPs, accreditation evidence packs.

**RPT — Reports & Dashboards.** Standard report library per module, tenant report builder on governed views, scheduled reports by email or WhatsApp, management dashboard (census, revenue, TAT, occupancy, ALOS).

**AMB — Ambulance & Transport.** Fleet, trip requests, dispatch, GPS link, pre-arrival alert to ER, trip billing.

### 13.8 Added after competitor review (Mednet HIMS, Dec 2026)

- **ONC — Oncology Specialty Pack** (Phase 3): AJCC/TNM staging with ICD-O codes, chemo regimens and BSA-based cycle planner with double verification, tumor board, radiotherapy plan tracking.

- **GRT — Grants & Funds** (Phase 3): charitable, government and CSR funds applied to patient bills, with utilisation reports.

- **Extended existing modules:** procurement tenders, quotations, comparison, rate contracts and emergency purchase (INV); full OT workflow checklists and handovers (OT); day book, statements, GST reports, fixed assets, Tally/SAP export (FIN); device and IoT integration incl. ICU monitors and POS (Hub); self-registration kiosk and doctor/staff mobile app; administrative, financial and profitability dashboards (RPT).

- **Patient registration** now follows the finalised screen from the existing app; field-by-field mapping is in the Data Dictionary workbook (Registration Screen sheet).

