# Budget reporting

Purpose: show budget status in an executive update in a few lines that a reader can verify.

Use it when: preparing a mid-project report, a phase gate or a steering update (`/pm:stakeholders`).

## What to show

| Element | Content |
|---|---|
| Total approved | Budget and currency |
| Spent | Amount and % of total |
| Committed | Amount not yet spent |
| Forecast at completion | Amount, and variance against total |
| Time position | Share of the timeline elapsed, next to share of budget spent |
| Level | Green, Amber or Red by the thresholds in `references/variance-and-forecast.md` |
| Reason | One sentence, cause first |
| Decision needed | Only if Amber or Red: the options and a date |

Example line: "Spent 25,000 of 50,000 (50%) at week 4 of 8 (50%); forecast 52,000, 4% over; Amber, caused by an extra external review; decision needed by next review: absorb from contingency or cut one item."

## Figures follow the voice guide

Whether an update shows numbers is decided by the declared voice guide (`.pm/voice.md`, stakeholders section). If it says no figures, the update states the budget status in words (on plan, at risk, over) and the numbers go in an attachment or on request. If it allows figures, the update shows spent, committed and forecast.

## Rules

1. Cause before impact.
2. Spend and progress together: a bare percent spent says little.
3. Cite the register date and the source (`assets/budget-register.md`).
4. Show contingency used and remaining.
5. If the voice guide says no figures, use the level in words and the date; keep the detail in an attachment.
6. Never hide an Amber by rounding.

## By phase

Add a small table (phase, planned, spent, forecast, level). Use it at phase gates to approve the next phase's funds.

## At closure

Report final spent vs approved, variance and reason, contingency used, and recurring costs that continue (`/pm:measure-operate`).

## How you can tell it worked

- The report shows spent, committed and forecast against the total, with the register date.
- Budget progress sits next to timeline progress.
- Any Amber or Red carries a cause and a requested decision.
- The reader can trace each figure to the register.
