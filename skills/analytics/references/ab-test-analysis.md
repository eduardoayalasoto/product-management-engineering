# A/B test analysis

Evaluate experiment results with statistical rigor and turn them into a clear decision: ship, extend, stop or investigate.

Use it when: judging a finished or running test, checking significance, interpreting split-test data, or deciding whether to ship a variant. Plan tests with `references/experiment-design.md`.

## Step 1: Understand the experiment

Hypothesis; what changed in the variant; primary metric and guardrail metrics; duration; traffic split. Accept summary figures (rates and sample sizes), raw rows (user id, variant, converted, timestamp), a platform export or a description. Read provided files first; compute with a script when raw data is given and save the script.

## Step 2: Validate the setup

| Check | Rule |
|---|---|
| Sample size | Enough for the expected effect. Rough per-variant size for a rate: n = (Z for the chosen confidence x 2 x p x (1 - p)) / MDE squared, where p is the baseline rate and MDE the absolute minimum detectable effect. Flag power under 80% |
| Duration | At least one to two full business cycles so weekday patterns are captured |
| Randomization | Test for sample ratio mismatch (observed split versus planned, chi-squared); a mismatch means do not trust the result |
| Novelty and primacy | Enough time for first-reaction effects to settle |
| External events | Campaigns, outages, holidays during the test |

Flawed tests mislead; report the flaw before the result.

## Step 3: Compute

- Conversion rate for control and variant.
- Relative lift = (variant - control) / control x 100; also report the absolute difference.
- p-value from a two-tailed two-proportion z-test (or chi-squared); significant if below 0.05.
- 95% confidence interval for the difference: the range of plausible true effects.
- Practical significance: is the lift worth the cost and risk to the business?
- Segment effects when data allows, treated as exploratory and corrected for multiple looks.

For revenue-type metrics use the confidence interval to bound best and worst business impact. With raw data, use a statistics library to run the tests.

## Step 4: Guardrails

Check revenue, engagement, load time, errors and support volume. A winning primary metric with degraded guardrails may not be a win.

## Step 5: Decide

| Outcome | Recommendation |
|---|---|
| Significant positive lift, guardrails fine | Ship to everyone |
| Significant positive, guardrail concerns | Investigate trade-offs before shipping |
| Not significant, positive trend | Extend (more data or larger effect needed); underpowered tests usually mean extend, not "no effect" |
| Not significant, flat | Stop; no meaningful difference |
| Significant negative | Do not ship; revert; analyze why |

## Report template

```
## A/B test: [name]   Hypothesis: [..]   Duration: [..]   Sample: [N control / M variant]
Metric | Control | Variant | Lift | 95% CI | p-value | Significant?
Sample check: required per variant [N] at [x%] MDE and 80% power; actual [N]; verdict
Recommendation: [ship / extend / stop / investigate]   Reasoning: [..]
Business impact if shipped: [expected change per period, range]   Confidence: [..]
Caveats: [validity concerns, segments, novelty]
Follow-up: [next test, monitoring plan for 2-4 weeks after launch]
```

Offer next steps: a follow-up experiment, segment cuts, a monitoring query.

## Pitfalls

Peeking and stopping on the first significant day; many metrics with no correction; ignoring sample ratio mismatch; reading a significant tiny lift as a win.

## How you can tell it worked

- The report states setup checks (size, duration, sample ratio) before significance.
- Lift is shown with its confidence interval, not only a p-value.
- The decision names guardrail results and a post-launch monitoring plan.
