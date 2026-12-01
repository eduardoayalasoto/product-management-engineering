# Portfolio and delivery KPIs

Purpose: the indicators a project manager or portfolio owner tracks, each with a formula and a target, grouped by delivery, quality, team health, portfolio, strategic value and risk.
Use it when: choosing what to put on a dashboard, setting targets, or checking whether a report mixes motion with value.

Targets are starting points; calibrate them to your history in the first quarter and write the calibrated value next to each KPI.

## Delivery

| KPI | Formula | Target |
|---|---|---|
| Velocity | Work completed per iteration | Stable within 10 percent |
| Predictability | Completed / committed x 100 | 80 percent or more |
| Cycle time | Time from started to done | Decreasing trend |
| Lead time | Time from requested to done | Under 2 iterations |
| Throughput | Items finished per iteration or week | Stable or rising |

Flow measures, percentiles and forecasts: `references/flow-forecasting.md`. Iteration metrics in depth: `/pm:scrum`, `/pm:cadence`.

## Quality

| KPI | Formula | Target |
|---|---|---|
| Defect escape rate | Production defects / items delivered x 100 | Under 5 percent |
| Rework rate | Reopened / completed x 100 | Under 10 percent |
| Test coverage | Covered lines / total lines x 100 | Over 80 percent |

## Team health

| KPI | Formula | Target |
|---|---|---|
| Unplanned work | Unplanned / total work x 100 | Under 20 percent |
| Blocked time | Hours blocked / total hours x 100 | Under 10 percent |
| Work-in-progress limit breaches | Times exceeded / iterations x 100 | Under 15 percent |
| Utilization | Allocated / available x 100 | 70 to 85 percent (75 to 85 average across a portfolio) |

## Portfolio

| KPI | Formula | Target |
|---|---|---|
| On-time delivery | Projects on schedule / total (or within 10 percent of planned timeline) | Over 80 to 85 percent |
| Budget variance | (Actual - budget) / budget x 100 | Within 5 to 10 percent |
| Quality score | Composite rating | Over 85 |
| Strategic alignment | Projects tied to a goal / total, or investment aligned to priorities | Over 80 percent of projects; over 95 percent of investment |
| Risk coverage | Risks with an active plan / total | Over 90 percent |

## Strategic value

| KPI | Target |
|---|---|
| Return achieved: projects meeting their projections within 12 months | Over 90 percent |
| Innovation balance (operate / grow / transform) | About 70 / 20 / 10 |
| Stakeholder satisfaction (executive average) | Over 8.5 out of 10 |
| Time to value after completion | Under 6 months on average |

## Risk

| KPI | Target |
|---|---|
| Exposure | Inside the approved appetite (`references/risk-quantification.md`) |
| Resolution time | Under 30 days medium, under 7 days high |
| Mitigation cost efficiency | Under 20 percent of total EMV |
| Probability accuracy | Over 70 percent of assessments proved right |

## Reading KPIs honestly

- Pair a speed indicator with a quality indicator and a value indicator; activity-only sets (tasks closed, hours logged) show motion, not value.
- Look at four views of value: current value (what users get now), unrealized value (what is still possible), time to market, ability to innovate. Most teams measure only time to market.
- Compare derived status with self-reported status; a gap is the first thing to investigate (`references/health-review.md`).
- Every KPI has an owner, a source, a review date and a decision it informs; a number nobody acts on is removed.

Continuous improvement of the portfolio: capture lessons from every closed project, update probabilities and estimates from outcomes, review whether the prioritization model predicted well, run a short quarterly survey with stakeholders and teams.

## How you can tell it worked

- Each KPI on the dashboard has a formula, a calibrated target, an owner and a source.
- The set covers delivery, quality and value, not only activity.
- The last review changed at least one decision because of a KPI, or removed a KPI nobody used.
