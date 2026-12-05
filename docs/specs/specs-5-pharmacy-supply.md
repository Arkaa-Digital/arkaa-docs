# Arkaa HMS — Module Specs 5: Pharmacy and Supply

Dec 4, 2026 · @Pramod

Medicines, stores, procurement, sterile instruments, patient meals and equipment. These modules keep stock right, batches traceable and statutory registers (Drugs and Cosmetics, NDPS, GST) complete. Specs 1 template; fields in the Data Dictionary.

## PHR — Pharmacy OP and IP

OP prescription dispensing, counter (OTC) sales, IP indent issues, returns, purchase and goods receipt when INV is not licensed, batch and expiry stock, statutory registers (Schedule H1, X, NDPS) and pharmacy day-end. Service pharmacy-service, schema pharmacyservice. Phase 1.

### Screens

| Code    | Screen                                   | Users                | What they do                                                                                                                  |
|---------|------------------------------------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------|
| PHR-S01 | OP Prescription Dispensing               | Pharmacists          | Queue of signed prescriptions; pick batches (FEFO), substitutions, quantity, bill and collect, counselling notes              |
| PHR-S02 | OTC / Walk-in Sale                       | Pharmacists          | Sale without prescription for non-scheduled items; prescription upload for scheduled drugs                                    |
| PHR-S03 | IP Indent Issue                          | IP pharmacists       | Ward/patient indents from NUR and EMR; issue by batch; charge to IP bill                                                      |
| PHR-S04 | Returns                                  | Pharmacists          | OP returns (policy window), IP returns at discharge, vendor returns, expired returns                                          |
| PHR-S05 | Purchase and Goods Receipt (without INV) | Pharmacy purchase    | Simple PO and GRN with batch, expiry, MRP, rate, GST, free quantity                                                           |
| PHR-S06 | Stock and Expiry                         | Pharmacy in-charge   | Stock by outlet, batch, expiry; near-expiry (90/60/30 days), dead stock, reorder suggestions; stock adjustments with approval |
| PHR-S07 | Statutory Registers (H1, X, NDPS)        | Pharmacy in-charge   | Schedule H1 register (patient, doctor, drug, quantity), Schedule X and NDPS registers with running balance                    |
| PHR-S08 | Pharmacy Day-end                         | Pharmacists, cashier | Cash and card reconciliation per outlet and shift, sales summary                                                              |
| PHR-S09 | Outlets and Licences                     | Tenant admin         | Outlets (OP, IP, OT, satellite), drug licence numbers and expiry, pharmacist in charge, GSTIN                                 |

### Workflows

**OP dispensing**

1.  Signed prescription appears in the outlet queue (emr.prescription.signed.v1); patient arrives with UHID or prescription QR.

2.  Pharmacist sees each item with available stock; system proposes batches FEFO (first expiry first out) excluding those expiring within cfg:phr.min_expiry_days (default 30).

3.  Substitution (same generic, different brand) allowed per policy; different generic needs doctor approval (HUB task or call log).

4.  Quantities computed from dose × frequency × duration, rounded to pack/strip rules.

5.  Bill created via BILL (pharmacy invoice with HSN and GST, MRP inclusive); payment collected; stock deducted.

6.  Label printed per item with patient-language instructions; phr.dispensation.completed.v1 updates the prescription to DISPENSED.

**IP issue and return**

1.  Nurse or doctor raises an indent (patient-wise or ward stock).

2.  IP pharmacy issues by batch; items charged to the patient's IP bill at issue (or at administration per policy).

3.  At discharge (D-1 and T0), unused items returned from ward; pharmacist checks condition and credits the bill (phr.return.accepted.v1), closing the pharmacy discharge lane.

### Business rules

- **BR-PHR-01** Scheduled drugs (H, H1, X, NDPS) cannot be sold without a valid prescription; H1 sales recorded in the H1 register automatically.

- **BR-PHR-02** NDPS and Schedule X: balance must reconcile daily; stock kept in a separate locked outlet; two-person verification on receipt and issue.

- **BR-PHR-03** Stock never goes negative; sale blocked if stock is insufficient (no "negative billing").

- **BR-PHR-04** Expired batches are blocked from sale automatically at midnight of the expiry date.

- **BR-PHR-05** Selling price never exceeds MRP (DPCO); discounts per policy and payer.

