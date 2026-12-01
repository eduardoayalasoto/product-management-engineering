# Events 1: sprint, planning, daily scrum, refinement

Purpose: run the sprint container and the three events that steer its inside, each with timebox, inputs, outputs, a facilitation guide and the usual failures.
Use it when: you facilitate or fix sprint planning, the daily scrum or backlog refinement. Review and retrospective: `references/events-review-retrospective.md`. Generic ceremony text for this plugin's cadence lives in `/pm:cadence`; this file adds the Scrum-specific rules.

## The sprint

A fixed length of one month or less (two weeks is the common choice; one week suits fast feedback). Every event happens inside it, and a new sprint starts the moment the previous one ends.

Rules that keep it a sprint:
- The sprint goal does not change; quality does not drop; the backlog is refined as needed; scope may be clarified and renegotiated with the product owner as more is learned.
- Only the product owner can cancel a sprint, and only when the goal becomes obsolete. It is rare and costly: unfinished items return to the backlog after review of what is done.
- A shorter sprint limits risk and cost of learning; length is changed deliberately, with a retro, not mid-sprint.

## Sprint planning

Timebox: at most eight hours for a one-month sprint, proportionally less for shorter ones (about two hours for one week, four for two weeks is typical).

Inputs: ordered product backlog with the top items refined, the latest increment, capacity (availability, holidays, leave, recurring interrupts), past performance (completed, not committed, over recent sprints), the previous retrospective's actions, known dependencies and risks (`/pm:dependencies`, `/pm:risks`).

Three topics:
1. **Why is this sprint valuable?** The product owner proposes how the product could increase its value; the whole team writes the sprint goal: one sentence naming an outcome that can be demonstrated at the review.
2. **What can be done?** Developers select items from the top of the backlog, in order, that they forecast can be done and that serve the goal; the product owner clarifies each.
3. **How will the chosen work get done?** Developers plan: split items into work of a day or less where useful, name unknowns and who needs input. The plan is theirs.

Outputs: sprint goal, sprint backlog (selected items plus the plan), capacity table, risks and dependencies with owners. The commitment is to the goal; the item list is a forecast.

Facilitation guide (two-week sprint, about four hours):

| Time | Step | Lead |
|---|---|---|
| 0:00 to 0:20 | Previous sprint result, goal proposal | Product owner |
| 0:20 to 1:20 | Walk the top items, questions, acceptance criteria | Developers ask, owner answers |
| 1:20 to 2:00 | Capacity table and forecast against average completed work | Developers |
| 2:00 to 3:15 | Plan the work: split, order, spot dependencies | Developers |
| 3:15 to 4:00 | Confirm goal, name risks and unknowns, close | All |

Capacity and commitment rules (arithmetic and cut order in `/pm:cadence`, sprint planning and capacity guide): plan to the average of the last three sprints' completed points, commit about 80 to 85 percent of it, keep 5 to 10 percent for unplanned work, mark stretch items clearly and never count them as commitment. Carry-over takes capacity first, re-estimated for what remains.

Anti-patterns: product owner assigns items to people; goal is a list of items; capacity taken from the best sprint; items enter without criteria; planning ends with "we will see"; the meeting runs a full day because refinement never happens.

## Daily scrum

Timebox: 15 minutes, same time and place every working day, for the developers (the product owner and scrum master attend only if they are working on items).

Purpose: inspect progress toward the sprint goal and adapt the plan for the next 24 hours.

Format is the team's choice. Three that work:
- Walk the board right to left, closest to done first, asking what stops this item moving.
- Three questions per person: what moved since the last daily, what moves today, what blocks.
- Goal-based: "What is the biggest risk to the goal today and who needs to do what about it?"

Outputs: an updated plan for the day, blockers logged the same day with an owner (register and escalation timers: `/pm:cadence`, daily stand-up and impediments guide). Discussions beyond one minute move to a follow-up with only the people needed.

Product owner behavior: listen for blockers that need a decision, answer clarifying questions after, never run the meeting. Scrum master behavior: teach the format, then step back; intervene only to keep the timebox and the focus on the goal.

Anti-patterns: status report to a manager; round-robin with no link to the goal; problems solved inside it for twenty minutes; the same blocker repeated for days without escalation; attendance as the only measure of engagement.

## Backlog refinement

Not a formal event: an ongoing activity that adds detail, estimates and order to items so planning is short. Usual rhythm: one or two hours mid-sprint, up to about ten percent of developers' capacity.

Inputs: new requests, feedback from the review, bugs, technical debt items, the product goal.

Steps: triage new items; check each against the definition of ready; write or sharpen acceptance criteria; split items that exceed the sprint or eight points; size as a team; mark dependencies; order the top. Keep about two sprints' worth of items ready, not the whole backlog.

Definition of ready (a team agreement, not a gate for urgent fixes): clear actor and outcome; testable criteria; estimated by the team; dependencies named and resolved or scheduled; small enough for one sprint.

Outputs: refined, sized, ordered top of the backlog; split or rejected items with reasons; open questions with owners. Techniques: `references/product-owner-craft.md`, `references/user-story-patterns.md`, `references/estimation-and-flow.md`.

Anti-patterns: refining the entire backlog; refinement done by the product owner alone and handed down; sizing by one person; a backlog nobody has pruned in six months (close items older than that with no activity, merge duplicates).

## How you can tell it worked

- Each event started and ended on time, with the output named in this file in hand.
- The sprint goal fits in one sentence and every committed item serves it.
- The daily's output is a changed plan or a logged blocker, not a recital of status.
- At planning time the top items already meet the definition of ready and no planning ran past its timebox.
