# Flow: plan-roadmap (outcome roadmap and team goals)

Purpose: rewrite a feature-based roadmap as an outcome-focused one that explains why, and derive team goals (objectives and key results) that ladder to company goals.
Use it when: stakeholders ask for dates on features, a quarter or year is being planned, or goals need to connect work to strategy.

## Part 1: transform a roadmap

1. Accept a feature list, a Now/Next/Later or quarterly document, a spreadsheet or Gantt export, or a screenshot. Extract per item: name, description, timeframe, context.
2. Ask: product goals or key results for the period, the audience (executives, engineering, customers, board), and the preferred format (Now/Next/Later, quarterly, timeline). (`/pm:definition`)
3. Transform each item: find the user or business outcome it serves; write it as "[Verb] [metric or experience] for [segment]"; group features serving the same outcome into one initiative; add a success metric. Example shape: "Build single sign-on" becomes "Reduce enterprise onboarding friction, target 50% faster time to first value". An item serving no outcome is flagged for the user to justify or drop.
4. Output: strategic themes (two or three); **Now** table (outcome, success metric, key initiatives, status); **Next** (adds confidence); **Later** (adds dependencies; less specific, outcomes without committed solutions); transformation notes (original feature, outcome, why this framing); what changed in the narrative. Executive audiences get outcomes only; engineering audiences may see deliverables under each outcome. Outcomes need a clear done state; several features may map to one outcome.
5. Offer: goal alignment, a stakeholder presentation (`/pm:stakeholders`), risks for the Now items (`/pm:risks`). Sequence by dependency and critical path with `/pm:dependencies`.

## Part 2: team goals

1. Ask: team or area, period (quarterly is standard), the company objectives to ladder to, last period's hits, misses and learnings, constraints. If there are no company goals, derive them from strategy or business goals. (`/pm:definition`)
2. Produce three sets, each an objective plus 3 to 5 key results. Objectives are qualitative, inspiring, ambitious, action-oriented. Key results are quantitative, time-bound, with a baseline, a target and an owner; balance leading (activity) and lagging (outcome) indicators. Describe outcomes, not outputs ("raise activation by 20%", not "ship the onboarding redesign"). Maximum three objectives per team per period.
3. Validate each: Would you rally a team around the objective? Can completion be checked with data, not judgment? Is the target a stretch without demoralizing (about 70% achievement is well calibrated)? Are there 3 to 5 results? Can a result be gamed (shipping five features rewards shipping junk)? Flag gameable results and suggest a counter-metric.
4. Present: aligned-to line; per objective a table (key result, baseline, target, owner); alignment map (company objective, team objective, key results, expected impact); scoring guide (0.0 to 0.3 significant miss, 0.4 to 0.6 progress but short, 0.7 to 0.9 well calibrated, 1.0 either nailed or not ambitious enough); check-in cadence (weekly traffic light, mid-period deep review with target adjustment, end-of-period scoring and reflection).
5. Offer: more or less ambition, a metrics dashboard (`references/workflow-setup-metrics.md`), a stakeholder update introducing the goals. Record in `/pm:records` and review weekly in `/pm:cadence`.

## How you can tell it worked

- Each roadmap item reads as an outcome with a metric, and every item serving none is flagged.
- Each key result has a baseline, target, date and owner, and gameable ones have a counter-metric.
- No team holds more than three objectives, and the alignment map names the company objective above each.
