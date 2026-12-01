# Variance and forecast

Purpose: turn the register into a few numbers and a clear reaction. Plain arithmetic, no tooling required.

Use it when: each review (weekly or per sprint), before an executive update, or when someone asks "can we still afford this?"

## Formulas

| Measure | Formula |
|---|---|
| Variance | Planned - Forecast |
| Variance % | Variance / Planned x 100 |
| Spent % | Spent / Total approved budget x 100 |
| Burn rate | Spent in the period / length of the period (for example per week) |
| Remaining budget | Total approved - Spent - Committed (not yet spent) |
| Runway | Remaining budget / burn rate, in periods |
| Forecast at completion | Spent + estimate to complete (bottom-up per item) |

Check: forecast at completion should be near Spent + burn rate x remaining periods. A large gap means one of them is wrong.

## Forecast

Update item by item, not by scaling the total. For each item with work left, ask the owner: what is already spent, what is committed, what else is expected. Write the reason whenever a forecast moves.

## Thresholds and reactions

Set the thresholds in the charter; these are defaults.

| Variance % (project total) | Level | Reaction |
|---|---|---|
| Above -3% (including any underrun) | Green | Note; continue |
| -3% to -10% | Amber | Owner explains the cause; options listed; review next period |
| Beyond -10%, or any use of contingency | Red | Escalate with a decision request: cut scope, add funds, or move the date |
| Burn rate above plan for 2 periods in a row | Amber | Check whether it is early spend or a real overrun |

Apply the same levels to each phase and to items above a stated size.

## Options when over

1. Reduce scope (`/pm:definition`, "out of scope" list).
2. Move work to a later phase.
3. Use contingency, with approval.
4. Ask for more funds, with the cause and the new forecast.
5. Accept and record the risk (`/pm:risks`).

Each decision is logged (`/pm:records`) with date and approver.

## How you can tell it worked

- Variance, burn rate and runway are written at each review with the register date.
- Every Amber or Red level has a cause, options and an owner.
- A moved forecast always has a stated reason.
- Forecast at completion and the burn-rate projection agree, or the gap is explained.
