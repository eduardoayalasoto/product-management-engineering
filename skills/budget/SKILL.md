---
name: budget
description: "Use when a product or project needs a budget or cost control: building the budget by category and phase, tracking planned vs committed vs spent vs forecast, computing burn rate and variance, deciding the reaction when spend drifts, contingency and approval of changes, a simple earned-value view (planned value, earned value, actual cost, SPI, CPI) that compares spend with schedule and scope delivered, reporting budget in an executive update, and closing the budget at project end. Works on a Markdown register; any finance or tracking tool is an optional adapter."
---

# Budget and cost control

Money is a constraint like time and scope. This skill keeps one register, reviewed on a fixed rhythm, so the question "are we on budget?" has a checkable answer.

## The four numbers

| Number | Meaning |
|---|---|
| Planned | Approved budget for the item |
| Committed | Promised but not yet paid (orders, contracts, booked effort) |
| Spent | Already incurred |
| Forecast | Expected final cost of the item (spent plus what is still expected) |

Variance = Planned - Forecast. Negative means over budget.

## Routine

1. Build the budget at charter time by category and phase (`/pm:definition`, `references/budget-model.md`). Reserve contingency separately.
2. Record every commitment and cost in `assets/budget-register.md`; one row per item.
3. At each review (weekly or per sprint, `/pm:cadence`), update Committed, Spent and Forecast, then compute variance and burn rate (`references/variance-and-forecast.md`).
4. Compare spend with schedule and scope delivered using the earned-value view (`references/earned-value-lite.md`).
5. React by threshold: inside tolerance, note it; over it, escalate with a decision request (`/pm:stakeholders`).
6. Report in the executive update (`references/budget-reporting.md`).
7. Any change to the approved budget goes through change control (`/pm:capacity-changes`) and is logged as a decision (`/pm:records`).

## Rules

- Currency and period are stated once at the top of the register.
- Forecast is a judgment, not arithmetic: change it when you learn something, and write why.
- Contingency is released only with a recorded approval.
- A figure in a report cites the register date.
- Cost risks are tracked in `/pm:risks`; supplier commitments in `/pm:dependencies`.

## References

| File | Use it when |
|---|---|
| `references/budget-model.md` | Building the budget: categories, phases, contingency, approval |
| `references/variance-and-forecast.md` | Computing variance, burn rate and forecast; choosing the reaction |
| `references/earned-value-lite.md` | Checking whether spend matches progress, with plain formulas |
| `references/budget-reporting.md` | Showing budget in an executive update or at a phase gate |

Template: `assets/budget-register.md`.

## How you can tell it worked

- Every row has an owner and a status, and the register date is within the last review period.
- Variance and burn rate are computed at each review and the reaction is written next to them.
- Every change to the approved budget has a recorded approval.
- The executive update shows spent, committed and forecast against the total, with the register date, unless the declared stakeholder voice (`.pm/voice.md`) says no figures: then it states the budget status in words and the numbers go in an attachment (`references/budget-reporting.md`).
