# Sprint metrics

Measure sprint delivery in a few honest numbers and read them as trends, not scores.
Use it when: closing a sprint, preparing a report, or the team asks whether it is improving. Wider delivery and flow metrics: `/pm:analytics`.

## Core metrics

| Metric | Definition | Reading |
|---|---|---|
| Velocity | Points of items that met the definition of done in the sprint | Planning aid; compare to the team's own history only |
| Commitment accuracy | Completed divided by committed, as a percent | 85 to 100 percent is healthy; always 100 or always 60 is a signal |
| Carry-over | Points committed but not completed | Rising carry-over means overcommitment or items too large |
| Burndown | Remaining points per day against the ideal line | Flat then cliff means work finishes late, in one batch |
| Scope change | Points added or removed after the start | Large change means the goal was unstable |
| Sprint health | Green, Yellow or Red, see below | A judgment with a written reason |

Example: committed 21, completed 20, carried over 1: accuracy 95 percent, velocity 20.

Only items that met the definition of done count. Partial credit is not allowed; a half-done item carries over whole (or is split before the sprint ends, with the finished part counted).

## Health RAG

| Color | Criterion |
|---|---|
| Green | On track to meet the sprint goal; blockers solved inside their timers; no unplanned scope above 10 percent |
| Yellow | Goal at risk or a blocker past its timer with a plan to recover |
| Red | Goal will be missed, or a blocker threatens a committed milestone with no action available inside what was agreed |

The facilitator proposes the color with the criterion row that justifies it; the project lead decides. It feeds the weekly report traffic light (`/pm:cadence`).

## Trend reading

- Use the average of the last three sprints; one sprint is noise.
- Velocity rising with quality steady is improvement; velocity rising with escaped defects rising is a trade.
- A change in team size, estimate scale or holidays resets the baseline; note it in the register.
- Record each sprint in the sprint register (template in `/pm:work-system-setup`) so trends can be computed from files.
- While a sprint is running, leave Completed and Health as `—`. Velocity and commitment accuracy are computed only for sprints with a recorded Completed value; a sprint without one is shown as "in progress", never as zero.

## Cautions against gaming

- Never compare velocity across teams, and never set it as a target; points inflate when they are rewarded.
- Do not reward 100 percent accuracy; it hides sandbagging.
- Do not count items that skipped review or tests.
- Re-estimating after the fact to improve numbers is not allowed.
- Pair every efficiency number with a quality number (defects, rework).
- Discuss numbers in the retro as questions ("what slowed us?"), not as grades.

## Using the numbers

At review: show completed against committed with the demonstrated items (`references/sprint-review.md`). At planning: use average velocity to set capacity (`references/sprint-planning-and-capacity.md`). At reporting: give the trend and the health with its cause first.

## How you can tell it worked

- Each closed sprint has committed, completed, carried over and health recorded the same day.
- Velocity is quoted as a three-sprint average and only counts items that met the definition of done.
- Each Yellow or Red cites the criterion row and names the cause.
