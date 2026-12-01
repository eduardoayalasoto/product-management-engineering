# Discovery and product metrics framework

Purpose: choose a small set of metrics that change behavior, organize them (north star, inputs, health, counter-metrics), and set alert thresholds and review rhythm.
Use it when: starting metrics for a product or feature, auditing a dashboard nobody uses, or defining what a discovery experiment will measure. Operational reporting after launch lives in `/pm:measure-operate`; analysis work in `/pm:analytics`.

## Vocabulary

- **Metric:** anything measurable. **KPI:** a few key quantitative metrics followed over a longer period. **North star metric:** one customer-centered KPI that leads business success.
- Four tests for a good metric: understandable (shared language); comparative (over time, not a snapshot); a ratio or rate (more telling than a raw count); behavior-changing. If a metric will not change what you do, it is a bad metric.
- Types: vanity vs actionable (only actionable ones change behavior); qualitative vs quantitative (the why and the what; you need both, keep talking to customers); exploratory vs reporting; lagging vs leading (a leading signal, such as complaints before churn, shortens the learning cycle).

## Build the framework

| Layer | Count | Definition |
|---|---|---|
| North star | 1 | Best expression of value delivered to users. Must measure value delivery, lead outcomes and be actionable. Define it exactly: formula, source, window |
| Input metrics | 3-5 | Levers that drive the north star; each directly actionable by a team; roughly mutually exclusive and collectively exhaustive |
| Health metrics | 3-5 | Guardrails that should stay stable (errors, latency, support volume, satisfaction, churn); define healthy range and degradation threshold |
| Counter-metrics | 1-2 | Detect optimizing the wrong thing (for daily actives, track session quality) |
| Business metrics | as needed | Revenue, cost, unit economics |

Chain: input -> north star -> business outcome. When a metric becomes a target it stops being a good measure, so every target gets a counter-metric.

## Specify each metric

`Metric | exact definition (numerator, denominator, window) | data source | visualization | owner | target | current | alert threshold`

Alert thresholds per metric: green (healthy range), yellow (investigate), red (act now), plus check frequency, who is alerted, through which channel and expected response time.

## Dashboard layout

Top band: north star with current value and trend versus the last period. Middle: input metrics, each with a sparkline. Lower band: health metrics. Bottom band: business metrics. Pre-launch, define metrics now and mark baselines to be calibrated after launch.

## Review rhythm

| Cadence | What |
|---|---|
| Daily | North star and health glance; operational flows |
| Weekly | Input trends, discussed in the team meeting |
| Monthly | North star, business metrics, goal progress; do inputs still drive the north star? |
| Quarterly | Recalibrate the framework itself |

## Audit steps for an existing dashboard

1. Test each metric against the four criteria. 2. Remove or relabel vanity metrics. 3. Classify leading and lagging. 4. Confirm every key metric is a good one. 5. Pick one problem and dig into the data. Start with fewer, well-instrumented metrics rather than a sprawling board.

## How you can tell it worked

- One north star with an exact definition, 3-5 inputs with owners, and at least one counter-metric.
- Every metric has a threshold and a named person who acts when it turns yellow or red.
- The review rhythm is on a calendar and the last review changed a decision.
