# Prioritization at portfolio level: Kano, multi-criteria scoring, horizons, efficient frontier

Purpose: models for portfolio balance and for trade-offs across incomparable criteria, plus hybrid and dynamic ways to combine them.
Use it when: scoring one number is not enough, the portfolio looks lopsided (all operations or all moonshots), or the model must be adapted to changing conditions.

Single-score models (WSJF, RICE, ICE, MoSCoW) are in `references/prioritization-models.md`.

## Kano analysis (customer-driven)

| Category | Meaning | Response | Action |
|---|---|---|---|
| Basic (must-be) | Expected; absence annoys, presence does not delight | "Of course it does that" | Do; it prevents loss |
| Performance | More is better, linear satisfaction | "Faster is better" | Compete here |
| Excitement | Unexpected delight | "I did not expect that" | Invest selectively |
| Indifferent | Nobody cares | "Whatever" | Drop or defer |
| Reverse | Annoys some users | "Please remove it" | Remove |

Classify by asking each respondent two questions per feature (how would you feel if it existed, if it did not). Rank: basic first, then performance by cost, then excitement by potential, indifferent last.

## Multi-criteria scoring (weighted matrix)

1. Define criteria and weights summing to 100 percent. Example: strategic 40 percent (alignment 15, market opportunity 10, competitive advantage 15); financial 35 percent (return 20, payback 10, cost efficiency 5); risk and feasibility 25 percent (technical risk 10, resource availability 10, timeline feasibility 5).
2. Score each project 1 to 5 per criterion (for risk criteria define the direction so that 5 is good).
3. Project score = sum of score x weight. Example: alignment 4x0.15 = 0.60, market 5x0.10 = 0.50, advantage 3x0.15 = 0.45, return 4x0.20 = 0.80, payback 3x0.10 = 0.30, cost 5x0.05 = 0.25, technical risk 2x0.10 = 0.20, resources 4x0.10 = 0.40, timeline 4x0.05 = 0.20; total 3.70.
4. Run a sensitivity check: change each weight by plus or minus 5 points; if the ranking flips, say so.

## Three horizons (portfolio balance)

| Horizon | Focus | Time | Risk | Typical share |
|---|---|---|---|---|
| 1 Core | Improve what exists | 0 to 2 years | Low | About 70 percent |
| 2 Emerging | Extend into adjacent areas | 2 to 5 years | Medium | About 20 percent |
| 3 Transformational | New capabilities or models | 5 years or more | High | About 10 percent |

Allocation by posture: conservative 80/15/5, growth-oriented 60/25/15, innovation leader 50/30/20. Horizon 1 funds experiments in 2 and 3; successes in 2 scale into the new core; failures in 3 must leave learning.

## Efficient frontier (risk against return)

1. Return per project: expected net present value or internal rate of return, strategic score, market size. Risk: probability of failure, outcome variance, technical and market uncertainty.
2. Plot return against risk. The frontier is the set offering the most return for each risk level; projects under it are dominated (example: a legacy upgrade at risk 7 and return 12 percent loses to a market expansion at risk 5 and return 25 percent).
3. Choose along the frontier by appetite: conservative takes the low-risk end, aggressive the other (`references/risk-quantification.md`).

## Hybrid and dynamic approaches

- **Two stages:** filter strategically first (MoSCoW or alignment, removes 40 to 60 percent of candidates), then score the remainder in detail.
- **Weighted combination:** combined = 0.4 x WSJF + 0.3 x strategic + 0.3 x risk, after normalizing scales; it reduces single-model bias but can hide trade-offs, so keep the components visible.
- **Dynamic cadence:** light scoring (ICE) monthly, deep scoring (multi-criteria) quarterly, horizon balance yearly. Reprioritize on triggers: market shift, technology success or failure, capacity change, strategy change, competitor move.

## Calibration and change management

- Validate against history: compare predictions with outcomes; look for systematic bias.
- Cross-validate: run two models on the same set and investigate big rank differences.
- Validate with stakeholders: explain surprising rankings and adjust weights from strategic input.
- Build buy-in: involve stakeholders in choosing the model, train, pilot with one group, show early wins, give an appeals route with clear criteria, and make clear the model supports judgment instead of replacing it.
- What-if scenarios: budget cut, capacity limit, strategic pivot, market disruption; show the effect on the ranking and the balance.

## How you can tell it worked

- Weights sum to 100 percent, criteria scales are written, and a sensitivity check says whether the ranking is stable.
- The portfolio's current split across horizons is stated and compared with the chosen posture.
- Reprioritization happened on a scheduled cadence or a named trigger, with the reason recorded in `/pm:records`.
