# Strategic planning: quarterly cycle, multi-horizon roadmap and pivot analysis

Purpose: run the recurring planning cycle that turns strategy into aligned goals and initiatives, and decide with structure whether a pivot is warranted.
Use it when: a quarter is closing, a vision needs a multi-horizon plan behind it, or growth, fit or competitive signals suggest a change of direction.

## 1. Quarterly planning (about one week, at the end of the previous quarter)

1. **Review company strategy:** company goals or annual targets, board and investor expectations, revenue and growth targets, last quarter's results and lessons.
2. **Read the market:** competitor moves in the last quarter, trends and openings, customer feedback themes (`/pm:market-research`; scored comparison in `/pm:market-research`).
3. **Choose the emphasis** (`references/strategy-types.md`) and cascade the goals (`references/okr-cascade.md`).
4. **Set two or three product objectives**, each qualitative, tied to a company objective and a stretch for the quarter; three to four key results each, with baseline and target, mixing leading and lagging; aim for about 70% attainment.
5. **Map initiatives to key results** and rank them (`/pm:definition`, RICE with capacity). Initiatives that serve no key result are candidates to drop.
6. **Plan capacity:** engineering, design and data capacity per period; a buffer of about 20% for bugs, support and unknowns; external dependencies (`/pm:dependencies`).
7. **Assess risk:** technical (scale, performance), market (competition, demand), execution (dependencies, velocity), each with a mitigation (`/pm:risks`).
8. **Review with stakeholders:** goals and supporting initiatives, the reason for the ranking, resource allocation, risks, how progress will be tracked (`/pm:stakeholders`).
9. **Track:** weekly or fortnightly check-ins, early escalation of blockers, mid-quarter re-forecast.

Expected output: two or three objectives with eight to twelve key results, initiatives mapped to them, a capacity plan and a risk list, with engineering, marketing and executive alignment noted.

## 2. Vision and multi-horizon roadmap (two to four weeks, refreshed yearly)

1. **Inputs:** company mission, market trends, customer research and unmet needs, technology enablers, competitive picture.
2. **Questions the vision must answer:** what world do we create for users; what will be fundamentally different in three to five years; how does the product uniquely enable it; what do we believe that others do not.
3. **Posture:** category leader, challenger or fast follower; moats (technology, network effects, data, brand); three or four strategic pillars that organize the roadmap.
4. **Horizons:**

| Horizon | Window | Content |
|---|---|---|
| 1 | Now to about 6 months | Current priorities and committed work |
| 2 | About 6 to 18 months | Emerging opportunities and bets to place |
| 3 | About 18 to 36 months | Transformative ideas and vision investments |

5. **Validate** with engineering (feasibility of long bets), commercial teams (market resonance), executives (alignment and resources) and customers (the future problem).
6. **Document:** a one-page summary, a detailed version with evidence, the roadmap by horizon, and strategic principles for decisions. Formats: `/pm:definition` roadmap communication. Vision wording: `references/vision-and-strategy.md`.

## 3. Pivot analysis (two to three weeks)

**Signals that justify the question:** stalled growth or engagement, persistent trouble reaching fit, a disruptive competitor, a shift in segment or churn pattern, a technology change. One signal calls for monitoring; several together call for the analysis below.

1. **Baseline the present:** revenue trajectory and unit economics, acquisition cost trend, retention and engagement, change in competitive position, current initiative portfolio scored on one scale.
2. **List the options** (always include staying the course):

| Pivot | What changes | What stays |
|---|---|---|
| Customer | Segment served | Product |
| Problem | Problem tackled | Customer |
| Solution | Approach | Problem |
| Channel | Distribution | Product |
| Technology | Underlying technology | Value delivered |
| Revenue model | How it is monetized | Product |

3. **Score each option** on criteria with weights agreed first: market size and growth, competitive intensity in the new direction, investment and time needed, leverage of existing assets (team, technology, brand, customers), risk and reversibility. Use the weighted matrix helper in `/pm:market-research` (`scripts/weighted_matrix.py`), scoring independently before comparing.
4. **If a pivot is warranted, stage it:**

| Phase | Length | Purpose |
|---|---|---|
| 1 Validate the new direction | 2-4 weeks | Minimal spend, test the riskiest assumptions |
| 2 Build a first version | 4-8 weeks | Smallest thing that can show demand |
| 3 Measure early signals | About 4 weeks | Compare with the pre-agreed thresholds |
| 4 Commit or revert | Decision point | Based on the thresholds, not on sunk effort |

   Add a communication plan for the team, customers and funders, and set objectives for the new direction (`references/okr-cascade.md`).
5. **Record** the decision, the options discarded and the revert conditions (`/pm:records`); run an adversarial review of the recommendation (`/pm:discovery`, red team).

## 4. Monthly strategy check

Competitive movements (`/pm:market-research`), progress on key results, initiatives off track, assumptions invalidated, decisions needed. Change the plan when evidence changes, not on a calendar alone.

## How you can tell it worked

- Each initiative maps to a key result, and each key result to an objective that serves a company goal.
- The capacity plan shows the buffer, and risks have mitigations with owners.
- A pivot decision lists every option scored (including staying the course), the thresholds for continuing, and the conditions to revert.
