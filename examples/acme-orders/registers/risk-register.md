# Risk register · Acme Orders

| ID | Risk (cause → event → effect) | Category | P | I | Score | Early signal | Triggers on | Mitigation | Plan B | Owner | Next review | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-001 | Because the payments sandbox is not provisioned, checkout tests could not run, and the beta slips | External dependency | 4 | 5 | 20 | No sandbox credentials by Mar 6 | 2026-03-09 | Escalate to the payments team lead | Use the mock gateway for the beta | Engineering | 2026-03-02 | Open |
| R-002 | Because only one engineer knows the pricing engine, a leave could stall it, and pricing work stops | Capacity | 2 | 4 | 8 | Leave request filed | 2026-03-25 | Pair on the pricing module | — | Product | 2026-03-20 | Open |
| R-003 | Because legal has not reviewed the terms page, launch could be blocked | Compliance | 3 | 3 | 9 | — | — | — | — | — | — | Open |

## Closed

| ID | Risk | Closure | Date | Lesson |
|---|---|---|---|---|
