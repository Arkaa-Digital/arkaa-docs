# 19. Backlog and daily autonomous execution

The backlog lives as files in arkaa-docs/backlog/, small enough that one contributor session finishes one story; scheduled sessions pick ready stories by themselves, and a human spends about 20 minutes a day merging and answering questions. Nothing depends on one AI vendor: the same files drive both squads.

### 19.1 Backlog structure

arkaa-docs/backlog/  
epics/EPIC-PHR-01-dispensing.md  
stories/PHR-014-ip-indent-issue.md  
research/PHR-research-brief.md  
board.md \# generated: ready / in progress / blocked / done

Each story file starts with a header the scheduler reads:

id: PHR-014  
title: Issue IP indent against ward request  
repo: arkaa-module-pharmacy  
type: build \# research \| spec \| build \| test \| fix \| docs  
status: ready \# draft \| ready \| in-progress \| review \| blocked \| done  
size: M \# S \< 150 lines, M \< 400; L must be split  
depends_on: \[PHR-011, CORE-042\]  
contracts: \[phr openapi v1: /indents, event phr.indent.issued.v1\]  
spec: spec/ip-indent.md  
files_hint: \[pharmacy-core/.../application/indent/\]

Below the header: user story, acceptance criteria as Given/When/Then, out-of-scope list, test list. A story is **ready** only if its dependencies are done, its spec exists, and its contracts are published.

### 19.2 How a module goes from idea to code

1.  **Research brief** (type research, 1 session): contributor studies Indian practice, regulations and two or three competitor products for that module, within a fixed search budget, and writes research/\<module\>-research-brief.md: must-haves, India-specific rules, risks, open questions.

2.  **Human review** (15 minutes): approve, trim scope, answer questions.

3.  **Spec and contracts** (type spec, 1–3 sessions): contributor writes spec/ files and draft OpenAPI and AsyncAPI; human approves contracts, because they bind other modules.

4.  **Story split** (1 session): contributor generates the epic's stories with dependencies and sizes.

5.  **Build, test, fix** (many sessions): one story per session, in dependency order.

6.  **Module acceptance**: smoke tests of the module's flows pass in the integration environment; module version released.

### 19.3 The daily schedule

Subscription plans meter usage in rolling windows; the schedule below spreads sessions across the day so each window is used and no session waits on a person.

| Slot (IST) | Session                                                                                             | Tool                                   | Output                  |
|------------|-----------------------------------------------------------------------------------------------------|----------------------------------------|-------------------------|
| 06:00      | Planner: refresh board.md, pick the day's ready stories respecting dependencies, write the day plan | squad alpha (scheduled)                     | ops/day-plan.md         |
| 07:00      | Builder 1: first story                                                                              | squad alpha (scheduled)                     | PR + log entry          |
| 09:00      | Human: merge or reject PRs, answer questions.md                                                     | Founder / lead                         | 20 minutes              |
| 12:00      | Builder 2: next story, or research brief                                                            | either squad                        | PR or brief             |
| 17:00      | Reviewer: review open PRs against the checklist; second-opinion tool from the builder               | the other squad | Review comments         |
| 21:00      | Builder 3: fixes from review, then next story                                                       | either squad                        | PR updates              |
| 23:30      | Reporter: daily summary of done, blocked, questions                                                 | squad alpha (scheduled)                     | Message to the founders |

Tune the number of builder slots to the plan's limits; the planner never schedules more stories than slots.

### 19.4 Token discipline

- Contributors never load this guide whole; they load CONTRIBUTING.md, docs/context.md, the story file, its spec, and the listed files.

- Research has a search budget per brief and cites its sources; findings are written once to the brief and reused.

- Repeated failures stop the session: two red CI runs on the same cause → mark blocked with the error, do not loop.

- Generated code follows the template, so reviews compare against a known shape instead of reading everything.

- Weekly: a cleanup story per active repo refreshes docs/context.md and removes dead code, keeping future sessions short.

### 19.5 Setting it up

1.  Create the GitHub organisation repos in 18.1 from the template.

2.  Load Phase 0 epics and stories (section 20) into backlog/.

3.  Create scheduled tasks for the planner, builders, reviewer and reporter with runbooks that point at backlog/board.md and the repo rules.

4.  Protect main on every repo: CI green and one human approval required.
