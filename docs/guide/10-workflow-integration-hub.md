# 10. Workflow & Integration Hub

The Hub turns hospital-specific processes and integrations into versioned definitions that an admin edits and uploads, so no code release is needed for them. It generalises the pipeline engine already proven in our OGA bulk-upload work (config-driven filter, lookup, aggregate and mapping steps) and adds long-running workflows with people in the loop.

### 10.1 Two kinds of definition, one engine

| Kind               | Purpose                                            | Typical steps                                                                                                                     | Example                                                                                                |
|--------------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| Pipeline (data)    | Move and transform data in or out                  | source, filter, map, lookup, aggregate, validate, call API, write, dump file                                                      | Import charge master from Excel; push lab results to a reference lab; nightly census to a state portal |
| Process (workflow) | Coordinate people and modules over minutes to days | trigger, condition, human task, approval, parallel branch, wait for event, timer, escalation, call module API, notify, compensate | Discharge clearance; cashless pre-auth; critical lab value escalation; purchase approval               |

### 10.2 How a definition works

- **Format:** YAML or JSON, validated against a published JSON Schema. A visual editor reads and writes the same file; power users edit the text.

- **Triggers:** a module event (from the event catalogue), a schedule, a manual button placed in a module screen through an extension point, an inbound webhook, or a file drop.

- **Steps:** a fixed library of step types implemented in Java. Admins compose them; they cannot write arbitrary code. New step types are code releases of the Hub, reviewed like any feature.

- **Expressions:** conditions and mappings use CEL (Common Expression Language), which is sandboxed and always terminates.

- **Connectors:** named, credential-holding endpoints (REST, SOAP, SFTP, HL7 v2 over MLLP, email, WhatsApp provider, FHIR server). Secrets live in the vault, never in the definition.

- **Lifecycle:** draft → test (dry run against sample or recorded data) → published version. Running instances keep the version they started with. Rollback = publish an older version.

- **Durability:** every run and step state is stored in PostgreSQL; a restart resumes from the last completed step; every step is idempotent and retried with backoff; failed runs go to a repair queue with retry, skip or compensate.

- **Scope:** definitions can be system-wide (shipped by Arkaa), tenant-wide, or facility-specific; a tenant copy overrides the system one.

- **Observability:** run list, step timeline, payload at each step (masked for personal data), duration percentiles per definition.

### 10.3 Workflows shipped with the product

| Workflow            | Trigger                                 | Outcome                                                                                                                                        |
|---------------------|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Discharge clearance | ipd.discharge.planned                   | Parallel nursing checklist, pharmacy returns, final bill, insurer final request, summary sign-off; bed release and housekeeping when all close |
| Cashless pre-auth   | ipd.admission.created with insurance    | Pre-auth packet built, submitted, 1-hour clock tracked, escalation to insurance desk lead                                                      |
| Critical lab value  | lab.result.critical                     | Doctor notified, acknowledgement required in a set time, escalation to unit head, response time logged for NABH                                |
| Discount approval   | bill.discount.requested above threshold | Approver by amount band; audit entry                                                                                                           |
| Stock reorder       | phr.stock.below-reorder                 | Requisition, approval, purchase order draft                                                                                                    |
| Staff onboarding    | hr.employee.created                     | Keycloak user, role mapping, roster slot, induction checklist                                                                                  |
| Bulk master import  | Manual upload                           | Template download, validation report, load, rollback on error                                                                                  |

The Hub is a strong selling point only if admins trust it; therefore every published change shows a diff, a test result and who approved it, and Super Admin can lock system workflows that carry clinical-safety logic.

