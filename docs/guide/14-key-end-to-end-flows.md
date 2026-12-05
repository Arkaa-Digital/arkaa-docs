# 14. Key end-to-end flows

Three flows carry most of a hospital's day and most of our selling points; each is listed with the module and event that drives every step so the contracts in section 13 can be checked against them.

### 14.1 OPD visit, pay-first

1.  Patient scans the facility QR (Scan & Share) or books online → PAT matches or creates the patient, links ABHA → APT issues a token (apt.appointment.checked-in.v1).

2.  Counter collects consultation fee → BILL posts the receipt (bill.payment.received.v1) → OPD moves the visit to the doctor's worklist.

3.  Nurse records vitals at the triage desk (OPD).

4.  Doctor consults in EMR: template note, diagnosis, e-prescription, lab and imaging orders (emr.prescription.signed.v1, emr.order.placed.v1).

5.  BILL prices the orders by the patient's price list; patient pays once for all orders at the counter.

6.  LAB collects samples; PHR dispenses; each fulfilment posts its charge line or marks the prepaid line fulfilled.

7.  Prescription, bill and later lab report go to the patient on WhatsApp; ABDM links the visit as a care context.

### 14.2 IPD stay and discharge (the 30-minute promise)

Discharge is a parallel saga run by the Hub, not a relay between desks. The drawing below shows which work starts at planning time and what is left for the order.

<img src="media/image2.png" style="width:6in;height:2.92857in" alt="Discharge clearance · 5 parallel lanes, 1 join" />

Discharge clearance · 5 parallel lanes, 1 join

The dashed line is the discharge order: most of the work in each lane is already done when it arrives, which is where the hours are saved.

1.  Admission: estimate by bed class and payer, deposit or pre-auth, bed assignment (ipd.admission.created.v1). The living summary record starts.

2.  During the stay: every order, dispense, procedure and bed-day becomes a charge line on the running bill; the summary refreshes daily.

3.  Discharge planned (doctor marks "likely discharge", usually the evening before) → ipd.discharge.planned.v1 starts the clearance workflow: PHR prepares returns, BILL prepares a provisional final bill, INS prepares the final authorisation packet, AI drafts medications and advice.

4.  Discharge ordered on rounds → parallel branches: doctor reviews and signs the summary; nursing completes the checklist; PHR accepts returns and posts credits; BILL finalises the bill; INS sends the final authorisation request at once.

5.  When the bill is settled (cash) or final authorisation is approved (cashless) and the summary is signed → discharge completed, bed released, housekeeping task raised, patient gets summary and bill on WhatsApp, ABDM record pushed.

6.  Every step's start and end time is recorded, so discharge turnaround is a live dashboard metric per ward and per payer.

### 14.3 Cashless claim

1.  Coverage captured at admission (policy, TPA, card images) → INS assembles the pre-auth packet from EMR (diagnosis, plan, estimate) and BILL (estimate) → submitted by portal, email or NHCX → the 1-hour clock starts.

2.  Approvals, queries and enhancements tracked per case with owners and timers; the insurance desk works from a queue sorted by time left.

3.  Final bill → final authorisation request with summary, bills and reports attached → the 3-hour clock starts.

4.  Approval → patient pays only non-payables and co-pay → discharge.

5.  Physical or electronic claim file dispatched → settlement received → deductions recorded by reason → FIN posts receivable and write-off.

PM-JAY and state scheme cases follow the same states with the scheme's package codes and portal adapter in place of the TPA.