- **BR-PHR-06** Returns: OP within cfg:phr.return_days (default 7) with bill, sealed, not cold-chain or scheduled; IP returns at discharge any time before final bill.

- **BR-PHR-07** Drug licence expiry within 30 days alerts the in-charge; expired licence blocks sales at that outlet.

- **BR-PHR-08** Cold-chain items require temperature log compliance for issue (from HUB device or manual log).

### Data and events

Tables: pharmacy_outlet_master, stock_batch, stock_ledger, dispensation, dispensation_line, ip_indent, ip_indent_line, pharmacy_return, statutory_register. Publishes phr.dispensation.completed.v1, phr.return.accepted.v1, phr.stock.below-reorder.v1, phr.indent.issued.v1. Consumes emr.prescription.signed.v1, ipd.discharge.planned.v1, ipd.discharge.ordered.v1, mdm.drug.changed.v1.

### Reports and KPIs

Sales by outlet/doctor/drug, margin, near-expiry and expired value, dead stock, stock turnover, prescription fill rate, substitution rate, H1/X/NDPS registers, GST sales summary (HSN-wise).

### Edge cases

- Partial dispense (stock short): dispense available, balance pending with notification when restocked.

- Patient buys outside: pharmacist marks "not dispensed – patient choice"; prescription stays signed.

- Strip cutting: loose sale allowed per cfg:phr.allow_loose with unit price = MRP/pack size.

### Acceptance tests

| ID        | Given / When / Then                                                                                                                       |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------|
| TC-PHR-01 | Given two batches expiring in 40 and 200 days, when dispensing, then the 40-day batch is proposed first.                                  |
| TC-PHR-02 | Given a Schedule H1 drug sold, when completed, then an H1 register entry exists with patient, doctor and quantity.                        |
| TC-PHR-03 | Given stock of 5, when 10 are dispensed, then the sale is blocked.                                                                        |
| TC-PHR-04 | Given a discharge order with 12 unused items, when returned and accepted, then the IP bill is credited and the pharmacy lane turns green. |
| TC-PHR-05 | Given an NDPS issue, when saved, then a second pharmacist verification is required and the running balance updates.                       |
| TC-PHR-06 | Given a batch expiring today, when midnight passes, then it cannot be sold.                                                               |

## INV — Inventory and procurement

Stores and items, vendors, department indents, purchase requisition to PO, goods receipt, tenders and quotations with comparison, rate contracts, emergency purchase and store transfers. Service inventory-service, schema inventoryservice. Phase 2.

### Screens

| Code    | Screen                    | Users                       | What they do                                                                                                                                          |
|---------|---------------------------|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| INV-S01 | Stores Setup              | Tenant admin, store manager | Central store, sub-stores, department stores, pharmacy link; who can issue/receive                                                                    |
| INV-S02 | Item Master               | Store manager               | Items (consumables, surgical, linen, stationery, assets), category, UOM and conversions, HSN, GST, reorder level, min/max, batch/expiry tracking flag |
| INV-S03 | Vendor Master             | Purchase manager            | Vendor details, GSTIN, PAN, bank (masked), drug licence, MSME status, rating, approval status                                                         |
| INV-S04 | Department Indents        | Department users            | Request items from store; approval by HOD; partial issue                                                                                              |
| INV-S05 | Purchase Orders           | Purchase officer            | PO from indents/reorder/rate contract; terms, delivery, approval by value                                                                             |
| INV-S06 | Goods Receipt (GRN)       | Store keeper                | Receive against PO: quantity, batch, expiry, rate, free goods; quality inspection; rejection; invoice matching                                        |
| INV-S07 | Tenders and Quotations    | Purchase committee          | Create tender/RFQ, vendors invited, receive quotations                                                                                                |
| INV-S08 | Quotation Comparison      | Purchase committee          | Side-by-side comparison (rate, GST, delivery, terms, history), L1 recommendation, approval                                                            |
| INV-S09 | Annual / Rate Contracts   | Purchase manager            | Contract rate per item and vendor, validity, quantity commitments                                                                                     |
| INV-S10 | Emergency (Cash) Purchase | Store keeper, approver      | Urgent local purchase with post-facto approval and limit                                                                                              |
| INV-S11 | Store Transfers           | Store keepers               | Transfer between stores with in-transit status and receiving                                                                                          |

### Workflows

**Indent to issue to purchase**

1.  Department raises an indent; HOD approves.

2.  Store issues available quantity (FIFO/FEFO by item flag); shortfall creates a purchase requisition.

