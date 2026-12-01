# Governing delivery when AI agents contribute

Purpose: the accountability rules for delivery work in which software agents execute tasks: who owns, who reviews, what counts as done, how loops end honestly.
Use it when: delegating tasks to an agent, planning an automated delivery loop, or reviewing whether agent-produced work can be accepted.

Product-level guidance for working with agents is in `/pm:ai-in-product`; delegation of work between people in `/pm:delegation`. A script enforces the rules below: `references/scripts.md` (`loop_gate.py`).

The failure mode is not bad output but unowned output: work that no human answers for, that nobody verified, closed on the optimism of whatever produced it.

## Delegation model

Delegating transfers execution, never accountability. The human stays the owner; the agent is a contributor. Every action stays logged and auditable. Multi-step plans pause for a person at decision points. Gates:

- **G1:** every task names a human owner.
- **G2:** every task executed by an agent also names a human reviewer who is not the agent (the owner may review, but a second pair of eyes is better for critical work).

## Verification discipline

- **G3, checkable acceptance:** acceptance is a command that returns pass or fail, or a criterion that contains a threshold (a number). "Looks good" or "improved" cannot gate anything.
- **G4, evidence before status:** a task is done only with recorded evidence; a waiver needs a recorded reason from a person. Never record a pass you did not observe.
- The actor does not judge its own work. The checker is run or read by someone or something else, and the checker is never edited to make it pass.

## Terminal honesty

- **G5:** a loop cannot close while any task is neither done nor waived.
- **G6:** an exhausted budget (attempts per task or iterations per goal) with work left is an escalation to the named human with the evidence log, never a success report. Budgets fire mechanically, not when the actor feels finished.

## Actions needing approval

Destructive or hard-to-reverse actions (deleting records, changing permissions, org-wide settings, sending external messages, moving work to done without evidence) are approval-required stop states, not loop steps. Name the approver before starting. Access rules: `/pm:access-control`.

## Design principles

1. **Workflows before agents:** most management automation is a fixed routine (classify, run a check, report). Use an open loop only when each cycle needs fresh feedback.
2. **Clear criteria make evaluator loops work:** a generator and a critic only improve results when acceptance is checkable, which is why G3 comes before the loop starts.
3. **Structured context, not stuffing:** give the agent state through a saved file or a structured query it can re-read, so a fresh session can continue any iteration.
4. **Data hygiene is a precondition:** agents amplify the quality of the tracker they read. Complete fields, acceptance criteria in descriptions and honest statuses are prerequisites.
5. **Audit trail:** record who asked, which agent, what it changed, the evidence and who accepted.

## Plan shape

A loop plan is a goal, budgets and tasks. Each task: id, title, owner, executor (human or agent), reviewer, acceptance (command or criterion), status (to do, in progress, done, blocked, waived), evidence, attempts, waiver reason. Run the gate before executing (plan mode) and again before closing (close mode).

## Roles in the RACI

Add a row for each agent-executed deliverable: agent as R, owner as A, reviewer as C with a veto, sponsor as I. See `references/raci-and-contact-matrix.md`.

## How you can tell it worked

- Every task in a loop plan has a human owner, agent tasks have a human reviewer, and the plan passes the gate before execution.
- No task is marked done without evidence, and no gate was edited during the run.
- Any loop that ran out of budget produced an escalation with the evidence attached, not a success note.
