# 20. Roadmap, phases and open decisions

Phase 1 sells the three differentiators (discharge speed, no-deploy changes, pay-per-module) on the modules a first private hospital needs; certification-driven work follows once there are live sites to certify.

<img src="media/image3.png" style="width:6in;height:4.13393in" alt="Roadmap · 5 phases, each with its gate" />

Roadmap · 5 phases, each with its gate

The gate between Phase 3 and 4 comes from NABH: software certification needs at least three operational hospital deployments and a valid ABDM M3 certificate.

**Phase 0 epics (the first backlog to load):** CORE-01 platform repo and shared kernel; CORE-02 Keycloak realm and IAM adapter; CORE-03 tenant, facility and department setup; CORE-04 masters with Global Indicators; CORE-05 number series; CORE-06 audit and consent; CORE-07 documents and print; CORE-08 notifications; CORE-09 Hub engine with pipeline steps; CORE-10 module template and SDK; CORE-11 Angular shell with remote loading; CORE-12 CI, GitOps and Compact profile; CORE-13 patient master with ABHA M1.

**Open decisions for the founders**

- [ ] Cloud provider and Indian region for Standard SaaS (affects managed PostgreSQL, Kafka and AI model hosting).

- [ ] AI model provider for production, given data-residency terms.

- [ ] Licence price per module and per bed, in INR, and the starter bundles in section 3.

- [ ] Whether the Hub's visual editor ships in Phase 1 or Phase 2 (text editing works from Phase 0).

- [ ] Which hospital is the Phase 1 pilot, and which of its workflows become the first shipped Hub templates.

