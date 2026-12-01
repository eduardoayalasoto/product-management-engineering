# Sprint planning and capacity

Plan a sprint around a goal and a realistic capacity, and cut early when the commitment does not fit.
Use it when: a sprint is about to start, or commitment keeps exceeding what the team finishes. Template: `/pm:work-system-setup` (sprint planning template).

## Before the meeting

1. Previous sprint closed: completed, carried over and why (`references/sprint-review.md`).
2. Backlog top items meet the definition of ready (`/pm:definition`): criteria testable, estimated, dependencies named, fits one sprint.
3. Availability collected per person.
4. Dependencies and risks due this sprint listed (`/pm:dependencies`, `/pm:risks`).

## Sprint goal

One sentence describing an outcome that can be demonstrated at the review ("Google sign-in works end to end on every platform"), not a list of items. Every committed item should serve the goal; items that do not are stretch or deferred.

## Capacity from availability

For each person: working days in the sprint, minus holidays and breaks (`calendar.holidays`, `calendar.breaks` in the profile), minus planned leave and fixed meetings, times a focus factor (typically 0.6 to 0.8, to cover reviews, support and interruptions).

| Step | Formula |
|---|---|
| Available days | Working days minus days off |
| Focus days | Available days times focus factor |
| Capacity in points | Focus days times the team's recent points per focus day |

Without history, use the first sprint to learn: plan lightly, measure, adjust. Use the average of the last three sprints, not the best one. See `/pm:capacity-changes` for changes in team size.

## Estimate scales

Pick one and keep it: Fibonacci points (1, 2, 3, 5, 8, 13), t-shirt sizes mapped to points, or ideal days. Points measure relative effort and uncertainty, not hours. Anything above 8 is split before commitment. Estimate as a team; the people doing the work give the number, and wide disagreement means an unclear item, so clarify before averaging.

## Commitment check

| Committed vs capacity | Reading | Action |
|---|---|---|
| Up to 100 percent | Fits | Commit |
| 100 to 110 percent | Tight | Commit only if the extra is a stretch item with no dependency |
| Above 110 percent | Over | Cut before the meeting ends |

Example: 21 committed against a capacity of 20 is within tolerance if the smallest item is marked stretch; 28 against 20 is not.

## What to cut when over capacity

1. Items not serving the sprint goal.
2. Items with an unresolved dependency or missing input.
3. The largest items with the most uncertainty (split instead, keep the part that serves the goal).
4. Last resort: lower the scope of an item and rewrite its "Done when".
Never cut tests or review to fit; never add hidden work to "make it fit".

## Close

Each person confirms their part; the plan is recorded in the sprint register (template in `/pm:work-system-setup`): capacity, committed, and a health guess. Tasks go into the tracker with owner and sprint.

## How you can tell it worked

- The sprint has one goal sentence and every committed item traces to it.
- Committed points do not exceed capacity by more than 10 percent, and the capacity calculation is written.
- Every committed item meets the definition of ready.
- Anything cut is named with its reason and sits in the backlog.
