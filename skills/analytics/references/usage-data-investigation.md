# Usage data investigation

A step-by-step method for answering "why did this metric move?" without jumping to a story. The goal is a short list of verified causes and the next action.

Use it when: a dashboard metric dropped or spiked, a stakeholder asks what happened, or an alert fired.

## Step 1: Restate the question exactly

Which metric, which definition (`references/metric-definitions.md`), which period, versus what comparison (previous period, same period last year, forecast), and how large is the change relative to normal variation? Check history first: a movement inside the usual range is not an event.

## Step 2: Check the data

| Check | Why |
|---|---|
| Latest period complete? | Partial days or lagging loads look like drops |
| Pipeline or tracking changes, outages, deploys | Instrumentation breaks mimic behavior changes |
| Definition or filter changes | A changed rule moves the number without changing behavior |
| Duplicates, test accounts, bots | Inflate or distort counts |
| Time zone and calendar (holidays, weekends, month length) | Common false alarms |

If the data is wrong, fix it and stop here.

## Step 3: Decompose

Break the metric into its parts and see which part moved.

- Arithmetic: a rate = numerator / denominator; check which changed. A total = users x frequency x per-use value; check each.
- Funnel: which step changed?
- Dimensions: segment by channel, platform, region, plan, cohort, new versus returning, version. Find the segment with the largest contribution to the change (change in segment size x rate, plus change in rate x size).
- Mix versus rate: did the segment mix shift, or did the rate inside segments shift? Mix shifts are common after campaigns.

## Step 4: Line up the timeline

Place events on the same time axis: releases, experiments, campaigns, pricing changes, incidents, competitor moves, seasonality, outages. Look for the earliest date the movement began and what changed just before.

## Step 5: Test explanations

| Candidate cause | Prediction if true | Check | Result |
|---|---|---|---|
| Release X broke flow Y | Drop only on affected version; error rate up | Segment by version; error logs | |
| Campaign brought low-intent users | Mix shift; lower rate in new channel | Channel split | |

Prefer explanations that predict something you can check. Mark each cause confirmed, rejected or unproven; do not present an unproven one as fact.

## Step 6: Size and decide

Estimate the impact in the metric and in business terms (a range, labeled as estimate). Recommend: monitor, fix, roll back, run a test, or accept as normal. Name an owner and a date.

## Step 7: Prevent a repeat

Add an alert or a decomposition view to the dashboard (`references/metrics-dashboard.md`), and record the finding in the decision or lessons log (`/pm:records`).

## Report template

```
Question | Metric definition | Movement and normal range
Data checks | issues found and fixed
Decomposition | which parts moved | segment contributions
Timeline | events near the start
Causes | confirmed / rejected / unproven, with evidence
Impact estimate (range) | Recommendation, owner, date
Prevention | alert or view added
```

## Privacy

Work with aggregates; avoid pulling user-level personal data unless needed, and keep it out of shared notes.

## How you can tell it worked

- Data validity was checked before any cause was proposed.
- Causes are labeled confirmed, rejected or unproven with evidence.
- The report ends in a recommendation with owner, date and a prevention step.
