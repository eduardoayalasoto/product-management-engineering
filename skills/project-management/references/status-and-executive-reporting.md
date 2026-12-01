# Status and executive reporting

Purpose: a fixed structure for the project status report and the executive (portfolio) report, with the status vocabulary, the decisions block and the communication rhythm.
Use it when: writing the weekly or monthly report, preparing a steering input, or checking that a report asks for decisions instead of only describing.

Voice and the plugin's fixed executive report are in `/pm:stakeholders` (use that skill's structure for executive emails). This file adds the portfolio-level content.

## Status vocabulary

- **Green:** on track for scope, time, budget and quality.
- **Amber:** small deviations, manageable by standard actions.
- **Red:** significant problem; needs intervention or a decision above the project.

Derive status from evidence with `references/health-review.md`. Show trend next to status (improving, flat, worsening) and the previous period's status.

## Project status report (weekly, one page)

1. **Headline:** status, trend and one sentence on why.
2. **Progress against plan:** milestones achieved and next, with baseline and forecast dates side by side; buffer burn (`references/schedule-and-critical-path.md`).
3. **Health:** the five dimensions as scores or colors.
4. **Risks and issues:** top five, cause first, owner, next action and date (`/pm:risks`).
5. **Changes:** requests received and decisions (`references/charter-and-scope-baseline.md`).
6. **Decisions needed:** each with options, recommendation, deadline and the deciding role.
7. **Next period focus:** three items at most.

## Executive portfolio report (monthly or quarterly)

| Section | Content |
|---|---|
| Summary and key messages | Overall status; number of active projects and total investment; share on track, at risk, critical; two or three achievements with impact; one or two decisions needed |
| Strategic impact | Per priority: progress, risk level, value delivered |
| Portfolio dashboard | Per project: priority, status, budget used against budget, timeline progress, risk level, value |
| Trend | Shares of green, amber, red over six months |
| Financial | Budget, actual, committed, available, variance and forecast; investment by category; return expected, value delivered, value at risk, acceleration options |
| Achievements | Milestones completed with business, strategic and stakeholder impact |
| Critical issues and decisions | Per issue: project, impact, cause, options with cost, time and risk, recommendation, decision date, decision maker |
| Requests | Investment or resource asks with justification, amount, expected return, decision date |
| Risk and opportunity | Top five risks (probability, impact, mitigation status, owner, action date); opportunities; appetite against exposure; concentration; mitigation coverage |
| Resources and capacity | Utilization by department, conflicts, skill gaps, key-person dependence, next quarter outlook |
| External factors | Market, competition, regulation, technology changes affecting priorities |
| Forward look | Next quarter priorities with success metrics; recommendations (rationale, impact, investment, risk of delay); optimization options (reallocation, scope adjustments, acceleration, pivots) |
| KPIs | Table with this period, previous, year to date, target, trend (`references/portfolio-kpis.md`) |
| Appendix | Project reports, financial detail, full risk register, resource matrix, stakeholder feedback |

Close with who prepared and reviewed it, the next report date and the topics planned for the next one.

## Rhythm

| Audience | Needs | Format | Frequency | Owner |
|---|---|---|---|---|
| Sponsors | Status, risks, decisions | Dashboard and short meeting | Weekly | Project manager |
| Steering group | Progress, issues, change requests | Report and meeting | Every two weeks to monthly | Project manager |
| Team | Tasks, blockers | Short live check and written notes | Daily | Technical lead |
| Stakeholders | Progress, testing needs | Newsletter or note | Every two weeks | Product owner |

Replace status-broadcast meetings with short written updates (progress, plans, problems) and keep live time for decisions. Who receives what: `references/raci-and-contact-matrix.md`.

## Writing rules

- Lead with what the reader must decide or know; detail after.
- Cause before effect; name the deciding role and the deadline.
- Each number has its source and date; each acronym is explained the first time.
- Report ranges for forecasts, not a single date (`references/flow-forecasting.md`).
- Do not hide a red: a late red costs more than an early one.

## How you can tell it worked

- Each report opens with status, trend and the decisions needed, and every decision names a role and a deadline.
- Baseline and forecast dates appear together, and every red or amber has a cause and an owner.
- Readers did not need to ask for the source of a number.
