# 8. Module model: build independent, deploy only what is bought

Every module is built, tested, versioned and released on its own, and every customer gets a deployment manifest that lists only the modules they bought and how they are packed into runtimes. Core never depends on a module; a module depends only on Core and on other modules' published -api artifacts.

### 8.1 Three layers

| Layer                      | Contents                                                                                                                                                                                                                        | Deployed         |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| Platform Kernel            | Tenant and facility setup, IAM (Keycloak), entitlements and feature flags, configuration, masters (Global Indicators and clinical code sets), number series, audit, consent, documents and print, notifications, files, the Hub | Always           |
| Clinical and business Core | Patient master (MPI, ABHA M1), practitioner registry, encounter, order and charge contracts, the Angular shell                                                                                                                  | Always           |
| Modules                    | Everything in section 13: OPD, IPD, EMR, Billing, Pharmacy, Lab and the rest                                                                                                                                                    | Only if licensed |

### 8.2 The module contract

A module is accepted into the product only if it provides all of the following. The module template repo generates the empty skeleton; CI fails a module missing any item.

1.  module.yaml manifest: code, name, version, Core version range, depends-on modules with version ranges, permissions it declares, menus, events produced and consumed, config keys, masters it seeds, licence SKU.

2.  -api artifact: Java interfaces and DTOs other modules may call; OpenAPI file for HTTP; AsyncAPI file for events. Nothing else is public.

3.  -core artifact: domain, application services, adapters, Flyway migrations for its own schema only.

4.  -boot artifact: a runnable Spring Boot app so the module can run as its own service.

5.  UI remote: an Angular Native Federation remote exposing its routes and widgets; the shell loads it only if the tenant is entitled.

6.  Seed data: default masters, print templates, Hub workflows and roles, loaded on enablement.

7.  Behaviour when a dependency is absent: every optional dependency has a declared fallback (for example, Pharmacy without Inventory keeps its own stock; Billing without Insurance treats all patients as self-pay).

8.  Tests: domain unit tests, API and event contract tests, one smoke test per main flow, ArchUnit boundary test.

9.  FHIR mapping (clinical modules): which resources it produces for ABDM.

10. CONTRIBUTING.md and spec/ for contributor work (section 18).

### 8.3 Optional dependencies, without breaking independence

Modules never import each other's internals. They meet in three ways only:

- **Events** for facts ("lab.result.verified"). The producer does not know who listens; if no one listens, nothing breaks.

- **API calls** for queries a screen needs now ("is this drug in stock?"). The caller codes against the -api interface and must handle ModuleNotEnabled.

- **Extension points** for UI and behaviour: a module registers a tab, a card, a print section or a Hub step into a named slot in Core (for example, Lab adds a "Results" tab to the patient chart). Absent module, absent tab.

### 8.4 Deployment profiles from one codebase

The same released artifacts are assembled differently per customer. The assembly is described in a per-customer manifest in the arkaa-deploy repo and built by CI.

| Profile       | Who                                            | How modules are packed                                                                                                                                                                      | Infrastructure                                                    |
|---------------|------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| Compact       | Clinics, nursing homes, single on-site servers | All licensed modules in one Spring Boot runtime + one Angular shell                                                                                                                         | 1 server, 16–32 GB RAM, PostgreSQL, MinIO, Valkey, Docker Compose |
| Standard SaaS | Most cloud tenants, shared                     | Runtimes grouped by load profile: front office (Queue, OPD, Billing), clinical (EMR, IPD, Nursing, Lab), supply (Pharmacy, Inventory), platform services separate; many tenants per runtime | Kubernetes, managed PostgreSQL, Kafka                             |
| Distributed   | Large groups, dedicated cloud                  | Each module its own service, scaled independently                                                                                                                                           | Kubernetes per customer, dedicated database                       |
| Edge + cloud  | Facilities with poor connectivity              | Compact runtime on site is the writer; cloud holds a replica for reporting, backup and ABDM                                                                                                 | 1 on-site server + cloud                                          |

Moving a module from packed to its own service is a change to the manifest, not to code: its in-process calls become HTTP calls through the same interface, and its events move from the in-process registry to Kafka through the same outbox.

### 8.5 Enabling a module for a customer

1.  Super Admin adds the module SKU to the tenant licence.

2.  Entitlement service checks the dependency ranges in module.yaml and blocks the change if a required module is missing.

3.  Deployment pipeline adds the artifact to that customer's manifest (packed) or deploys its service (distributed); Argo CD applies it.

4.  On first start the module runs its migrations and loads seed data for that tenant.

5.  Shell starts showing its menus to roles that hold its permissions.

6.  Disabling reverses steps 5 to 3; data is kept read-only for the retention period.
