# {{PROJECT_NAME}} · RACI matrix and contact directory

Living document. One row per deliverable or decision; one column per role. Cell values: **R** responsible (does the work), **A** accountable (answers for the result and approves; exactly one per row; may be combined, for example `A/R`), **C** consulted (two-way, before), **I** informed (one-way, after). Leave a cell empty when the role is not involved. Rules and review: `/pm:stakeholders`, RACI matrix. The `pm-registry` tools `raci_check` and `raci_who` read this table.

| Deliverable or decision | Sponsor | Project lead | Scrum lead | Product owner | Developers | QA | Stakeholders |
|---|---|---|---|---|---|---|---|
| Project charter | A | R | C | C | C |  | I |
| Scope change | A | R | C | C | C | C | I |
| Sprint plan | I | A | R | C | R | C |  |
| Release go / no-go | A | R | C | C | C | R | I |
| Executive report | I | A/R | C | I |  |  | I |

## Who to address for what

Use roles, not personal names, unless the project allows names. Fill the channel and the expected response time.

| Role | Address them for | Channel | Expected response | Escalates to |
|---|---|---|---|---|
| Sponsor | Budget, scope and go / no-go decisions | Steering update or direct message | 2 working days | — |
| Project lead | Plan, risks, dependencies, stakeholder requests | Team channel | 1 working day | Sponsor |
| Scrum lead | Sprint events, impediments, team health | Team channel | Same day | Project lead |
