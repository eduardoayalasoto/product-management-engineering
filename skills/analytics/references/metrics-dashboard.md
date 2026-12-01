# Metrics dashboard

Design a product metrics dashboard with the right metrics, definitions, visualizations, review cadence and alert thresholds.

Use it when: creating a dashboard, defining key performance indicators (KPIs), setting up product analytics, or building a monitoring plan. The north-star method is in `/pm:go-to-market`; metric spec details in `references/metric-definitions.md`.

## Terms

- **Metrics**: everything measurable. **KPIs**: a few key quantitative metrics tracked over a longer period. **North-star metric**: one customer-centric KPI that leads business success.

## Four criteria for a good metric

1. Understandable: creates a common language.
2. Comparative: shown over time or against a group, not as a snapshot.
3. A ratio or rate: more revealing than a raw count.
4. Behavior-changing: if a metric will not change what you do, it is a bad metric.

## Metric types

| Pair | Meaning |
|---|---|
| Vanity vs actionable | Only actionable metrics change behavior |
| Qualitative vs quantitative | Quantitative says what, qualitative says why; keep talking to customers |
| Exploratory vs reporting | Explore data for surprises; report on known metrics |
| Lagging vs leading | Leading indicators (for example complaints before churn) give faster learning |

## Five actions

1. Audit current metrics against the four criteria.
2. Update dashboards so key metrics are good ones.
3. Identify vanity metrics and use them carefully.
4. Classify leading and lagging indicators.
5. Pick one problem and dig deep into its data.

## Step 1: Layers

| Layer | Content |
|---|---|
| North star | The single value-delivery metric |
| Inputs (3-5) | Levers that drive it |
| Health | Guardrails: latency, error rate, satisfaction, support volume |
| Business | Revenue, cost, unit economics (`references/saas-metrics.md`) |

## Step 2: Specify each metric

| Metric | Definition (numerator, denominator, window) | Data source | Visualization | Target | Alert threshold |
|---|---|---|---|---|---|

## Step 3: Layout

```
[ NORTH STAR: metric, value, trend vs last period ]
[ Input 1 sparkline ] [ Input 2 sparkline ]
[ Input 3 sparkline ] [ Input 4 sparkline ]
[ HEALTH: latency | error rate | satisfaction ]
[ BUSINESS: recurring revenue | acquisition cost | lifetime value | churn ]
```

Put the question the viewer must answer at the top; show target and previous period next to the value; use rates and trends rather than isolated numbers; mark incomplete periods.

## Step 4: Review cadence

| Frequency | Content |
|---|---|
| Daily | Operational health: errors, latency, critical flows |
| Weekly | Input metrics and engagement trends |
| Monthly | North star, business metrics, objective progress |
| Quarterly | Strategic review and metric recalibration |

## Step 5: Alerts

Define which thresholds trigger investigation, who is alerted and by which channel, and the expected response time. Prefer few, meaningful alerts; start from a normal range seen in history, not a guess. Tie each alert to a first diagnostic step (`references/usage-data-investigation.md`).

## Step 6: Tools

Choose by context: a product analytics tool for behavior, a SQL-based dashboard tool for business tables, an operations monitoring tool for health. Pick the one the team already operates.

## Output

A markdown specification with the metric table, layout, cadence and alert rules.

## How you can tell it worked

- Every metric has a definition, source, target and alert threshold.
- Each metric passes the behavior-changing test, with a named owner.
- Review cadence and alert recipients are written down.
