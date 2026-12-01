# Prioritization models: weighted shortest job first, RICE, ICE, MoSCoW and how to choose

Purpose: the scoring models for ranking projects, features or requirements, with scales, formulas, worked examples and a rule for picking one.
Use it when: more candidates than capacity, a ranking must be defended, or scope must be sorted into must and could.

Product-level ranking of features is also covered in `/pm:definition`; Kano, multi-criteria scoring, horizons and the efficient frontier are in `references/prioritization-advanced.md`.

## Choosing a model

| Situation | Use |
|---|---|
| Resource-constrained, cost of delay can be estimated | Weighted shortest job first (WSJF) |
| Customer-facing, reach is measurable | RICE |
| Quick pass, ideation, little data | ICE |
| Several stakeholder groups disagree | MoSCoW |
| Many incomparable criteria | Multi-criteria scoring (advanced file) |
| Customer satisfaction is the driver | Kano (advanced file) |
| Innovation versus operations balance | Three horizons (advanced file) |

Time pressure high: ICE. Plenty of time: multi-criteria. Alignment problems: MoSCoW before any number. Start simple; add complexity only when the simple one fails.

## WSJF

Score = (business value + time criticality + risk reduction or opportunity) / job size.

| Scale 1 to 20 | 1 to 5 | 6 to 10 | 11 to 15 | 16 to 20 |
|---|---|---|---|---|
| Business value | Nice to have | Moderate, a subset | Significant | Critical, transformational |
| Time criticality | Can wait 12 months or more | 6 to 12 months | 3 to 6 months | 1 to 3 months |
| Risk reduction or enablement | Minimal | Some | Key capabilities | Foundational |
| Job size (higher means smaller) | Over 12 months, many people | 6 to 12 months | 3 to 6 months | Under 3 months, few people |

Example: A (value 15, criticality 12, risk 8, size 14) scores 35/14 = 2.5. B (8, 18, 17, size 10) scores 43/10 = 4.3, so B goes first despite lower user value, because of its deadline and risk reduction.

## RICE

Score = (reach x impact x confidence) / effort.

- Reach: people, processes or systems affected per period.
- Impact: 3 massive, 2 high, 1 medium, 0.5 low, 0.25 minimal.
- Confidence: 100 percent strong data, 80 percent some data, 50 percent weak.
- Effort: person-months across all teams, including planning, test, deployment, training.

Example: self-service portal, reach 50,000, impact 1, confidence 0.8, effort 18, scores 2,222. Sales automation, reach 200, impact 2, confidence 0.9, effort 12, scores 30. Compare only within one reach unit; the scores of different units are not comparable.

## ICE

Score = (impact + confidence + ease) / 3, each 1 to 10 (10: revolutionary, certain, trivial). Example table: documentation update (6, 9, 9) = 8.0 high; mobile redesign (8, 7, 5) = 6.7; machine-learning platform (9, 5, 3) = 5.7; warehouse migration (7, 8, 2) = 5.7.

## MoSCoW

- Must: the project fails without it (legal, critical process, core function, security).
- Should: important, can wait if needed (large value, competitive need, strong demand).
- Could: improves experience or efficiency if resources allow.
- Won't (this time): written down for later; keeps creep visible.

Guide for the mix of effort: musts about 60 percent, shoulds about 20, coulds about 20. Over 60 percent musts means the scope is too large; shoulds over 30 percent invites creep; coulds over 20 percent suggests unclear priorities.

## Pitfalls

- Over-engineering: a model that takes longer than the decision. Simplify.
- Score inflation: everything is high. Force a ranking, score relatively, calibrate with someone outside the team.
- Gaming: sponsors inflate their own items. Score independently, publish rationale, compare predictions with outcomes.
- Analysis paralysis: set a decision date and a good-enough threshold.

## How you can tell it worked

- The chosen model fits the situation by the table above, and its scales are written next to the scores.
- Rankings were scored independently, and the surprising ones were discussed and explained.
- Predicted rank and observed outcome are compared at least once a quarter.
