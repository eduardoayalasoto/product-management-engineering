# Cohort analysis

Analyze retention, engagement and feature adoption by cohort to find trends in behavior, then pair findings with qualitative follow-ups.

Use it when: studying retention by signup group, feature adoption over time, churn patterns, or the effect of a change on later cohorts. Diagnosis of low retention continues in `references/retention-diagnostics.md`.

## Step 1: Define the analysis

| Choice | Options |
|---|---|
| Cohort | Signup week or month, acquisition channel, plan tier, first feature used, launch date |
| Retention event | A meaningful action (core task, purchase), not just "logged in" |
| Granularity | Daily, weekly, monthly |
| Range | Enough periods for patterns; at least three or four cohorts |

With data: accept CSV, spreadsheet, JSON or query results with a user id, cohort date, activity date and event type. Without data: design the framework and write the query (`references/sql-queries.md`) plus a spreadsheet template.

## Step 2: Validate the data

Check structure and missing values; summarize cohort sizes, date ranges and metrics available; flag duplicates, users with activity before signup, incomplete latest periods (do not compare an unfinished period with finished ones).

## Step 3: Compute

- Retention rate per cohort per period = users active in the period / cohort size.
- Period-over-period change and drop-off points.
- Feature adoption rate per cohort; time to first use.
- Retention curve shape: steep early drop then flat is healthy; continued decline signals a value gap.
- Compare each cohort with baselines.

Output: a retention heatmap (cohorts by periods), line charts of curves, adoption comparison. Save any script used so it can be rerun with new data.

## Step 4: Find patterns

Look for early churn in specific cohorts, late-stage changes, clusters of adoption, seasonal effects. Highlight surprises and deviations.

## Step 5: Follow up

Qualitative: interviews with churned users; surveys of engaged cohorts; session recordings of key flows; win/loss comparison of high and low retention groups. Quantitative: further cuts by segment, experiments.

## Report template

```
## Cohort analysis: [description]   Cohort: [..]   Retention event: [..]   Granularity: [..]
Retention table: Cohort | Size | P1 | P2 | P3 | ... 
Key findings: 1. [finding, supporting data] 2. ...
Comparison: best cohort and why; worst and why; trend (improving, declining, stable)
Benchmarks: period | your rate | reference | gap (only with a cited reference)
Recommendations: [what to investigate or change]
Follow-up queries: [..]
```

## Cautions

- Early cohorts may differ because early users are atypical.
- Seasonal effects can look like trends; check whether differences follow the calendar.
- Small cohorts produce noisy rates; show sizes.
- Do not invent industry benchmarks; cite one or omit.

## How you can tell it worked

- The report states the cohort, retention event and granularity, and shows cohort sizes.
- Incomplete periods are excluded or marked.
- At least one finding is paired with a qualitative or experimental follow-up.
