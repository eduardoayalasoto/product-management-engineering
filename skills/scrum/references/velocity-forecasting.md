# Velocity forecasting

Purpose: turn sprint history into probabilistic forecasts (ranges with confidence) instead of single numbers, and read them honestly.
Use it when: stakeholders ask "when will it be done?", you plan several sprints ahead, or someone quotes a single velocity as a promise. The script that runs this: `scripts/velocity_analyzer.py` (`references/scripts.md`).

## Why ranges

Delivery is uncertain; a single number hides that. A forecast built from the team's own history states a range and how likely each part of it is, supports decisions (scope, date, hiring), and improves as data accumulates.

Principles: use actual performance, state confidence, give ranges, recalibrate with every sprint.

## Core idea of Monte Carlo

For each of thousands of simulated futures: sample a velocity for each future sprint from history, add them up, record the total. Then read percentiles. "X percent confidence of at least N points" means X percent of simulated futures delivered N or more, so the 70 percent figure is the 30th percentile of the sorted totals.

| Confidence | z-score (normal approximation) | Reading |
|---|---|---|
| 50% | 0.67 | Median outcome |
| 70% | 1.04 | Moderate confidence; common planning figure |
| 85% | 1.44 | High confidence |
| 95% | 1.96 | Very high; use for hard commitments |
| 99% | 2.58 | Extreme |

One sprint, approximation: mean minus z times standard deviation gives the figure delivered at that confidence.

## Three sampling methods

| Method | How | Good for | Weakness |
|---|---|---|---|
| Historical resampling | Pick past velocities at random, with replacement | Small, odd-shaped data | Ignores trend; assumes the past repeats |
| Normal | Draw from a normal curve with the history's mean and spread, floored at zero | Stable teams with 6+ sprints | May invent impossible values; assumes symmetry |
| Bootstrap | Resample the history to get a mean and spread, then draw from that curve | Few sprints; wants sampling uncertainty included | More complex; needs enough data |

The script offers `--method normal` (default) and `--method bootstrap` (resampling).

## Reading the output

Sample reading for six sprints ahead: 50 percent, 120 points; 70 percent, 105; 85 percent, 90; 95 percent, 70. Plan scope against the 70 or 85 percent figure; use the 50 percent figure only as an optimistic case.

Probability of a target: share of simulated futures at or above the target.

| Probability | Risk | Recommendation |
|---|---|---|
| Above 85% | Low | Proceed |
| 70 to 85% | Moderate | Add buffer, monitor |
| 50 to 70% | High | Reduce scope or extend the date |
| Below 50% | Very high | Replan |

Coefficient of variation (standard deviation over mean) classifies stability: up to 15 percent low, to 25 moderate, to 40 high, above 40 very high. A high value means present ranges, not points, and fix sizing and the definition of done first. A trend line (slope over the last six sprints, relative to the mean): above 15 percent per sprint strong improvement, above 8 improvement, within minus 5 stable, below minus 8 decline, below minus 15 strong decline. Outliers: more than two standard deviations from the mean; investigate the cause before deciding whether to keep them in the data.

## Where to use it

- **Sprint planning:** plan to the average completed work of the last three sprints; a range tells the product owner how much to trust the goal.
- **Release planning:** estimate when a set of items will land, with dates at stated confidence; make go or no-go decisions on it.
- **Stakeholder communication:** "70 percent confident we deliver X by date Y"; show risk scenarios with options; pair with the plan in `/pm:cadence`.

## Adjustments

- **Trend-adjusted:** fit a line through recent velocities and project it, then sample around it. Use only when the cause of the trend is known.
- **Seasonal:** holidays and budget cycles; derive multipliers from earlier years (for example 0.7 during a holiday period) and apply them to the matching sprints.
- **Capacity-based:** divide velocity by capacity (people-days) to get points per person-day, then multiply by future capacity. Use when the team changes size; see `/pm:capacity-changes`.
- **Several teams:** dependent work follows the slower team; model with minimum and maximum operations and add coordination overhead; treat each dependency in `/pm:dependencies`.
- **Planned and unplanned work apart:** platform and support teams forecast the planned part with narrow bands and give the total wide ones.

## Pitfalls

| Pitfall | Remedy |
|---|---|
| Too few sprints | At least six to eight; below that say the bands are wide |
| Mixed team compositions or processes | Use only data since the last structural change |
| False precision ("23.7 points") | Round; say approximately |
| Ignoring holidays and team changes | Adjust the data or the forecast; keep notes per sprint |
| Treating the forecast as a guarantee | Calibrate: compare predicted bands to actuals each quarter |
| Points inflated by pressure | Never make velocity a target |

## Calibration

Track whether actuals fall inside the stated bands: accuracy (how often), calibration (do 70 percent bands hold 70 percent of results?), bias (consistently optimistic or pessimistic?), resolution (is the range narrow enough to decide with?). Recompute after every sprint and revisit the method each quarter.

Examples from practice: a new team with ten sprints between 15 and 25 used resampling, added a 30 percent buffer for the learning curve and updated every two sprints; its accuracy rose from 60 to 85 percent. A seasonal team with holiday effects improved Q4 accuracy from 40 to 80 percent with multipliers. A platform team with urgent requests split planned from unplanned work and used 90 percent bands.

## Checklist

- [ ] At least six sprints of clean data, outliers explained
- [ ] Method chosen and stated
- [ ] Confidence levels reported, not a single total
- [ ] Known holidays, leave and team changes applied
- [ ] Result compared with actuals next quarter

## How you can tell it worked

- Every forecast sent to a stakeholder states a range with confidence levels and the number of sprints of history behind it.
- The planning figure comes from the three-sprint average or the 70 percent band, not the best sprint.
- At least one past forecast has been compared with what happened and the method adjusted if it was off.
- Velocity does not appear as a target or in cross-team comparisons.
