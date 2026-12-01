# Flow: pm-loop (drive a delivery goal to a verified close)

Purpose: turn a delivery goal into a bounded loop whose every step has evidence and whose end is a named state, so work closes on verification and not on optimism.
Use it when: you have a goal rather than a question ("get the review pack accepted", "bring the health score above 70"), or a task list in which agents will execute steps.

Method behind it: `/pm:project-management` (the PM loop playbook, flow forecasting and agentic delivery governance).

## Steps (gates are blocking: do not skip forward)

1. **Intake gate.** The goal must name one observable outcome and the check that proves it (a command, a saved report, a threshold). If it is vague, run the plan interrogation first (`references/workflow-grill-pm.md`), one question per turn.
2. **Observe.** Read the real state: the tracker export, the registers (`/pm:risks`, `/pm:dependencies`), the last report. If a source cannot be read, say so and continue with the rest; never fill from memory. Compute flow measures and health with the project-management scripts when a task export or project data exists.
3. **Plan.** Write the task list: id, title, human owner, who executes (person or agent), human reviewer for agent tasks, acceptance as a command or a numeric criterion. Run the loop gate in plan mode; fix every violation (owner, reviewer, checkable acceptance, evidence) before executing.
4. **Execute one task at a time.** Choose the highest-leverage task, make one bounded, reversible change, record the evidence. A retry means a changed approach; at most 3 attempts per task and 12 iterations per goal.
5. **Verify.** Run the task's acceptance check. Someone or something other than the actor judges the result; never edit the check to pass it. Use the stage's own gates too (`/pm:quality-launch` for releases, `/pm:cadence` for ceremonies).
6. **Close.** Run the gate in close mode. If any task is neither done nor waived, the close is refused: finish it, escalate it, or get a person's waiver with a reason. Then report: tasks, status, evidence, waivers, and the measures before and after.

## Stop states

| State | Meaning | Next |
|---|---|---|
| Success | All tasks done or waived with reasons, gate passes | Report and log in `/pm:records` |
| Clean no-op | Nothing needed doing | Record and leave |
| Blocked | A dependency or data gap | Log it (`/pm:dependencies`), name the owner |
| Approval required | A destructive or authority-bound step | Ask the named approver (`/pm:access-control`) |
| Exhausted | Budget used with work left | Escalate with the evidence; never report as success |
| Stagnated | No progress across rounds | Change the approach or the goal; escalate |

## Which skill does each step call

| Step | Skill |
|---|---|
| Observe, plan, close | `/pm:project-management` |
| Execute project work | `/pm:cadence`, `/pm:definition`, `/pm:capacity-changes` |
| Risks and blockers | `/pm:risks`, `/pm:dependencies` |
| Who decides and who is told | `/pm:stakeholders`, `/pm:project-management` (RACI directory) |
| Agent-executed work | `/pm:ai-in-product`, `/pm:delegation` |

## Rules

- Agents contribute; a named person owns every task and reviews every agent task.
- Fresh state before every consequential action.
- Every escalation names a role and attaches the evidence log.
- Nothing is written to files, sent or published without the user's approval.

## How you can tell it worked

- The plan passed the gate before execution, and the close gate passed (or a refusal was reported honestly).
- Every done task has evidence, and every waiver has a reason from a person.
- The run ended in one of the named stop states, and any exhausted or stagnated run shows an escalation.
