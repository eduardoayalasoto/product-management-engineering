# Backlog refinement

Purpose: keep the top of the backlog ready, ordered and small, so planning is a selection rather than a discovery session.
Use it when: stories are vague, estimates vary widely, planning runs long, or items keep coming back from the sprint unfinished.

## Rhythm

Refine continuously in short sessions (about one hour per week for a one-week or two-week sprint), with the product owner, a designer if relevant and the people who will build. Aim to have two sprints of items ready ahead of planning. Refinement is not planning: it prepares items; planning commits (`references/sprint-plan.md`).

## Steps in a session

1. **Review the order.** Reconfirm the top against goals and recent evidence (`references/prioritization-frameworks.md`). Remove or archive items with no owner or no trigger to build.
2. **Clarify.** For each top item restate the problem, the user and the outcome. Add or fix acceptance criteria (`references/user-stories.md`).
3. **Split.** If an item will not fit a sprint or cannot be demonstrated alone, split it (`references/epic-hypothesis-and-breakdown.md`).
4. **Estimate.** Use the team's unit (points or hours) or sizes S, M, L. If estimates differ widely, discuss the assumption behind the high and low values and re-vote. Votes are cast independently before discussion.
5. **Find unknowns.** Mark dependencies, design needs, data questions and risks; create spikes with a time box and a decision to produce (`/pm:dependencies`, `/pm:risks`).
6. **Check readiness** against the definition of ready.
7. **Record.** Update order, estimates and open questions; assign owners to questions with dates.

## Definition of ready (adapt to the team)

- The problem and the outcome are stated in a sentence.
- Acceptance criteria are testable by someone who did not write them.
- Design or data inputs exist, or a spike is scheduled first.
- Dependencies are named with owners.
- It is small enough for one sprint and estimated.
- The team can say what they would demonstrate at review.

## Backlog hygiene

| Rule | Why |
|---|---|
| Detail grows as an item rises: titles at the bottom, criteria near the top | Avoids waste on items that may never be built |
| Cap the ready queue | A long ready queue goes stale |
| Review the whole list monthly; delete what is old with no evidence | A large backlog hides the real priorities |
| Keep bugs, debt and requests in one ordered list, labeled by type | One order, one negotiation |
| Every item links to an outcome or goal | Prevents feature drift |

## Signals of a poor backlog

Items returning from the sprint half done; estimates that differ by a factor of three; planning that stalls on clarifications; many items older than a quarter; no one able to say why the third item is third.

## How you can tell it worked

- The first two sprints of items all meet the definition of ready.
- Planning selects items instead of discussing what they mean.
- Items older than a quarter are reviewed, rescheduled or removed.
