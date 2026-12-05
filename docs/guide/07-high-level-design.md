# 7. High-level design

All traffic enters through one gateway that authenticates the user and fixes the tenant; Core serves every customer; licensed modules plug in beside it and reach Core and each other only through published -api interfaces and events.

<img src="media/image1.png" style="width:6in;height:5.75893in" alt="High-level design · channels, gateway, Core, modules, data" />

High-level design · channels, gateway, Core, modules, data

The dashed container is what varies per customer: a clinic runs three of those module codes, a teaching hospital runs all of them, on the same Core.

**Request path (example: dispensing a prescription).** Browser → gateway (token checked, tenant and facility fixed) → PHR module API → PHR checks the prescription through EMR's -api (in-process when packed, HTTP when distributed) → PHR writes the dispensation and its outbox event in one transaction → BILL consumes phr.dispensation.completed.v1 and adds the charge line → NUR sees the issued drug on the ward → audit records each write.

**What runs where.** In Compact, everything above the data row is one JVM plus one Angular shell. In Standard SaaS, gateway, Keycloak, Hub and AI Gateway run as their own services and modules are grouped into a few runtimes. In Distributed, each module box is its own service.

