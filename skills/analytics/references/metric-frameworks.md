# Metric frameworks by stage and question

Purpose: pick a measurement framework (funnel stages, experience measures, a north-star tree), set stage-appropriate indicators, define feature adoption, and read retention curves.
Use it when: starting to instrument, choosing what to put at the top of a dashboard, or evaluating a new feature's uptake. Dashboard layout and alert rules are in `references/metrics-dashboard.md`; the single value metric method is in `/pm:go-to-market`.

## 1. Choose a framework

| Situation | Use |
|---|---|
| Early growth, bottlenecks in the journey | Five-stage funnel (acquire, activate, retain, earn, refer) |
| Company-wide alignment on value | One north-star metric with inputs |
| Experience and quality of a flow | Five experience measures (below) |
| Mixed maturity | North star on top, funnel stages as operating layers |

**Five-stage funnel**

| Stage | Question | Example measures |
|---|---|---|
| Acquire | How do people find it | Sign-ups, acquisition cost, conversion by channel |
| Activate | When do they first get value | Activation rate, time to first value |
| Retain | Do they return | Day 7 or week 4 retention, rolling retained users |
| Earn | Do they pay | Conversion to paid, revenue per user, expansion |
| Refer | Do they bring others | Referral rate, invitation conversion, viral factor |

Analysis loop: map conversion at each stage, find the biggest drop, learn why with conversations, hypothesize a fix, test it. Rough benchmarks vary widely by product and audience; use your own history and cohorts as the benchmark, not a generic table.

**Five experience measures (and goals, signals, metrics)**

| Measure | Meaning | Example signals |
|---|---|---|
| Happiness | Satisfaction | Satisfaction or recommendation scores |
| Engagement | Depth of use | Actions per session, frequency |
| Adoption | New behavior | Sign-ups, feature activation |
| Retention | Continued use | Day 7 and day 30 retention, churn |
| Task success | Efficiency and effectiveness | Completion rate, time on task, error rate |

Process per goal: state the user behavior that shows success, the signal in data, then the metric with a target. Example: goal "complete purchases faster"; signal "less time in checkout, fewer drop-offs"; metrics median checkout time, completion rate, error rate.

**North-star criteria:** measures value delivered, leads business success, can be influenced by the team, measurable on a regular cadence. Beneath it track breadth (how many), depth (how engaged) and frequency (how often). Examples of shape: weekly active teams completing the core workflow; successful transactions per active buyer; hours of qualified use.

## 2. Indicators by stage

| Stage of the product | Focus |
|---|---|
| Before fit | Activation rate, week-1 retention, time to first value, problem-solution interview signal |
| Growth | Funnel conversion by stage, monthly retained users, feature adoption in new cohorts, expansion proxies |
| Mature | Retention depth, share of heavy users and depth of use, churn-risk indicators by segment, reliability and support-deflection |

## 3. Feature adoption

| Measure | Definition |
|---|---|
| First-use adoption | Users who used it at least once over eligible users |
| Repeat adoption | Users with 2 or more uses over users with a first use |
| Sustained adoption | Users active on it in 3 of the last 4 weeks |
| Time to adoption | Median days from eligibility to first use |
| Depth | Share of the feature's capability used |
| Satisfaction | Feature-specific rating or recommendation score |

Cadence: week 1 adoption and activation; week 4 retention and depth; week 8 satisfaction and business impact. Rough targets for a healthy feature: a third to a half of eligible users try it in 30 days, most adopters complete the core action, and most users who adopt are still active at 30 days; calibrate to your product.

## 4. Reading retention curves

| Shape | Likely meaning |
|---|---|
| Sharp early drop, low plateau | Onboarding mismatch or weak first value |
| Moderate drop, stable plateau | A healthy core with predictable churn |
| Flattening at a low level | Occasional-use product; revisit the value metric |
| Newer cohorts higher | Onboarding or positioning changes are working |

Compare curves across cohorts, never one snapshot ("30-day retention is 20%"). The helper `scripts/metrics_calc.py` builds the tables from an event file (`references/scripts.md`).

## 5. Dashboard layers

Executive layer: five to seven directional measures. Product health: acquisition, activation, retention, engagement. Feature layer: adoption, depth, repeat use, outcome link. Pair each with a target, a threshold, one owner and a decision rule ("if below X, do Y"); annotate releases on charts; show definitions beside charts; use the same window each time; add a short "what changed" note.

## 6. Anti-patterns

| Anti-pattern | Fix |
|---|---|
| Vanity totals without activation context | Pair acquisition with activation and retention |
| One-point retention | Compare cohort curves |
| 30 measures on one screen | Limit by layer |
| No decision rule | Target, threshold, owner and action for each |
| Blended averages across segments | Segment by cohort, plan, channel, region |
| Ignoring seasonality | Compare with the same period a year ago |

## How you can tell it worked

- The chosen framework matches the stage and the question, and each indicator has an owner and a decision rule.
- Retention is shown as cohort curves, with small cohorts marked.
- A new feature has first-use, repeat and sustained adoption defined before launch.
