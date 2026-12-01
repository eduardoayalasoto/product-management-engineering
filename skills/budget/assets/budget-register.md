# Budget register

Currency: <state it, for example EUR>. Amounts are plain numbers. Register date: <YYYY-MM-DD>. Total approved budget: <number>. Contingency reserve: <number>.

Status values: Planned, Committed, Spent, Cancelled. Variance = Planned - Forecast (negative means over budget).

| ID | Item | Category | Phase | Planned | Committed | Spent | Forecast | Variance | Owner | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B-001 | Example: external design review | Services | Build | 4000 | 4000 | 1500 | 4200 | -200 | Project lead | Committed | Scope grew by one session; approved in D-007 |

## Phase and total summary

| Phase | Planned | Committed | Spent | Forecast | Variance | Remaining (Planned - Spent) |
|---|---|---|---|---|---|---|
| Plan | | | | | | |
| Build | 4000 | 4000 | 1500 | 4200 | -200 | 2500 |
| Launch | | | | | | |
| Total | 4000 | 4000 | 1500 | 4200 | -200 | 2500 |

## Review log

| Date | Change | Reason | Approved by |
|---|---|---|---|