3.  Purchase officer creates a PO: rate contract price if valid, else via quotation comparison.

4.  PO approval by value slabs (HUB workflow, e.g. ≤ ₹50,000 purchase manager, ≤ ₹5,00,000 administrator, above CEO).

5.  GRN on delivery: quantities, batches, expiry, quality check; vendor invoice matched three-way (PO–GRN–invoice); mismatch held.

6.  Stock updated; FIN receives payable on GRN posting.

### Business rules

- **BR-INV-01** Three-way match: invoice quantity ≤ GRN accepted quantity; rate ≤ PO rate (tolerance cfg:inv.rate_tolerance_pct).

- **BR-INV-02** Approval by value slabs; no self-approval (IAM segregation).

- **BR-INV-03** Vendors must be approved and have valid GSTIN (and drug licence for drugs) before PO.

- **BR-INV-04** Emergency purchases capped per transaction and per month; post-facto approval within 48 hours.

- **BR-INV-05** Stock adjustments (damage, loss, count variance) need approval and reason; reported monthly.

- **BR-INV-06** Physical stock count: freeze, count, variance, approve, post.

- **BR-INV-07** Items received with expiry under cfg:inv.min_shelf_life_pct (default 60% of shelf life) need approval.

### Data and events

Tables: store_master, item_master, vendor_master, purchase_order, goods_receipt, department_indent, tender, quotation, rate_contract, emergency_purchase, store_transfer. Publishes inv.grn.posted.v1, inv.stock.below-reorder.v1, inv.po.approved.v1. Consumes phr.stock.below-reorder.v1, ot.case.completed.v1 (consumption).

### Reports and KPIs

Consumption by department/cost centre, ABC/VED analysis, stock value, slow/non-moving items, PO pending delivery, vendor performance (on-time, rejection rate), purchase price variance.

### Acceptance tests

| ID        | Given / When / Then                                                                                             |
|-----------|-----------------------------------------------------------------------------------------------------------------|
| TC-INV-01 | Given a PO of ₹2,00,000, when submitted, then it routes to the administrator per slab.                          |
| TC-INV-02 | Given an invoice rate above PO beyond tolerance, when matched, then it is held for approval.                    |
| TC-INV-03 | Given an unapproved vendor, when a PO is created, then it is refused.                                           |
| TC-INV-04 | Given a quotation comparison of 3 vendors, when opened, then L1 per item is highlighted with total landed cost. |
| TC-INV-05 | Given a stock count variance, when posted, then approval is required and the adjustment is reported.            |

## CSSD — Sterile supply

Instrument sets, their journey (collection → decontamination → packing → sterilisation → storage → issue → use), sterilisation cycle records with indicator results, and recall by cycle. Service cssd-service, schema cssdservice. Phase 3.

### Screens

| Code     | Screen               | Users                       | What they do                                                                                                                                                                                            |
|----------|----------------------|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CSSD-S01 | Sterilisation Cycles | CSSD technicians, in-charge | Set master (contents), set barcodes, receive used sets, load sterilizer, record cycle parameters (autoclave/ETO/plasma), Bowie-Dick and biological indicator results, release or fail, issue to OT/ward |

### Workflows

1.  Used set returns from OT with count check against set contents (missing/damaged instruments logged).

2.  Decontamination and packing; pack label with set barcode, pack date, expiry (e.g. 30 days for double wrap per policy).

3.  Load into a cycle; cycle parameters (temperature, pressure, time) entered or captured from the machine.

4.  Chemical indicator per pack; biological indicator per load per policy; cycle released only when indicators pass.

5.  Issue to OT; OT scans set at use (traceability to patient).

### Business rules

- **BR-CSSD-01** Sets from a failed cycle cannot be issued; already-issued sets are recalled.

- **BR-CSSD-02** Expired packs are re-processed, not issued.

- **BR-CSSD-03** Daily Bowie-Dick test must pass before the first load of the day.

- **BR-CSSD-04** Implant loads are released only after biological indicator result.

### Data and events

Tables (outline): instrument_set, sterilisation_cycle. Publishes cssd.cycle.released.v1, cssd.cycle.failed.v1.

### Acceptance tests

| ID         | Given / When / Then                                                                                                                           |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| TC-CSSD-01 | Given a failed biological indicator, when recorded, then all sets from that load are blocked and issued ones listed for recall with patients. |
| TC-CSSD-02 | Given a pack past expiry, when scanned for issue, then it is refused.                                                                         |
| TC-CSSD-03 | Given no Bowie-Dick result today, when the first load starts, then it is blocked.                                                             |

