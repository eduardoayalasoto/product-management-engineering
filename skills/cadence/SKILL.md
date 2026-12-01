---
name: cadence
description: "Use when running or preparing the weekly rituals of a product: planning, daily, review, weekly executive report, retrospective, or end-of-session handover. Reads the plan, registers, meeting notes and open tasks, leads each ceremony in a fixed order, applies traffic-light criteria (green, yellow, red) and leaves a dated file per ceremony. Ritual days, patterns, folders and the fixed questions asked each week are configurable from the project profile. Everything it produces stays a draft until the user approves."
---

# Cadence: weekly ceremonies

Base rhythm: **planning at the start of the week, daily every working day, review at the end of the week, weekly report after the review.** The profile sets the real days and folders: `ceremonies.planning_day`, `ceremonies.review_day`, `ceremonies.planning_dir`, `ceremonies.review_dir`, `ceremonies.planning_pattern`, `ceremonies.review_pattern` (file name patterns), `ceremonies.index` and `ceremonies.extra_indexes`. Without a profile, assume Monday and Friday and ask where the files go. Respect `calendar.holidays` and `calendar.breaks`: if a ritual day is not a working day, propose the nearest one.

Each ceremony leaves a file in the folder the profile names. Before creating one, look for the living document where it belongs.

## Fixed questions

The profile's `.pm/profile.md` may list **fixed questions** to ask in a given ceremony (for example, what is asked of the client every week, or the daily's closing question). Read them at the start and include them in the right step. If none are defined, use the defaults below.

## Before any ceremony

1. Read the plan (ceremonies, deliverables of the week, blockers and risks) and the per-area plans if they exist. If a deliverable differs, the per-area plans win.
2. Read the latest communication, the hours log (`paths.hours_log`) and the decision register.
3. Read open tasks from your task manager and meeting notes from the last few days (`meetings_scan` / `meetings_read` when `pm-registry` is available).
4. Run `pm_diagnose` (or read the registers) to bring overdue and due-soon items.
5. If there is a new transcript, extract decisions, owners and dates with citations; what was not said goes in as an open question.

## Planning

Order:

1. **Carry-over:** what is left from last week and why (pending first).
2. **Goals of the week:** taken from the plan; each goal breaks into deliverables and each deliverable into activities with a day and a role owner.
3. **Feasibility:** can it be demonstrated on review day? If not, rewrite the "Done when" on the spot (`/pm:definition`). Mark activities that depend on other teams (`/pm:dependencies`).
4. **Capacity:** people available this week against load (`/pm:capacity-changes`). If load exceeds capacity, cut now, not on review day.
5. **Risks and dependencies of the week:** review the highest-scoring risks and the dependencies due; each leaves with an action and an owner (`/pm:risks`).
6. **Fixed questions from the profile** (default: what do we need from the client or other teams this week, and by when).
7. **Team confirmation:** each area confirms or corrects its part.
8. **Close:** planning file, draft activity plan for the client, tasks in the task manager.

If planning changes the plan, apply propagation (`/pm:records`).

## Daily

A short guide, not a report: per area, what was committed and what is expected today; open blockers with the missing input; management tasks due today or already overdue; closing question (default: "Do you have any task or blocker from today?"). After the daily, record agreements, new blockers and actions with owner and date, and close what was already reported.

## Review

1. Compare what was planned against what was **demonstrated**. "Done" only if the "Done when" criterion was shown working.
2. Summarize per goal: done, in progress, blocked; cause before impact.
3. Close against artifacts: cross-check what was confirmed with the progress boards (`paths.progress_boards`, `progress_read`). Confirmed but unmarked items are listed as "done in reality but not marked"; marked without evidence, ask for it.
4. Review risks and dependencies: close the resolved ones, raise the level of those that moved, register the new ones.
5. Whatever did not close goes into the next planning's carry-over, with its reason.

## Weekly (executive report)

Fed by the review. Structure: greeting, headline of the week, status per area with traffic light, risks with the cause first, focus for next week, courteous close. Voice and rules in `/pm:stakeholders`. Always left as a draft. `weekly_data` gives the raw data when available.

**Traffic light:** the skill proposes it with a written criterion; the user decides.

| Color | Criterion |
|---|---|
| Green | Milestones on date; no overdue critical dependency; no high-score risk without mitigation |
| Yellow | One milestone at risk, or one overdue critical dependency with a valid plan B |
| Red | A committed milestone was lost or will be lost with no possible action inside what was agreed |

## Retrospective (every two weeks or when a milestone closes)

Formats: start-stop-continue; 4L (liked, learned, lacked, longed for); sailboat (wind, anchor, rocks, island). Before discussing, collect comments anonymously so the first voice does not set the agenda. At most three actions come out, each with owner, date and a signal that it worked; check whether the previous retro's actions were done. Actions go to the plan or the task manager, not just the minutes.

## Handover (end of session or shift)

One note that the next session reads first.

1. **Reconcile before writing:** compare what is believed with what is on disk: changed files, jobs in progress, plan state. An inherited report is a claim.
2. **Content:** goal; where we are (done, confirmed, pending to send); evidence (what was verified and how); to do, in order; open decisions with options, recommendation and who decides; where each thing lives; next concrete action (never "continue").
3. **Where it lives:** in the profile's convention; if none, the work-log section of the single source of truth (`paths.ssot`).

Beyond the weekly rhythm, this skill also covers sprint reviews with users, workshops, meeting minutes, release notes, anonymous voting in a room, and a status board for long-running or parallel work. When a retro keeps surfacing the same friction, change the working setup itself, not just the minutes.

## References

| File | Use it when |
|---|---|
| `references/retro.md` | Running a retrospective: formats, themes, actions, carry-over |
| `references/retro-to-improvement.md` | A retro or session exposed repeated friction and you want a durable fix in templates, checklists or automation |
| `references/sprint-review.md` | Demonstrating the period's results to users or sponsors and collecting feedback |
| `references/workshop-facilitation.md` | Designing and running a working session that must end with decisions |
| `references/summarize-meeting.md` | Turning a transcript or notes into minutes with decisions, owners and dates |
| `references/anonymous-input-and-voting.md` | Collecting anonymous input, independent votes or audience questions with or without a tool |
| `references/release-notes.md` | Writing user-facing notes for something that shipped |
| `references/handover.md` | Ending a session or shift with a note the next one can start from |
| `references/status-board.md` | Work runs for hours, spans sessions or workstreams, or the owner asks "where are we?" |
| `references/sprint-planning-and-capacity.md` | Planning a sprint: goal, capacity from availability, commitment check, what to cut |
| `references/daily-standup-and-impediments.md` | Running the daily, logging blockers, escalating with timers and closing the loop |
| `references/sprint-metrics.md` | Computing velocity, commitment accuracy, carry-over, burndown and sprint health |
| `references/meeting-analysis.md` | Analyzing transcripts for communication patterns, meeting effectiveness and trends across meetings |
| `references/meeting-quality-signals.md` | Looking up the thresholds, wording lists and effectiveness score used by the meeting analysis |
| `references/scripts.md` | Running the bundled transcript statistics script |

## How you can tell it worked

- Each ceremony leaves a dated file in the profile's folder and the index points to the current one.
- Everything called "done" was demonstrated, not just reported.
- Ritual days and fixed questions match the profile, and no ritual lands on a holiday or break unannounced.
- The weekly draft's traffic light cites the criterion row that justifies it.
