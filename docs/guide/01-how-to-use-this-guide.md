# 1. How to use this guide

This guide replaces HMS Master v1 Part 1 and Part 2. It is the single source for what we build, how it is structured, and how work is planned and executed by people and AI contributors.

| Reader                             | Read first                                         | Then                                             |
|------------------------------------|----------------------------------------------------|--------------------------------------------------|
| Founders, sales                    | 3 Differentiators, 4 India context                 | 13 Module catalogue, 20 Roadmap                  |
| Architects, leads                  | 5 Fundamentals, 6 Decisions, 7 HLD, 8 Module model | 12 LLD standards, 16 Security, 17 Deployment     |
| Module developers (any contributor) | 8 Module model, 12 LLD standards                   | That module's entry in 13, then its repo's spec/ |
| Whoever plans the week             | 18 Repos and squads, 19 Backlog                    | 20 Roadmap                                       |

**Rules for keeping it true**

- This guide holds decisions, structure and contracts' shape. Field-level specs live in each module repo under spec/, versioned with the code. v1's field tables are carried forward as the seed for those specs, corrected per section 2.

- A change to a decision here is an ADR (section 6) first, then an edit here. Contributors never edit this guide; they propose an ADR in a pull request.

- Every module, event and master code used anywhere must match the registry in sections 9 and 13. New codes are added here first.

- Terms: **Core** = always deployed for every customer. **Module** = sold and deployed only when the customer buys it. **Tenant** = a customer organisation (hospital or group). **Facility** = a physical hospital or clinic under a tenant.
