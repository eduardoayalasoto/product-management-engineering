# The PM loop playbook: five repeatable delivery loops

Purpose: five loops for day-to-day delivery management, each following the same contract (observe, choose, act, verify, record, repeat or stop) with a named trigger, a checkable gate and named stop states.
Use it when: turning a recurring management task into a bounded routine, or running a delivery goal step by step with verification.

Walkthrough with the skills to call at each step: `skills/start/references/workflow-pm-loop.md`. The governance gate for loops that agents join: `references/agentic-delivery-governance.md`.

## The loop contract

1. **Observe:** pull fresh state (never last week's numbers).
2. **Choose:** the single highest-leverage item.
3. **Act:** one bounded, reversible change.
4. **Verify:** a check that someone or something other than the actor can run.
5. **Record:** what was done, the evidence, the result.
6. **Repeat or stop:** at a named stop state.

Stop states: **success**, **clean no-op** (nothing to do: record and leave; do not invent work), **blocked**, **approval-required** (the next step needs someone's authority), **exhausted** (budget used up), **stagnated** (no progress across repeated rounds). Exhausted and stagnated are escalations, never reported as success. Default budgets: 3 attempts per task, 12 iterations per goal.

## Loop 1: flow loop (weekly)

- **Observe:** task export, flow measures (`references/flow-forecasting.md`).
- **Choose:** the oldest item beyond the 85th percentile of cycle time; age beats trend.
- **Act:** unblock, swarm or split it with the team.
- **Verify:** next week the item left the alert list and conformance to the SLE did not drop.
- **Stop:** success after two clean weeks; stagnated if the same item is flagged three weeks (escalate to the delivery lead by role); approval-required if the fix changes scope.

## Loop 2: health-report loop (each reporting period)

- **Observe:** health scores (`references/health-review.md`), reported statuses.
- **Choose:** the largest gap between derived and reported status.
- **Act:** investigate with the project lead; update risks and capacity.
- **Verify:** the gap narrows next period, and every red has an owner and a dated action.
- **Stop:** success; blocked if data is too poor to derive a status (fix data first).

## Loop 3: retro-action loop (each iteration)

The retrospective is not the loop; the completion rate of its actions is.

- **Observe:** the action list from past retrospectives and its completion rate.
- **Choose:** the oldest open action with a named owner.
- **Act:** finish it or kill it explicitly with a reason (a cancelled action with a reason beats a zombie).
- **Verify:** completion rate rises across three iterations.
- **Stop:** success at 70 percent or more; stagnated when flat for three iterations, then change the retrospective format (`/pm:cadence`, `/pm:scrum`).

## Loop 4: RAID hygiene loop (every two weeks)

- **Observe:** risks, assumptions, issues and dependencies missing an owner, a review date or a mitigation; issues open over 30 days.
- **Choose:** the stalest critical entry.
- **Act:** re-score (`references/risk-quantification.md`); run a pre-mortem for new work (`/pm:risks`).
- **Verify:** no critical entry without owner and mitigation; oldest review age below the review cadence.
- **Stop:** success; clean no-op when nothing is stale.

## Loop 5: communication cadence loop (weekly)

- **Observe:** which status meetings ran; which updates were sent; who asked "what is happening".
- **Choose:** the largest status-broadcast meeting.
- **Act:** replace it with a short written update (progress, plans, problems) and keep meetings for decisions (`references/status-and-executive-reporting.md`, `/pm:stakeholders`).
- **Verify:** the ratio of live to written updates falls; no escalation says "nobody told me".
- **Stop:** success; approval-required when a stakeholder insists on a live meeting (their call; record it).

## Rules across all loops

1. One bounded, reversible change per iteration.
2. Fresh state before every consequential action.
3. Separate the number you optimize from the number that accepts the result (if you tune SLE conformance, also check throughput and age).
4. Every escalation names a human role and attaches the evidence log.
5. Never edit a gate in order to pass it.

## How you can tell it worked

- Each loop run has a named stop state, and exhausted or stagnated runs show an escalation, not a success.
- Every loop step has evidence recorded (command output, saved report or decision entry).
- The stalest item of each loop shrinks across three runs.
