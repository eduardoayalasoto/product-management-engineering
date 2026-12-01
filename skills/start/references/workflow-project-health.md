# Flow: project-health (score a project or portfolio from evidence)

Purpose: derive a project's status from schedule, budget, scope, quality and risk data, compare it with the status people report, and turn the gaps into dated decisions and a short executive report.
Use it when: asked how a project or portfolio is tracking, before a steering meeting, or when a status looks greener than the evidence.

Method behind it: `/pm:project-management` (health review, risk quantification, capacity, executive reporting).

## Steps

1. **Collect and validate.** For each project gather planned and forecast dates, budget and forecast cost, features planned, added, removed and finished, defects, coverage, the open-risk aggregate and the reported status. If a critical field is missing, say so and stop there for that project: fix the data first.
2. **Score.** Compute the five dimensions (timeline 25, budget 25, scope 20, quality 20, risk 10), the composite, the derived status and the intervention level. Green needs a composite above 80 and every dimension above 60; red is a composite below 60 or any dimension below 40. A script does the arithmetic (`/pm:project-management`, scripts).
3. **Compare with the reported status.** List every project reported greener than derived (watermelons). Ask for the evidence behind each report; do not accept "no problems" as evidence.
4. **Risks.** Re-score with `/pm:risks`. Any score above 18 goes to the sponsor before the review continues. Quantify the top few with expected value if a reserve decision is pending.
5. **Capacity.** Check utilization against the bands (below 60, 60 to 85, 85 to 95, above 95 percent). Flag anyone above 90 or below 60 percent for a reallocation decision (`/pm:capacity-changes`).
6. **Forecast.** Give dates as ranges from the throughput history, with the confidence (`/pm:project-management`, flow forecasting). Refuse a forecast on thin history and say why.
7. **Decide.** For each amber or red project: the cause (cause first), the response (correct, re-plan, escalate, accept), the accountable role from the RACI directory, the date. Escalate along the path in `/pm:project-management` (RACI and contact matrix).
8. **Report.** Draft the executive report: headline with status and trend, decisions needed with options, recommendation, deadline and deciding role, top risks, capacity, next focus. Voice and structure: `/pm:stakeholders`. Propose it; send nothing without approval.

## Cadence

Weekly for one project, monthly for the portfolio (re-rank with the prioritization model, review concentration of correlated risks), quarterly for balance and stop decisions.

## Hand-offs

| Finding | Skill |
|---|---|
| Stale or missing risk entries | `/pm:risks` |
| Unconfirmed external inputs | `/pm:dependencies` |
| Scope or assumption drift | `/pm:capacity-changes`, `/pm:definition` |
| Sponsor or client communication | `/pm:stakeholders`, `/pm:client-governance` |
| Budget variance | `/pm:budget` |
| Ceremony problems | `/pm:cadence`, `/pm:scrum` |

## How you can tell it worked

- Each project shows five dimension scores, derived and reported status side by side, and every watermelon has an explanation.
- Every amber or red has a cause, a response, an accountable role and a date.
- Dates in the report are ranges with a confidence, and the draft report lists decisions with a role and a deadline.
