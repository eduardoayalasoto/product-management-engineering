# Estimation and flow metrics

Purpose: size work with story points or without them, and measure flow (cycle time, throughput, work in progress, aging) when points are the wrong tool.
Use it when: refinement needs a sizing method, a team asks "why do points mislead us?", or you want forecasts that do not depend on estimates. Forecasting math: `references/velocity-forecasting.md`.

## Story points

Points express relative size: effort, complexity and uncertainty together, not hours. Pick one scale and keep it: the 1, 2, 3, 5, 8, 13 sequence (gaps grow because uncertainty grows), t-shirt sizes mapped to points, or ideal days.

| Points | Complexity | Typical example |
|---|---|---|
| 1 | Trivial | Fix a label or a typo |
| 2 | Simple | Add a field with a simple rule |
| 3 | Small | A new form or basic create and read |
| 5 | Medium | A feature with several components |
| 8 | Large | Several integrations or a complex rule set |
| 13 | Very large | Split it |
| 21 or more | Epic | Must split |

Factors that move an estimate: unknowns, dependencies on other systems or teams, test complexity, data complexity and transformations, amount of interface change.

How to estimate as a team:
1. Pick a reference item everyone knows and call it a 3 (or whatever fits).
2. Each person chooses privately and reveals together (planning poker), so the first number does not anchor.
3. Outliers explain their reasoning first; discuss unknowns, then vote again, at most twice.
4. If disagreement stays wide, the item is unclear: refine or run a spike, then estimate.
5. Anything above 8 is split before commitment.

Rules: the people who do the work give the number; never convert points to hours for a person; never compare velocity across teams; re-estimating after the fact to improve numbers is not allowed.

## When points mislead

Signs: points are negotiated to match a deadline; the same item is "5" for one person and "13" for another; velocity is a performance target; most items cluster in one size. Alternatives:

- **Count items.** If items are roughly similar after splitting, throughput (items done per period) forecasts as well as points and costs no estimation meeting.
- **Right-size by rule.** Split until every item fits one sprint, ideally a few days; then forecast by count and cycle time.
- **Class of service.** Group items (standard, urgent, fixed-date) and watch each group's cycle time.

## Flow metrics

| Metric | Definition | Reading |
|---|---|---|
| Cycle time | From work started to done, per item | Median and the 85th percentile; the long tail shows stuck work |
| Lead time | From request or idea to delivered | What the customer feels; includes waiting in the backlog |
| Throughput | Items done per week or sprint | Basis for count-based forecasts |
| Work in progress | Items started and not done | Keep it low; more items open means longer cycle times |
| Work item age | Time an open item has been in progress | Review the oldest first; older than the 85th-percentile cycle time is at risk |
| Blocked time | Share of time items spend blocked | A target for the impediment process |

Little's relation: average cycle time is about work in progress divided by throughput. Lower work in progress, shorter cycle time, with no extra effort.

A simple count-based forecast: take throughput for the last eight to twelve periods, sample it at random for the number of periods ahead, repeat thousands of times, read the confidence bands (same method as `references/velocity-forecasting.md`). The script in `references/scripts.md` can do it by treating "points" as "items".

Targets as starting points (adapt to context): cycle time under one sprint, work in progress at most the number of developers, throughput stable or rising, defect escape falling, lead time under two sprints.

## Capacity and buffers

Sprint capacity in points is average velocity times availability, adjusted for known leave and holidays:

| Scenario | Availability factor |
|---|---|
| Full sprint, nobody away | 1.0 |
| One member out half the sprint | 0.9 |
| A holiday inside the sprint | 0.8 |
| Several members out | 0.7 |
| Release or on-call heavy | 0.75 |

Commitment layers: committed 80 to 85 percent of adjusted capacity, stretch 10 to 15 percent (optional, only if things go well), buffer 5 to 10 percent for unplanned work and bugs. A hours-based variant: members times days times hours per day times a focus factor of 0.6 to 0.8, then divided by hours per point learned from history.

Example: average velocity 30, availability 0.9, adjusted 27; commit 23, stretch 4.

## Common errors

| Error | Fix |
|---|---|
| Planning at 100 percent of capacity | Plan 80 to 85 percent; keep a buffer |
| All items large | Mix sizes; split the largest |
| Stretch used to hide over-commitment | Stretch is optional work that nobody is blamed for missing |
| Estimating bugs as free | Reserve capacity for them or size them |
| Using one outlier sprint as the baseline | Use the average of the last three |

## How you can tell it worked

- Every committed item is at most 8 points (or fits one sprint by the team's own rule).
- Estimates came from the people doing the work and were revealed together, not announced.
- Cycle time, throughput and work in progress are recorded per sprint and read as trends.
- The capacity calculation is written down and the commitment sits at or below 85 percent of it.
