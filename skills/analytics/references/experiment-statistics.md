# Experiment statistics for product decisions

Purpose: the statistical ideas a product manager needs to size a test, avoid common errors and read the result as a decision, plus a launch checklist and a readout template.
Use it when: you are about to plan a test, must explain a result to someone who asks "is it significant", or need to rank which experiments to run. The planning card is in `references/experiment-design.md` and the analysis steps in `references/ab-test-analysis.md`; this file adds the concepts, the extra experiment types and the ranking.

## 1. Core ideas in plain words

| Term | Meaning | Use |
|---|---|---|
| p-value | How surprising your data would be if there were truly no effect | Small means the data fits "no effect" poorly. It is not the probability that the variant is best |
| Confidence interval | A plausible range for the true effect | Narrow: precise. Wide: uncertain. If it spans zero (no effect), the direction is not established |
| Minimum detectable effect (MDE) | Smallest change worth acting on | Set it from the business value of a change, not from hope; smaller MDE means a much larger sample |
| Power | Chance of detecting a true effect of at least the MDE | Aim for 80%; higher power needs more users |
| False positive | Claiming an effect that is not there | Controlled by the significance level (commonly 5%) |
| False negative | Missing a real effect | Controlled by power; an underpowered test cannot show "no effect" |
| Practical significance | The effect is big enough to matter | Compare the interval with the implementation cost and the strategic measure |

**Inputs for a rate test:** baseline rate, MDE (absolute points or relative uplift), significance level, power. **Outputs:** sample per variant, total, runtime from traffic. The helper `scripts/sample_size.py` (`references/scripts.md`) does this with the normal approximation. Halving the MDE needs about four times the sample.

## 2. Experiment types

| Type | What | Best for | Cost |
|---|---|---|---|
| Two-variant (A/B) | One control against one change | Confident, directional decisions | Needs enough traffic |
| Multivariate | Combinations of several factors | Finding interactions | Much larger sample |
| Holdout | A share of users never receives the change | Measuring the lasting, incremental effect of a broad program | Delays value for the holdout group |

## 3. Metric roles

- **Primary:** one metric that decides ship or not, aligned with user value and the business goal.
- **Guardrails:** things that must not get worse (errors, speed, churn proxy, support contacts) with a harm threshold each.
- **Diagnostic:** explain why it moved; do not gate on them unless fixed in advance.

## 4. Stopping rules and traps

Fix before launch: the sample per group, the minimum duration (whole weeks to cover weekday and weekend behavior), and guardrail-breach limits that pause the test.

Avoid: peeking repeatedly with a fixed-horizon method; changing the success metric mid-test; slicing into segments afterwards without correction; changing targeting or implementation during the run; running many overlapping changes without isolation.

- **Novelty:** a short spike because it is new. **Primacy:** early exposure biases later behavior. Run long enough to stabilize, check returning users and later cohorts separately, and repeat high-stakes tests.
- **Sample ratio mismatch:** if the observed split differs from the planned one more than chance allows, the assignment or logging is broken; do not trust the result.
- **Instrumentation drift:** compare event volumes before and during the test.
- **Wide interval, significant result:** significant does not mean precise.

## 5. Rank experiments by learning per effort

Score impact (potential upside), confidence (strength of evidence) and ease (cost, speed, complexity), each 1-10. Score = impact x confidence x ease / 10. Run the highest first, but prefer a cheap test of the riskiest assumption over a large test of a safe one (`/pm:discovery`).

## 6. Pre-launch checklist

- Hypothesis complete: if we change [intervention], then [metric] will change by [direction and size] because [behavioral reason]; includes audience, minimum effect and failure condition.
- Metric definitions frozen; instrumentation validated; assignment checked to be random and sticky.
- Sample and duration approved; rollback plan written; the decision for each outcome agreed in advance.

## 7. Readout template

1. Hypothesis and scope. 2. Setup and quality checks (split, duration, drift). 3. Primary metric effect size with interval. 4. Guardrail status. 5. Segment observations (only those planned in advance). 6. Decision: ship, iterate or reject, with the threshold it was judged against. 7. Follow-up experiments. Record it with the card and data (`/pm:records`).

## How you can tell it worked

- Every test has a sample size derived from baseline, MDE, significance level and power, and its run length covers whole weeks.
- Results report the effect with its interval and guardrail status, never only a p-value.
- The readout states the decision and was judged against criteria set before launch.
