# Arkaa HMS — High-Level Design (HLD)

Status: baseline, 7 Dec 2026. Binding rules live in `docs/standards/`; this document explains how the pieces fit.

## 1. What we are building
A modular, multi-tenant Hospital Management System for Indian hospitals (single clinics to multi-facility groups). One build runs in the cloud, in a hospital data centre, or on one on-prem server on a closed intranet, and front-line screens keep working offline.

## 2. Context
| Actor / system | Interaction |
|---|---|
| Hospital staff (front desk, doctors, nurses, pharmacy, billing, admin) | Browser (desktop first, tablet and mobile responsive), PWA |
| Patients (later phase) | Portal and notifications (SMS / WhatsApp / email) |
| ABDM (ABHA, HIP/HIU, consent manager) | Health ID creation/verification, record linking and sharing |
| GSTN / IRP | E-invoicing for GST-registered billing entities |
| Payers: PM-JAY, CGHS, ECHS, TPAs, corporates | Pre-auth and claims (adapters per payer) |
| Labs, PACS, devices | HL7 v2 / FHIR R4 / DICOM through the integration hub |
| Payment gateways / UPI | Online receipts and refunds |

## 3. Logical architecture
```
Browser (Angular shell + licensed plug-ins, Service Worker, IndexedDB outbox)
   │ HTTPS REST /api/v1 + SSE
Gateway (auth check, tenant from token, rate limit, routing)
   │
Core services (arkaa-platform, ADR-026)          Business modules (own repos from arkaa-module-template)
 auth · organisation · configuration · licence    patient (HIMS/ADT) · emr · billing · pharmacy · lab · …
 audit · file · document · notification · workflow
   │ one PostgreSQL database, one schema + role per service, RLS on every tenant table
   │ transactional outbox → event relay (Kafka in cloud, PostgreSQL queue on single-server)
Keycloak (OIDC) · Object storage port (S3 / MinIO) · Valkey cache · Mail/SMS ports
```

## 4. Key qualities and how they are met
| Quality | Mechanism |
|---|---|
| Tenant isolation | JWT tenant claim → `SET LOCAL app.tenant_id` → RLS; cross-tenant tests in every repository |
| Offline front line | IndexedDB repository + outbox, UUIDv7 client IDs, delta `/changes` endpoints, explicit conflict resolution for clinical data |
| Modularity | Licence service + feature flags; web plug-ins loaded only when licensed (`canMatch`); a missing module degrades gracefully |
| Auditability | Row audit columns, change history for clinical/financial tables, hash-chained access audit in `audit_service` |
| Performance | Keyset pagination, projections for lists, virtual scrolling, budgets in the standards |
| Security | Keycloak OIDC + PKCE, tokens in memory, least privilege + attribute checks, field encryption for sensitive IDs, TLS everywhere |

## 5. Indian standards and compliance map
| Requirement | Where it lives |
|---|---|
| ABDM: ABHA creation/verification, HIP/HIU, consent | `patient` module + integration adapters; ABHA number stored encrypted with a search hash |
| DPDP Act 2023: consent, purpose limitation, data principal rights, breach notice | Consent records in `patient`, access audit, retention jobs, export/erasure workflows |
| GST: HSN/SAC on lines, CGST/SGST/IGST split, e-invoice (IRN, QR) above threshold | `billing`; invoice numbers per GST registration per financial year (CORE-011 decision) |
| NABH documentation and indicators | EMR templates, audit trail, quality indicators in reporting |
| Clinical coding | ICD-10 (diagnoses), LOINC (lab), SNOMED CT where licensed; FHIR R4 mapping |
| Units and formats | UCUM units; INR with `numeric(19,4)`; dates DD-MM-YYYY display, UTC storage; Indian number grouping (1,84,500) |
| Languages | i18n with English, Hindi and regional languages; prints in the facility language |
| Payer schemes | PM-JAY, CGHS, ECHS, state schemes, TPA as configurable payer types with rule sets |

## 6. Customisation model (no code changes per hospital)
| Need | Mechanism |
|---|---|
| Extra fields on forms | `ext` JSON fields with tenant field definitions and validation (CORE-009) |
| Settings by tenant / facility / department | Configuration service resolution order (CORE-009) |
| Code lists (departments, payer types, visit types) | Global indicators and master tables (CORE-010, CORE-032) |
| Number formats (UHID, bills, Rx) | Number series per tenant/facility/period (CORE-011) |
| Workflows and approvals | Workflow hub pipelines and human tasks (CORE-016/017/028) |
| Print formats (Rx, bill, discharge summary) | Document templates per tenant (CORE-014) |
| Branding | Logo, colours and name from runtime config per tenant |
| Modules bought | Licence + feature flags (CORE-008) |

## 7. Deployment topologies
| Topology | For | Shape |
|---|---|---|
| Laptop / local demo | Owner demos, development | Docker Compose: PostgreSQL, Keycloak, MinIO, Valkey, Mailpit + compact platform app + web shell (`make demo`, see `docs/plan/local-demo.md`) |
| Single on-prem server | Clinics, small hospitals, no internet | Same compose profile on one server (8 cores, 32 GB RAM, 1 TB SSD), PostgreSQL queue instead of Kafka, nightly encrypted backup to local disk + off-site copy |
| Hospital data centre | Mid-size hospitals | Kubernetes (k3s or vendor), Helm runtime chart from the customer manifest (DEP-010), streaming replica |
| Cloud (multi-tenant SaaS) | Groups and small hospitals on subscription | Managed Kubernetes + managed PostgreSQL, Argo CD app-of-apps (DEP-011), India region for data residency |

## 8. Phases
- Phase 0 (now): platform foundations, web shell, deploy, standards, first working sign-in, local demo.
- Phase 1: patient registration, OPD queue and consultation, billing with GST, pharmacy dispensing — 10–15 well-specified stories.
- Later phases: IPD/ADT, lab, ABDM integration, payer claims, reporting, patient portal.