## DIET — Diet and kitchen

Diet orders from doctors and dieticians, meal plans, kitchen production lists by ward and meal, delivery tracking and diet charges. Service diet-service, schema dietservice. Phase 3. Requires IPD.

### Screens

| Code     | Screen                       | Users                                   | What they do                                                                                                                                                             |
|----------|------------------------------|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DIET-S01 | Diet Orders and Kitchen List | Dieticians, kitchen supervisors, nurses | Diet type (normal, diabetic, renal, liquid, NBM, etc.), texture, allergies, religious/cultural preferences, meal times; kitchen list by ward/meal; delivery confirmation |

### Workflows

1.  Doctor or dietician orders a diet; NBM orders from OT/EMR override meals until lifted.

2.  Dietician assesses nutrition (screening from NUR) and sets plan.

3.  Before each meal cut-off (e.g. 06:00 breakfast, 10:30 lunch, 17:00 dinner) the kitchen list freezes and prints by ward with bed labels.

4.  Delivery confirmed per bed; refused or not consumed recorded.

5.  Diet charges posted to the IP bill per day or per meal (cfg:diet.charge_mode).

### Business rules

- **BR-DIET-01** Patient food allergies (EMR) are printed on the tray label and block conflicting diet items.

- **BR-DIET-02** NBM status overrides meal delivery automatically.

- **BR-DIET-03** Changes after cut-off go to the next meal unless marked urgent by the ward.

### Data and events

Tables (outline): diet_order, meal_plan. Consumes ipd.admission.created.v1, ipd.discharge.completed.v1, emr.allergy.recorded.v1. Publishes diet.meal.delivered.v1 (charges).

### Acceptance tests

| ID         | Given / When / Then                                                                                      |
|------------|----------------------------------------------------------------------------------------------------------|
| TC-DIET-01 | Given a patient marked NBM at 09:00, when the lunch list freezes, then the patient is excluded.          |
| TC-DIET-02 | Given a peanut allergy, when the tray label prints, then the allergy shows and peanut items are blocked. |
| TC-DIET-03 | Given a discharge at 11:00, when the dinner list prints, then the bed is not on it.                      |

## BME — Assets and biomedical

Medical equipment register, preventive maintenance schedules, calibration, breakdown tickets, AMC/CMC contracts and AERB licences for radiation equipment. Service asset-service, schema assetservice. Phase 4.

### Screens

| Code    | Screen                         | Users                                  | What they do                                                                                                                                       |
|---------|--------------------------------|----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| BME-S01 | Asset Register and Maintenance | Biomedical engineers, department users | Asset details (make, model, serial, location, purchase, warranty, AMC), PM and calibration schedules, breakdown tickets, downtime, service reports |

### Workflows

1.  Asset registered on installation (from GRN for capital items) with QR label.

2.  PM and calibration schedules generated from manufacturer frequency; tasks assigned to engineers or vendors.

3.  Breakdown: department scans QR and raises a ticket; engineer acknowledges, repairs, records parts and downtime.

4.  Contracts: AMC/CMC with expiry alerts 60 days ahead.

### Business rules

- **BR-BME-01** Equipment overdue for calibration is flagged "Do not use" on its QR page and on device integrations (HUB readings flagged).

- **BR-BME-02** Critical equipment (ventilators, defibrillators) breakdown tickets are P1 with a 30-minute response target.

- **BR-BME-03** Radiation equipment must hold a valid AERB licence; expiry alerts 90 days ahead.

### Data and events

Tables (outline): asset, maintenance_ticket. Publishes bme.asset.out-of-service.v1. Consumes inv.grn.posted.v1.

### Reports

Uptime % per critical equipment, PM compliance, calibration due, breakdown MTTR, contract expiry.

### Acceptance tests

| ID        | Given / When / Then                                                                                   |
|-----------|-------------------------------------------------------------------------------------------------------|
| TC-BME-01 | Given calibration overdue, when the device's QR page opens, then it shows "Do not use".               |
| TC-BME-02 | Given a ventilator breakdown ticket, when 30 minutes pass without acknowledgement, then it escalates. |
| TC-BME-03 | Given a PM due tomorrow, when the daily job runs, then the assigned engineer gets the task.           |
