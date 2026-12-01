# Delivery metrics

Measure how reliably and how fast a team delivers, using flow metrics that work with any tracker or with plain files.
Use it when: reporting delivery to a sponsor, asking whether the team is improving, or diagnosing slow delivery. Sprint-level numbers are in `/pm:cadence` (sprint metrics).

## Metrics

| Metric | Definition | Unit |
|---|---|---|
| Velocity trend | Points done per sprint, three-sprint average | Points |
| Throughput | Items done per period | Items per week |
| Cycle time | From work started to done | Days |
| Lead time | From item created (or requested) to done | Days |
| Aging work in progress | Days each open item has been in progress | Days |
| Defect escape rate | Defects found after release divided by all defects found | Percent |
| Planned vs done | Items or points done that were planned at sprint start, divided by planned | Percent |

Write each definition with its start and end event, the states that count and the denominator (`references/metric-definitions.md`). Example: cycle time starts when an item enters In progress and ends when it enters Done.

## How to read them

- Use the median and the 85th percentile of cycle time, not the average; a few long items distort the mean. "85 percent of items finish within N days" is a usable forecast.
- Lead time minus cycle time is waiting time in the backlog; if it is large, the bottleneck is prioritization, not delivery.
- Throughput stable with aging work rising means items are starting but not finishing; lower the work-in-progress limit.
- Velocity up but throughput flat means estimates inflated.
- Defect escape rising while velocity rises means speed is paid for with quality.
- Planned vs done consistently under 80 percent: overcommitment or unstable scope (`/pm:cadence` planning).

## Data hygiene

- Items must change state on the day the work changes state, or times are wrong.
- Exclude cancelled items; report separately.
- Compare like with like: bugs, stories and spikes have different cycle times, so segment.
- Small samples (fewer than 10 items) are indicative only; say so.
- Use aggregates and roles, not names, when reporting.

## Reporting

| Audience | Shows | Rhythm |
|---|---|---|
| Team | Cycle time distribution, aging items, blockers | Each sprint, in the retro |
| Project lead | Velocity trend, planned vs done, throughput, defect escape | Weekly |
| Sponsor | Progress against milestones, forecast range, risks, cause first | Per governance rhythm (`/pm:stakeholders`) |

Give a trend over at least three periods, a range for any forecast, caveats and the next question. A dashboard layout is covered in `references/metrics-dashboard.md`. Never use these numbers to rank people.

## How you can tell it worked

- Every metric has a written definition with start event, end event and denominator.
- Cycle time is reported as median and 85th percentile with the sample size.
- Each report states the trend, a caveat and one decision the numbers support.
