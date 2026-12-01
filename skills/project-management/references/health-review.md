# Project and portfolio health review

Purpose: score health from evidence on five weighted dimensions, derive a status, compare it with the reported status and run the weekly, monthly and quarterly reviews.
Use it when: asked "how is the project tracking", preparing a steering input, or suspecting a status that looks too green.

A script computes the scores: `references/scripts.md` (`project_health.py`). The plugin's weekly diagnosis lives in `/pm:start`; this file is the scoring and review method.

## Dimensions and weights

| Dimension | Weight | Measure | Green | Amber | Red |
|---|---|---|---|---|---|
| Timeline | 25% | Forecast overrun / planned duration | Up to 5% | 5 to 15% | Over 15% |
| Budget | 25% | Forecast cost over budget / budget | Up to 5% | 5 to 15% | Over 15% |
| Scope | 20% | Delivered / (planned + added - removed) | 90% or more | 75 to 90% | Under 75% |
| Quality | 20% | 0.7 x defect score + 0.3 x test coverage; defect score = resolved share x (1 - 0.5 x critical share) | 95% or more | 85 to 95% | Under 85% |
| Risk | 10% | Aggregate risk score (0 to 100) | Up to 15 | 15 to 25 | Over 25 |

Each dimension becomes a 0 to 100 score (green 90 to 100, amber 60 to 89, red below 60), then the weighted composite.

## Status rule

- **Green:** composite above 80 and every dimension above 60.
- **Amber:** composite 60 to 80, or any dimension 40 to 60.
- **Red:** composite below 60, or any dimension below 40.

Intervention by composite: 30 or below immediate (within 48 hours, sponsor involved); 50 or below urgent; 70 or below monitor closely; above 70 routine. Priority weight when ranking attention: critical 1.5, high 1.2, medium 1.0, low 0.8 (multiply the composite for ordering only, not for status).

Other signals to add by judgment: stakeholder satisfaction, team satisfaction, days since the last update, share of milestones at risk, open critical risks, utilization.

## Derived status versus reported status

Ask each project lead for a self-reported status, derive one with the rule above, and compare. A project reported green and derived amber or red is a "watermelon": green outside, red inside. Investigate the largest gap first, ask what evidence the reporter used, and note whether the cause is optimism, missing data or a lagging indicator. If data is too poor to derive a status, that is the first finding: fix the data before the next review.

## Review rhythm

**Weekly (project):**
1. Collect and validate data; if a composite falls below 60 or a critical field is missing, stop and fix the data first.
2. Update the risk register; any score above 18 goes to the sponsor before the review continues (`/pm:risks`).
3. Check capacity; any team above 90 percent or below 60 percent utilization is flagged for a reallocation decision (`references/capacity-and-resources.md`).
4. Write the summary: what changed, decisions needed, next week's focus (`references/status-and-executive-reporting.md`).

**Monthly (portfolio):** re-rank with the chosen model (`references/prioritization-models.md`); update appetite and review concentration of correlated risks (`references/risk-quantification.md`); plan reallocation for the next quarter; hold an alignment session with stakeholders.

**Quarterly:** check contribution to goals and changes in the market or strategy; review risk-adjusted return and forecast accuracy (`references/business-case-and-roi.md`); capability gaps and make, buy or partner choices; rebalance by horizon and decide what to stop (`references/prioritization-advanced.md`).

## Portfolio view

Count status shares. Grade the portfolio: critical when over 30 percent is red; concerning when over 15 percent is red or over 50 percent is amber; healthy when over 60 percent is green; otherwise moderate. Identify the weakest dimension across projects and put the improvement effort there. Many urgent projects at once is a capacity problem, not a project problem: reallocate before pushing.

## Recommendations by weak dimension

Timeline: analyze recovery (parallelize, add capacity to critical tasks, cut scope). Budget: tighten cost control and re-forecast. Scope: re-prioritize, remove lowest-value items. Quality: raise test coverage and fix the causes of defects. Risk: escalate critical risks and add mitigation. Composite below 40: consider restructuring or an emergency stakeholder review.

## How you can tell it worked

- Each project shows five dimension scores, a derived status and the reported status side by side.
- Every amber or red project has a named owner, a cause and a dated action; watermelons were investigated first.
- Each review ended with decisions recorded in `/pm:records`, not only a score.
