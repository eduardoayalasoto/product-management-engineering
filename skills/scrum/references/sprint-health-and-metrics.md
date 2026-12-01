# Sprint health scoring and sprint report

Purpose: score sprint health across six weighted dimensions, track targets, and write a sprint report from the same data.
Use it when: closing a sprint, preparing a health review, or deciding where to intervene. Basic metric definitions and the green, yellow, red rule: `/pm:cadence` and `/pm:analytics`. The script: `scripts/sprint_health_scorer.py` (`references/scripts.md`).

## The six dimensions

| Dimension | Weight | Measure | Excellent | Good | Poor |
|---|---|---|---|---|---|
| Commitment reliability | 25% | Completed over planned points, plus consistency | 95%+ | 85%+ | below 70% |
| Scope stability | 20% | (Added + removed points) over planned | 5% or less | 15% or less | above 30% |
| Blocker resolution | 15% | Average days from raised to resolved | 1 or less | 3 or less | above 7 |
| Ceremony engagement | 15% | 70% attendance plus 30% engagement score per event | 95%+ | 85%+ | below 70% |
| Story completion | 15% | Share of items fully done, penalty if over 20% touched by blockers | 80%+ | 65%+ | below 50% |
| Velocity predictability | 10% | Coefficient of variation of completed points | 10% or less | 20% or less | above 35% |

Score each 0 to 100 (95 at or above excellent, 80 to 95 between good and excellent, 50 to 80 between poor and good, falling below; for "lower is better" measures the mirror image). Overall is the weighted mean of the dimensions that could be scored; weights renormalize when data is missing and the gaps are listed, never guessed.

Grades for the overall score: excellent 85 or more, good 70, fair 55, poor 40, critical below 40.

Needs at least two sprints (three for predictability). Fewer: say which dimensions cannot be scored and ask for the missing fields.

## Targets

| Metric | Target |
|---|---|
| Overall health | Above 80 |
| Psychological safety index | Above 4.0 of 5 (`references/team-safety-and-conflict.md`) |
| Velocity variation | Under 20% |
| Commitment reliability | Above 85% |
| Scope change | Under 15% (a stricter local rule of 10% is common) |
| Blocker resolution | Under 3 days |
| Ceremony engagement | Above 90% |
| Retro action completion | Above 70% |
| Carry-over | Under 15 to 20% of planned |
| Definition of done adherence | 100% |

Improvement cadence: re-score every sprint, expect plus five points per quarter, run the safety pulse monthly, reassess maturity quarterly. If scores plateau or regress for two sprints, change the intervention, not the target.

## Reading the result

Order interventions by weight times distance from 100: the dimension with the most lost weighted points comes first. Typical remedies:

| Weak dimension | First move |
|---|---|
| Commitment reliability | Plan to the three-sprint average; cut at planning |
| Scope stability | A written rule for additions; refine earlier; protect the goal |
| Blocker resolution | Impediment register with escalation timers (`/pm:cadence`) |
| Ceremony engagement | Shorten, give each event a purpose and output, rotate facilitation |
| Story completion | Limit work in progress; swarm to finish; split smaller |
| Predictability | Stabilize sizing and the definition of done |

Interpret scores with context the data lacks: team changes, holidays, external dependencies. Combine with direct observation; numbers prompt questions, they do not grade people. Optimized for teams of five to nine.

## Sprint report

Short, one page at a time; send the same structure every sprint.

| Section | Contents |
|---|---|
| Header | Team, sprint, dates, report date, who prepared it |
| Summary | Goal met, partly or not; health score and grade; velocity and change; commitment ratio; two highlights and two challenges |
| Delivery | Planned, completed, commitment ratio (target 85 to 100%), stories completed over total (80%+), carry-over (under 20%) |
| Process | Scope change (under 15%), blocker resolution (under 3 days), daily attendance (over 90%), retro participation (over 95%) |
| Quality | Definition of done adherence, test coverage if tracked, review completion, debt added versus resolved |
| Items | Completed, in progress, blocked (with days blocked and escalation status) |
| Blockers | Resolved this sprint with resolution time; active with age, owner, next step; escalations needed |
| Performance | Last three velocities and trend; coefficient of variation; commitment reliability; health by dimension with trend and action |
| Retrospective | What went well, what to improve, new actions with owner, date and priority, status of last sprint's actions |
| Risks and dependencies | Probability, impact, mitigation, owner; external dependencies with a contingency (`/pm:risks`, `/pm:dependencies`) |
| Next sprint | Goals, planned capacity (people, available hours, points), capacity buffer, focus areas, dependencies to monitor |
| Recommendations | Immediate (this sprint), process (next two or three sprints), team development |

Distribution: product owner, developers and stakeholders who asked. The report is a draft until the product owner confirms it; follow `/pm:stakeholders` for external versions and `/pm:records` to keep the sprint register current.

## How you can tell it worked

- Each sprint has a score with its per-dimension values, and any dimension missing data is named.
- The top intervention matches the dimension that lost the most weighted points.
- The sprint report follows the same sections every sprint and cites the data behind each number.
- A dimension that stayed poor for two sprints triggered a different action than the one before.
