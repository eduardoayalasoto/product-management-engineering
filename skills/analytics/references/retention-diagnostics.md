# Retention diagnostics

Find out why retention is low or has changed, moving from the shape of the curve to a specific cause and a test.

Use it when: retention fell, a cohort looks weak, churn is rising, or you need a plan to improve it. Build the tables first with `references/cohort-analysis.md`.

## Step 1: Read the curve

| Shape | Reading | Look at |
|---|---|---|
| Steep early drop, then flat | Early users who found no value; the rest are stable | Activation and onboarding |
| Gradual steady decline | Weak habit or value fades | Engagement depth, recurring triggers |
| Drops at fixed points (trial end, renewal) | Commercial friction | Pricing, renewal flow, billing failures |
| Curve rises later (smile) | Returning users, seasonal use | Resurrection logic; seasonality |
| Newer cohorts worse than older | Mix changed or product regressed | Channel mix; release timeline |

## Step 2: Separate the causes

Split retention by dimension and compare lines:

- Acquisition channel and campaign (are low-intent users arriving?).
- Plan, company size, role or use case.
- First action taken, time to first value, features used in week one.
- Platform or version; region and language.
- Support contact and incident exposure.

If one segment explains most of the gap, focus there. If all segments move together, suspect a product change, a data issue or seasonality.

## Step 3: Rule out measurement problems

Tracking changes or outages; definition of the retention event changed; incomplete latest period; duplicate or merged ids; time-zone shifts; bots or test accounts.

## Step 4: Form hypotheses

| Hypothesis | Evidence for | Evidence against | Test |
|---|---|---|---|
| Wrong users arriving after a channel shift | | | Compare channel mix; segment retention |
| First value too slow | | | Time-to-value distribution; onboarding experiment |
| A release broke a key flow | | | Error and funnel data around the release date |

## Step 5: Add the "why"

Interview churned and retained users from the same cohort; review a sample of session recordings; read support themes and cancellation reasons. Quantity finds where, quality finds why.

## Step 6: Act

Choose the cheapest test that would confirm the leading hypothesis, run it as an experiment (`references/experiment-design.md`), and track a leading indicator (activation, week-one usage) so you do not wait for monthly retention. Intervention ideas: `/pm:go-to-market` activation and lifecycle plays.

## Deliverable

```
Question: [what changed or what is weak]   Retention definition: [..]
Curve finding: [shape and where]
Segment cuts: [dimension | segments | gap]
Measurement checks: [done / issues]
Hypotheses ranked: [..]
Qualitative evidence: [..]
Recommended test and leading indicator: [..]
```

## How you can tell it worked

- The curve shape is named and linked to a likely cause family.
- Measurement problems were ruled out before blaming the product.
- One ranked hypothesis has a test and a leading indicator.
