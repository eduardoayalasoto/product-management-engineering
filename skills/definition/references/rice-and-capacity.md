# RICE scoring, portfolio balance and capacity

Purpose: score a backlog with RICE using fixed scales, balance the portfolio, test how fragile the ranking is, and fit it to team capacity.
Use it when: you must rank many initiatives of different reach for a quarter or a planning round and need a repeatable calculation. The framework overview and choice guide are in `references/prioritization-frameworks.md`; this adds the scales, interpretation and capacity steps.

## Formula and scales

RICE = (reach x impact x confidence) / effort

| Component | Meaning | Scale used by the helper |
|---|---|---|
| Reach | People or accounts affected per period | A count (for example 5,000 per quarter) |
| Impact | Effect on each person | massive 3, high 2, medium 1, low 0.5, minimal 0.25 |
| Confidence | How sure the estimates are | high 100%, medium 80%, low 50% |
| Effort | Person-months for all functions | xs 1, s 3, m 5, l 8, xl 13 |

Worked example: reach 10,000, impact massive (3), confidence medium (0.8), effort medium (5): 10,000 x 3 x 0.8 / 5 = 4,800.

**Rough reading** (adjust to your own scale of reach): above 1,000 strong candidate for the period; 500 to 999 consider; 100 to 499 keep in backlog; below 100 needs new data before reconsidering. Use bands only within one backlog, scored by the same people.

**Scale warning.** Whichever scales you choose, write them down once for the whole team; mixing scales makes the numbers meaningless. Estimates are gameable (reach most of all), RICE ignores dependencies and undervalues platform work, so combine it with a dependency check (`/pm:dependencies`).

## Variants

| Method | Formula | Use |
|---|---|---|
| ICE (simple) | (impact + confidence + ease) / 3, each 1-10 | Early exploration, quick estimates |
| ICE (product form) | impact x confidence x ease / 10 | Ranking experiments by learning per effort |
| RICE | as above | Quarterly planning, cross-team comparison |
| Cost of delay | (value + time criticality + risk reduction) / size | Items that lose value if late (`/pm:discovery`, plan interrogation) |

## Value-versus-effort classes

| Class | Value | Effort | Action |
|---|---|---|---|
| Quick win | High | Low | Do first |
| Big bet | High | High | Plan deliberately, validate the case |
| Fill-in | Low | Low | Use to fill gaps in a period |
| Time sink | Low | High | Avoid unless forced |

Healthy mix of a period, as a starting point: about 40% quick wins, 30% big bets, 20% fill-ins, 10% buffer. Avoid a plan made only of the largest items.

## Scope trimming with MoSCoW

Allocate about 60% of capacity to must-haves, 20% to should-haves, 10% to could-haves, and write the won't-haves down as decisions. A must-have is a legal duty, a core job that cannot be done without it, a promise already made, or a security or data-integrity need. If everything is a must-have, the list is wrong; revisit the won't-haves each release.

## Procedure

1. **Gather** requests from feedback, commercial teams, technical debt and strategy; give each a one-line problem statement.
2. **Score** with the scales above, individually first, then compare (independent scoring rule in `references/prioritization-frameworks.md`).
3. **Analyse** the portfolio: quick-win and big-bet counts, effort concentration, strategic gaps.
4. **Stress the ranking.** Move each estimate one step (impact, confidence, effort) and note which items change rank by two or more places; confirm those estimates first. Ask what happens if effort is wrong by a factor of two.
5. **Plan capacity.** Usable capacity per period = people x time minus a buffer of about 20% for maintenance and surprises. Fill periods in rank order until the next item no longer fits; mark dependencies and sequence them first.
6. **Validate** against strategic goals and with the people who will build it; check missing dependencies.
7. **Share** the ranking with scales, assumptions and what was left out; record the decision (`/pm:records`).
8. **Revisit** every period; compare actual effort with estimate and correct the inputs.

The helper `scripts/rice_scoring.py` (`references/scripts.md`) performs steps 2 to 5 from a CSV.

## Common pitfalls

| Pitfall | Prevention |
|---|---|
| Features before problems | Start each item with its problem statement |
| Research without end | Time-box research phases |
| Shipping without measuring | Define the success measure before building |
| Ignoring technical health | Keep the maintenance share in the buffer |
| Surprising stakeholders | Share the ranking early, with the reasons |

## How you can tell it worked

- The scales used are written next to the ranking and were applied to every item.
- Fragile items were identified and their estimates confirmed with the people who know.
- The period plan stays within capacity after the buffer, and out-of-scope items are listed.
