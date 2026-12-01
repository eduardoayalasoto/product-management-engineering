# Monitoring, control and closure

Purpose: how to keep a project on its baseline after the plan is frozen (variance, tolerance, corrective action, issues and decisions) and how to close it properly.
Use it when: running the weekly control loop, deciding what to do about a variance, or closing a project or a phase.

## Control loop (weekly, same day each week)

1. **Measure** against the baselines: schedule (milestone slip, critical-path float, buffer burn), cost (spent, committed, forecast to complete), scope (deliverables accepted, changes logged), quality (defects, acceptance results), risk (register health), people (utilization, blockers).
2. **Compare** to tolerance. Suggested tolerances, to be set in the charter: schedule 5 percent green, 5 to 15 amber, over 15 red; cost 5 percent over green, 5 to 15 amber, over 15 red.
3. **Diagnose** the cause of each variance before choosing a response (cause first, then effect).
4. **Decide** one of: correct (bring work back to plan), re-plan (change the forecast and, if needed, the baseline through change control), escalate (the decision belongs above you), accept (recorded, with the person who accepted).
5. **Record and tell:** log the decision, update the forecast, send the report (`references/status-and-executive-reporting.md`).

Rhythm that works: weekly project review, bi-weekly steering input, monthly portfolio review (`references/health-review.md`), quarterly strategic review.

## Variance and forecast measures

- Cost variance = earned value - actual cost; schedule variance = earned value - planned value (value in budget units, earned by accepted work).
- Cost performance index CPI = earned value / actual cost; schedule performance index SPI = earned value / planned value. Below 1.0 is behind or over.
- Estimate at completion, trend-based: EAC = budget at completion / CPI. Estimate to complete = EAC - actual cost.
- Treat these as signals, not truth: check them against the accepted-deliverable count.

## Logs the control loop depends on

| Log | Minimum content | Owner role |
|---|---|---|
| Risk register | See `/pm:risks`; reviewed by cadence by level | Project manager (each row has its own owner) |
| Issue log | ID, description, cause, impact, owner, severity, due date, status | Project manager |
| Assumption log | Assumption, validation owner, date | `/pm:capacity-changes` |
| Dependency log | Provider, need, date, confirmation | `/pm:dependencies` |
| Change log | Request, impact, decision, authority, date | Project manager |
| Decision log | Decision, options, who decided, date, rationale | `/pm:records` |

RAID means risks, assumptions, issues and dependencies. Keep them in one view so a risk that becomes an issue is moved, not re-typed.

## Issue handling

Severity guides who resolves and how fast: critical (project manager owns, technical lead resolves, sponsor informed, same day), high (technical lead owns, 24 to 48 hours), medium (team lead, within the week), low (team member). An issue open more than 30 days gets a decision: fix, defer or close with reason. Escalate by the path in `references/raci-and-contact-matrix.md`.

## Closure

1. **Verify delivery:** each deliverable accepted against its criterion, in writing; unaccepted ones listed with a decision.
2. **Handover:** operating instructions, ownership, support contacts, open items, access and credentials transferred (`/pm:records`, `/pm:measure-operate`).
3. **Open items:** every open risk, issue, dependency and change is closed or given a named owner in the receiving team.
4. **Financial close:** final cost against baseline, unspent contingency returned, commitments released.
5. **Benefits plan:** who measures the benefits in the business case, how and when (`references/business-case-and-roi.md`).
6. **Lessons learned:** a session with the team and key stakeholders; record what to repeat, stop and change; update the estimate-accuracy and risk-probability history so the next project starts better (`/pm:cadence`).
7. **Archive and release:** store the baselines, logs and final reports; release people and tools; thank the team.

Early closure (stop decision): same steps, plus a written reason and what is salvageable.

## How you can tell it worked

- Each weekly review ends with a recorded decision per variance beyond tolerance, with its cause.
- Forecasts and baselines sit side by side and the baseline was changed only through the change log.
- A closed project has a signed acceptance, a named owner for every open item, a lessons-learned record and a benefits-measurement owner.
