# 16. Security, privacy and audit

Security is enforced at four layers (edge, identity, database, record), so a bug in one layer does not expose patient data on its own.

| Layer         | Controls                                                                                                                                                                      |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Edge          | TLS 1.2+ only, WAF and rate limits at the gateway, tenant resolved from host or token and checked on every call                                                               |
| Identity      | Keycloak OIDC; MFA mandatory for admin, billing approval and remote access; short-lived access tokens; device and session limits; SSO with hospital directory                 |
| Authorisation | RBAC with data scopes in every module; break-glass access to restricted records with reason, time limit and alert to the privacy officer                                      |
| Database      | Row-level security on tenant_id; separate database roles per module; storage encryption; field-level encryption for Aadhaar, PAN, bank and similar IDs; masked values in logs |
| Record        | Immutable signed clinical entries; append-only audit with hash chain; every read of a restricted record logged                                                                |
| Supply chain  | Dependency and image scanning in CI; signed images; SBOM per release                                                                                                          |
| Operations    | Secrets in a vault; no shared admin accounts; support access by time-boxed grant from the tenant, logged; quarterly access review                                             |
| Testing       | VAPT before each major release and before ABDM certification (WASA testing is part of NABH's HIS/EMR route)                                                                   |

**DPDP readiness (obligations mostly from 13 May 2027):** privacy notice per purpose in the patient's language; consent records with withdrawal; data-principal request workflow (access, correction, grievance, nomination); breach response runbook with Board and patient notification; processor agreements with every sub-processor (cloud, SMS, WhatsApp, AI); data inventory generated from module manifests.

