# Events 2: sprint review and retrospective

Purpose: close each sprint by inspecting the product (review) and then the way of working (retrospective), with timebox, inputs, outputs, facilitation and the common failures.
Use it when: you prepare or fix a sprint review or retro. Planning, daily and refinement: `references/events-planning-daily-refinement.md`. Retro formats: `references/retro-formats.md`. Review and retro templates in this plugin's cadence: `/pm:cadence`.

## Sprint review

Purpose: inspect the outcome of the sprint with stakeholders and adapt the product backlog. A working session, not a presentation.

Timebox: at most four hours for a one-month sprint; about one hour for two weeks.

Attendees: the whole team plus the stakeholders the product owner invites (users, sponsor, people who depend on the output).

Inputs: the sprint goal, the increment (only items that meet the definition of done), the sprint backlog with what was and was not finished, the product backlog and product goal, and where relevant forecasts from velocity data (`references/velocity-forecasting.md`).

Facilitation guide (one hour):

| Time | Step | Lead |
|---|---|---|
| 0:00 to 0:05 | Sprint goal and whether it was met | Product owner |
| 0:05 to 0:40 | Demonstrate completed work in a production-like setting, from the user's point of view | Developers |
| 0:40 to 0:50 | Stakeholder feedback, questions, new needs | Stakeholders |
| 0:50 to 1:00 | Backlog and forecast update: what moves up, what is added, likely next goal | Product owner |

Demo checklist: only done items are shown; use a realistic environment and data; show the user's task, not the code; capture each piece of feedback as a candidate backlog item with its source; thank the team for what shipped.

Outputs: a revised product backlog, a view of the likely next steps, feedback logged, a decision about release if relevant (`/pm:quality-launch`), and any change to timeline, budget or capacity that follows (`/pm:capacity-changes`).

Review of a delivery that touches a client or sponsor also feeds the weekly report; use `/pm:stakeholders` for voice.

Anti-patterns: demonstrating work that is not done; slides instead of the product; stakeholders absent so feedback arrives late; review used as a gate for approval; no change to the backlog afterward; the team defending decisions instead of listening.

## Sprint retrospective

Purpose: plan ways to increase quality and effectiveness. It follows the review and precedes the next planning.

Timebox: at most three hours for a one-month sprint; about 90 minutes for two weeks.

Attendees: the Scrum team only. Whatever is said stays in the room unless the team agrees to share it.

Inputs: sprint metrics (`references/sprint-health-and-metrics.md`), the sprint's timeline of events, impediment register, the previous retro's actions and their state, and any anonymous feedback collected before the session.

Structure (any format fits in it):

| Phase | Time (90 min) | Goal |
|---|---|---|
| Set the stage | 5 | Safety: restate the working agreement, read the prime directive (everyone did the best job they could given what they knew, their skills, the resources and the situation) |
| Gather data | 20 | Silent writing first so the first voice does not set the agenda; group similar items |
| Generate insight | 25 | Separate symptoms from causes; look at patterns and correlations with sprint events |
| Decide what to do | 20 | Vote, then choose at most two or three improvements |
| Close | 10 | Each action with owner, date and a signal that it worked; thank the team; rate the retro |

Before the session: review last retro's actions, gather metrics, pick the format for the team's mood, prepare a space where everyone can write. During: timebox each discussion, keep energy up, focus on what the team controls, keep actions specific ("vague actions do not happen"). After: write the output the same day, put each action in the backlog or plan so it competes for capacity, and open the next retro by reviewing them.

Limit: one to three new actions. If fewer than 60 percent of past actions were done, take fewer, not more. Run `scripts/retro_analyzer.py` to see completion rates and persistent themes (`references/scripts.md`).

Red flags and responses:

| Sign | Likely cause | Response |
|---|---|---|
| Same issue every retro | Actions treat symptoms; cause outside the team | Escalate as an impediment, or change the format and ask "why" five times |
| No actions come out | Team disengaged or unsafe | Ask what is not being said; use anonymous input |
| Blame in the room | Low safety | Reset the working agreement; talk to the individuals one to one; focus on systems |
| Actions never done | Not in the plan, no owner | Put actions in the sprint backlog; cap them at two |
| Facilitator talks most | Role confusion | Rotate the facilitator; ask questions instead of answering |
| Attendance dropping | Retro seen as useless | Show what changed because of the last one |

Rotate formats every two or three sprints, let the team choose sometimes, and switch when answers start to repeat. For a retro after an incident or when feelings run high, use a format with an emotional check-in. For a milestone or release, use a timeline or sailboat.

## Between sprints

After the retro, the sprint ends; the next begins immediately. Record in the sprint register: committed, completed, carried over, health and notes (`/pm:work-system-setup`). Carry-over is re-estimated for what remains, listed first in the next planning, and over 30 percent of capacity signals systematic over-commitment.

## How you can tell it worked

- The review demonstrated only items that meet the definition of done, and the product backlog changed afterward with the feedback traced to its source.
- The retro produced one to three actions, each with owner, date and success signal, and they sit in the next sprint's plan.
- The previous retro's actions were reviewed at the start of this one with an honest done or not done.
- Both events stayed inside their timebox.
