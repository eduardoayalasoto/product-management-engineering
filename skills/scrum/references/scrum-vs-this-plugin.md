# Scrum compared with this plugin's cadence and registers

Purpose: show where each Scrum event, artifact and accountability lands in this plugin, so a Scrum team can use `/pm:cadence` and the registers without duplicating them, and a weekly-rhythm team can borrow Scrum's rules.
Use it when: you adopt Scrum inside a project that already runs on `/pm:cadence`, or you wonder which skill owns a ceremony. The generic ceremony text stays in `/pm:cadence`; this file only maps and notes differences.

## Rhythm

`/pm:cadence` assumes planning at the start of the week, a daily on working days, a review at the end of the week and a weekly report after it. Scrum's unit is the sprint, one to four weeks. A one-week sprint maps one to one; for a two-week sprint, treat planning and review as the sprint's events and keep the weekly report and the weekly check of risks and dependencies on the other week. Ritual days and folders come from the project profile; set sprint length and start day there (`/pm:profile-setup`).

## Events

| Scrum | In this plugin | Add from Scrum |
|---|---|---|
| Sprint | The period between planning and review | Fixed length, stable goal, only the product owner can cancel it |
| Sprint planning | `/pm:cadence`, Planning, and its sprint planning and capacity guide | Three topics (why, what, how), forecast not promise, goal as the commitment, carry-over first (`references/events-planning-daily-refinement.md`) |
| Daily scrum | `/pm:cadence`, Daily, with the impediment log and escalation ladder | Developers own it; purpose is progress toward the sprint goal; formats (`references/events-planning-daily-refinement.md`) |
| Sprint review | `/pm:cadence`, Review, and its sprint review guide | Working session with stakeholders; backlog and forecast updated in the room (`references/events-review-retrospective.md`) |
| Retrospective | `/pm:cadence`, Retrospective, and the retro-to-improvement guide | Eight formats, red flags, action limits (`references/retro-formats.md`) |
| Backlog refinement | No ceremony: `/pm:definition` (criteria, "Done when") and `/pm:strategy` (ordering) | Weekly session, readiness gate, about two sprints ready (`references/product-owner-craft.md`) |

Not Scrum events, kept from this plugin: the weekly executive report (voice and rules in `/pm:stakeholders`), the handover note, and meeting minutes. They sit around the sprint, not inside it.

## Artifacts and commitments

| Scrum | In this plugin |
|---|---|
| Product goal | The product's strategy and objectives (`/pm:strategy`) in one sentence |
| Product backlog | The plan's deliverables and the backlog the team uses; items follow `/pm:definition` |
| Sprint goal | The week's goals in `/pm:cadence`, Planning, written as one outcome |
| Sprint backlog | The activity plan with owner and day, and the tasks in your tracker |
| Increment | What was demonstrated at review; "done" only if shown working |
| Definition of done | The "Done when" criterion on each deliverable, plus the team-wide definition (`references/artifacts-and-commitments.md`) |
| Definition of ready | The feasibility check in planning plus the readiness gate (`references/product-owner-craft.md`) |

## Registers

| Scrum need | Register | Notes |
|---|---|---|
| Sprint history | Sprint register in `/pm:work-system-setup` | Columns: sprint, goal, start, end, capacity, committed, completed, carried over, health, notes |
| Impediments | Impediment register in `/pm:work-system-setup` | One row per blocker on the day it is raised |
| Risks | `/pm:risks` | Impediments that threaten later sprints become risks |
| External needs | `/pm:dependencies` | Items waiting on other teams |
| Decisions, scope changes | `/pm:records` | A mid-sprint scope change goes in the change register |
| Team size changes | `/pm:capacity-changes` | Resets the velocity baseline |

Mapping the scripts' input to the registers (`references/scripts.md`):

| Script field | Register column |
|---|---|
| planned_points | Committed |
| completed_points | Completed |
| carry_over_points | Carried over |
| added_points plus removed_points | Scope change, noted in Notes |
| team capacity (if recorded) | Capacity |
| blockers: resolution_days | Impediment register: Raised on to Resolved on |

Keep the registers as the source and build the script input from them; do not keep a second record.

## Accountabilities

| Scrum | In this plugin |
|---|---|
| Product owner | The person who decides priority and acceptance; decisions logged via `/pm:records` |
| Scrum master | Whoever facilitates the cadence and removes blockers; the escalation ladder names the next rung |
| Developers | The team in the plan's activity owners, by role not by person |
| Stakeholders | `/pm:stakeholders` and, for a client, `/pm:client-governance` |

## Traffic light and sprint health

`/pm:cadence` proposes green, yellow or red with a written criterion. Scrum's health score (`references/sprint-health-and-metrics.md`) is a finer instrument: use the red, yellow, green rule for the weekly report and the six-dimension score for the team's own retro. When they disagree, explain the difference rather than averaging.

## Where Scrum and this plugin pull apart

| Topic | Scrum says | Plugin default | Resolution |
|---|---|---|---|
| Who attends review | Stakeholders invited by the product owner | Users or sponsors | Same; follow the profile's fixed questions |
| Plan changes mid-period | Scope renegotiated, goal fixed | Plan changes propagate to derived pieces (`/pm:records`) | Renegotiate scope, then propagate |
| Retro actions | Plan in next sprint | Actions go to the plan or task manager | Same |
| Estimation | Team's choice | Points or sizes in the sprint planning guide | Same |
| Roles | Three accountabilities | Project lead and role owners | Map as in the table above; do not duplicate roles |

## How you can tell it worked

- Each Scrum event in your team's calendar names the `/pm:cadence` section that runs it and none repeats that text.
- The sprint register and impediment register are the only place sprint numbers and blockers live, and the scripts' input is built from them.
- A mid-sprint scope change appears in the change register and in the sprint register's notes.
- The weekly report cites the cadence traffic-light criterion, and the team's retro cites the health score, without contradiction left unexplained.
