# Flow: setup-metrics (north star, input and health metrics, alerts)

Purpose: define the single metric that captures delivered value, the levers that drive it, the guardrails that must hold, and the thresholds that trigger action.
Use it when: a product is pre-launch or just launched, the current metric "feels wrong", teams need alignment, or goals need measurable inputs.

## Steps

| # | Step | Skill | Output |
|---|---|---|---|
| 1 | Ask: product or area, stage (pre-launch, recent, mature), business goals, existing metrics and what is broken, analytics tools | `/pm:measure-operate` | Context |
| 2 | Classify the business game: **attention** (time and engagement), **transaction** (purchases), **productivity** (efficiency gains). The game decides what kind of north star fits | `/pm:analytics` | Game |
| 3 | Propose 2 to 3 north star candidates; test each against seven criteria: expresses delivered value, leads revenue, measurable, understandable by the whole team, actionable, not a vanity metric, not gameable without delivering value. Recommend one with rationale. Revenue alone is a lagging indicator; daily active users counts only if active use equals value | `/pm:analytics` | North star with formula, source, time window |
| 4 | Define 3 to 5 input metrics that directly drive it, each ownable by a team, together mutually exclusive and collectively exhaustive in explaining movement | `/pm:measure-operate` | Input table |
| 5 | Define 3 to 5 health metrics that should stay stable (errors, latency, support volume, satisfaction, churn) with healthy range and degradation threshold | `/pm:measure-operate` | Health table |
| 6 | Define 1 to 2 counter-metrics that reveal optimizing the wrong way (for daily users, session quality) | `/pm:measure-operate` | Counter table |
| 7 | Set thresholds per metric: green, yellow (investigate), red (act now, escalate) and check frequency | `/pm:measure-operate`, `/pm:risks` | Threshold table |
| 8 | Write the dashboard spec and save it; log the decision | `/pm:records` | File |

## Dashboard spec

North star (name, precise definition, current value if known, target); input table (metric, definition, owner, target, current); health table (metric, healthy range, yellow, red); counter table (metric, why it matters, what to watch for); metrics tree (north star, each input with the team or action that drives it, the counter-metric with its degradation signal); implementation notes (data source per metric, refresh frequency, tool suggestions); review cadence (daily glance at north star and health, weekly input trends in the team meeting, monthly deep dive on whether inputs move the north star, quarterly reassessment of the framework itself).

For a north-star-only request also show a validation table (criterion, pass yes or no, notes), a constellation (north star to inputs to team actions) and the anti-patterns avoided, such as why daily users or revenue were not chosen. Revisit annually or when the business model changes.

## Rules

- Prefer fewer metrics, well instrumented, to a dashboard nobody checks.
- When a metric becomes a target it stops being a good measure; counter-metrics guard against that.
- Pre-launch metrics are defined now but baselines need calibration after launch.
- Offer next: queries to compute the metrics and cohort baselines (`references/workflow-analyze-data.md`), goals built on the framework (`references/workflow-plan-roadmap.md`), a weekly metrics review in `/pm:cadence`.

## How you can tell it worked

- The north star has a formula, data source and time window, and passes all seven criteria in writing.
- Every metric has an owner, a target and green, yellow and red thresholds.
- At least one counter-metric exists, and each metric names where its data comes from.
