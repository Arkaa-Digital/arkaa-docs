# 3. Product vision and what we sell

Arkaa HMS is a hospital platform that a customer buys module by module, runs on one server or in the cloud, and reshapes through configuration instead of code releases. We win on three things competitors struggle to match together: discharge speed, no-deploy configurability, and paying only for what is deployed.

**Positioning line:** *Your discharge summary is ready before rounds end. Your workflows change the same day you ask. You pay for the modules you run, nothing else.*

| \#  | Differentiator                     | What the customer sees                                                                                                                                                                     | What makes it real (section)                |
|-----|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| 1   | 30-minute discharge                | Summary drafted continuously during the stay; final draft ready for sign-off when discharge is ordered; pharmacy return, final bill and insurer request start in parallel, not in sequence | AI layer (11), discharge flow (14)          |
| 2   | Change without deployment          | New approval step, new field, new print layout, new integration: edited and uploaded by an admin, live in minutes, versioned and reversible                                                | Workflow & Integration Hub (10), config (9) |
| 3   | Buy and deploy only what you use   | A 30-bed nursing home runs Core + OPD + Billing + Pharmacy on one 16 GB server; a 500-bed group runs 25 modules on Kubernetes; same code                                                   | Module model (8), deployment (17)           |
| 4   | Cashless desk that beats the clock | Pre-auth packet auto-assembled from the record; IRDAI 1-hour and 3-hour timers visible per case; NHCX-ready                                                                                | Insurance module (13), India context (4)    |
| 5   | ABDM-native                        | Scan & Share QR straight into the OPD queue; ABHA at registration; records shared and fetched with consent                                                                                 | Patient core (9), ABDM module (13)          |
| 6   | No revenue leakage                 | Every order, dispense and bed-day produces a charge line automatically; an unbilled-services report before final bill                                                                      | Billing (13), events (12)                   |
| 7   | Works when the internet does not   | Facility edge node keeps OPD, IPD, billing and pharmacy running offline; syncs when back                                                                                                   | Deployment (17)                             |
| 8   | Accreditation-ready                | NABH quality indicators captured as a by-product of daily work; audit trails on every clinical change                                                                                      | Quality module (13), security (16)          |
| 9   | Patients in their language         | Appointment, bill, report and discharge advice on WhatsApp and SMS in the patient's preferred language                                                                                     | Notifications (9), AI (11)                  |

**Who buys what (starter bundles, all optional beyond Core)**

| Segment                          | Typical modules                                                         | Deployment                            |
|----------------------------------|-------------------------------------------------------------------------|---------------------------------------|
| Clinic / polyclinic              | Core, Appointments & Queue, OPD, EMR, Billing, Pharmacy                 | Cloud SaaS                            |
| Nursing home, 20–80 beds         | Above + IPD/ADT, Nursing, Insurance, Lab, Discharge AI                  | SaaS or one on-site server            |
| Multi-specialty, 100–300 beds    | Above + ER, OT, ICU, Inventory, Radiology, HRMS, Reports, Quality, ABDM | SaaS or dedicated cloud               |
| Teaching or multi-hospital group | All modules, multi-facility, Finance, CRM, Telemedicine                 | Dedicated cloud or on-premise cluster |

Markets: India first. Africa and South-East Asia later through country packs (section 9) that swap identity, insurance and tax adapters without touching module code.

