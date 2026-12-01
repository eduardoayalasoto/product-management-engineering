# Project life cycle: phases, gates, milestones, deliverables

Purpose: the five phases a project passes through, with the exit gate, the milestone and the deliverables of each, so a phase closes on evidence and not on the calendar.
Use it when: starting a project, deciding whether a phase may close, building the milestone list, or checking what is missing at a gate.

This is the project-management view. The product view (discover, define, plan, build, validate, launch, operate) lives in `/pm:start`; the two run side by side: one product stage usually spans several project phases.

## The five phases

| Phase | Question it answers | Milestone (gate) | Deliverables |
|---|---|---|---|
| 1. Initiation | Should we do this, and who authorizes it? | Charter approved by the sponsor | Business case, charter, stakeholder register, initial risks, named sponsor and project manager |
| 2. Planning | How, when, with whom and for how much? | Plan baselined (kickoff) | Scope baseline (scope statement, work breakdown structure, dictionary), schedule baseline with critical path, cost baseline, resource plan, RACI matrix, communication plan, risk register, quality plan, change-control rules |
| 3. Execution | Is the work being done as planned? | Each deliverable accepted against its acceptance criterion | Deliverables, status reports, decision log, issue log, change requests handled, team and stakeholder updates |
| 4. Monitoring and control | Are we still on the baseline, and what do we do when we are not? | Runs through execution; each review ends with a recorded decision | Variance reports, health score, forecast, corrective actions, updated risk register |
| 5. Closure | Is it finished, accepted and handed over? | Final acceptance signed and handover done | Acceptance record, handover pack, lessons learned, final cost and schedule, archive, release of the team |

Monitoring and control is not a step after execution: it runs in parallel from the baseline until closure (see `references/monitoring-control-and-closure.md`).

## Gate rule

A gate is passed by showing evidence, not by declaring. At each gate answer three questions in writing:

1. **Criteria:** which of the phase's exit criteria are met, with the artifact that proves each?
2. **Decision:** go, go with conditions (named condition, owner, date), hold, or stop?
3. **Authority:** who decided (the accountable role in the RACI matrix; see `references/raci-and-contact-matrix.md`)?

Record the answer in `/pm:records`. A gate passed with open conditions is a risk in the register until the conditions close.

## Exit criteria per phase

**Initiation**
- Problem or opportunity stated with a measurable benefit and the cost of not acting.
- Sponsor named, with authority over budget and scope.
- Success criteria written as numbers or yes/no checks.
- High-level scope, key deliverables, summary milestones, budget envelope and top risks present in the charter (`references/charter-and-scope-baseline.md`).
- Stakeholders identified, with a first RACI draft.

**Planning**
- Every deliverable decomposed to work packages with an owner and an estimate.
- Critical path computed; buffers placed where `references/schedule-and-critical-path.md` says.
- Capacity checked against the plan (`references/capacity-and-resources.md`).
- Risk register with owners, mitigations and early signals (`/pm:risks`); dependencies dated (`/pm:dependencies`).
- Baselines frozen: scope, schedule, cost. Later changes go through change control.
- Communication plan, reporting rhythm and escalation path agreed.

**Execution**
- Work is pulled against the baseline; each deliverable has a definition of done.
- Weekly status produced from evidence (`references/status-and-executive-reporting.md`).
- Decisions, issues and changes logged the day they occur.

**Monitoring and control**
- Health scored on the five dimensions (`references/health-review.md`) at the agreed cadence.
- Every variance beyond tolerance has a decision: correct, re-plan, escalate or accept.
- Forecasts are ranges (`references/flow-forecasting.md`).

**Closure**
- All deliverables accepted, or the unaccepted ones listed with a decision.
- Open risks, issues and dependencies transferred to a named owner or closed.
- Lessons learned recorded; benefit-measurement plan handed to the business owner.

## Milestone list: how to build it

1. Start from the gates above: charter approved, plan baselined, then one milestone per accepted deliverable group, then final acceptance.
2. Make each milestone an observable event with a date and an accountable role, never an activity ("Reporting module accepted by finance", not "Reporting work").
3. Mark the milestones on the critical path; those are the ones to protect.
4. Add a countdown for each: 14, 7, 3 and 1 days before, as in `/pm:risks` ("Anticipate").

## Tailoring

- Short or small projects merge Initiation and Planning into one gate, but keep the charter fields.
- Iterative delivery repeats Execution and Monitoring in cycles (`/pm:scrum`, `/pm:cadence`); the baseline then fixes outcomes and budget, and the scope baseline is the prioritized backlog.
- Never remove a gate for speed; shorten its paperwork instead.

## How you can tell it worked

- Every phase has a dated gate decision (go, conditions, hold or stop) with the accountable role named.
- Each milestone is an observable event with a date and an owner, and the critical-path ones are marked.
- No phase closed with an exit criterion unproven, unless a condition with owner and date sits in the register.
