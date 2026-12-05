# 15. Data, reporting and analytics

Reports read from a reporting layer, never from another module's live tables, and that layer starts as PostgreSQL views on a read replica. Analytics infrastructure grows only when a measured query time or volume demands it.

| Stage                             | When                                                                   | Mechanism                                                                                                                                                                                                    |
|-----------------------------------|------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Module reports                | Phase 1                                                                | Each module ships its own operational reports on its own schema (worklists, registers, day-end)                                                                                                              |
| 2\. Cross-module reporting schema | Phase 1–2                                                              | A reporting schema fed by events: denormalised facts (visit, admission, charge, dispensation, result) and dimensions (patient, practitioner, department, payer, date); refreshed by consumers within minutes |
| 3\. Tenant report builder         | Phase 2                                                                | Governed views exposed to the RPT builder; row-level security applies; exports to Excel and PDF                                                                                                              |
| 4\. Analytical store              | When reports over a year of multi-facility data exceed about 5 seconds | Same facts replicated into ClickHouse; dashboards repointed; no module change                                                                                                                                |

**Standard KPIs shipped:** OPD footfall and wait time, bed occupancy, ALOS, discharge turnaround by stage, admission-to-pre-auth time, revenue per occupied bed, payer mix, claim deductions by payer, unbilled services, lab TAT by stage, stock-out days, near-expiry value, NABH indicators (for example medication errors, falls, re-admissions within 72 hours, return to OT).

**Data lifecycle:** retention classes per record type (clinical records kept per the law and hospital policy; logs and drafts shorter), archive to object storage, legal hold, DPDP erasure workflow that removes or anonymises what the law allows and keeps what clinical-record rules require.

