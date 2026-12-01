---
name: delegation
description: "Use when a product manager hands work to another person, team or AI agent, or must review what comes back: deciding what to delegate and what never to, writing a brief with the goal, constraints, traps and proof of done, setting boundaries for risky actions (send, publish, delete, spend), running several delegates at once, and reviewing a delegated result by its evidence instead of its report. Provides a briefing template, a review checklist, operating rules for AI agents, a project instruction file pattern and a guardrail pattern. Judgement stays with the owner."
---

# Delegation: a delegate is a partner

A delegate knows only what you hand it. **Brief the goal**, not only the task. A brief with the goal in it comes back with judgement ("this step is redundant, here is why"); a brief with only an instruction comes back with compliance, even when the instruction is wrong. Works the same for a colleague, a supplier team or an AI agent.

## What never delegates

| Stays with the owner | Why |
|---|---|
| What the product should do: thesis, scope, priorities, taste, reading the sponsor's wishes | Only the owner holds the intent |
| Accepting or rejecting findings and their severity | A finding is a claim until the owner judges it |
| Anything that leaves the building or cannot be undone: sending, publishing, deleting, committing spend, approving, changing shared tools | See `references/guardrails.md` |
| Final verification | You check the evidence yourself, you do not repeat the delegate's claim |
| Judging whether a milestone is done | The handoff supplies evidence for that judgement; it is not the judgement |

## Is it worth handing off

Size decides, not time. If the brief would be nearly as long as the work, do the work.

| Situation | Who |
|---|---|
| You know exactly what to change and it is mechanical | You, directly |
| It needs exploration or you are unsure of the mechanism | A delegate |
| A naive approach walks into a trap | A delegate, with the trap written in the brief |
| The result needs everything held in one head, or you need the reasoning yourself | You |

Use the parallelism or do not pay for it: if you will only wait, you took the latency and none of the throughput.

## The brief (three parts, in this order)

1. **Goal and why.** What outcome, for whom, and which decision this feeds ("we are choosing between A and B"). This is the part most often skipped and the one a delegate cannot reconstruct.
2. **Constraints that bind, including the do-nots.** Name the traps: the plausible shortcut that would be wrong and why. Name what may not be touched.
3. **Proof of done for this handoff.** What evidence will be accepted, which checks you will run yourself, and what the delegate must report if it could not check something ("written, not run").

Also: prescribe the means only when they are hard requirements; compress the evidence, not the context; ask the delegate to confirm or refute each load-bearing claim against a primary source; put long briefs in a file; when a fact changes mid-work, append a dated "Added while you work" section instead of a side message. Full template: `references/briefing-template.md`.

## While it runs

- Do not edit what a delegate is working on. Wait, or give separate copies.
- Never two writers on the same document or register at once; give each its own copy and merge deliberately, keeping both sides' entries.
- Several delegates at once is worth it only when their outputs do not overlap and you have time to review each; review is usually the bottleneck, not production.
- Parallel work shares more than files: accounts, test data, sequence numbers, calendar slots. Reserve shared numbers in each brief.

## When it comes back

- Treat the result as unreviewed work. Read it before believing it.
- Check that the work exists (the file changed, the record is there) before believing a report that says it happened.
- Rerun the checks yourself and replace any evidence the delegate wrote with your own.
- Separate the handoff into corrections you can accept and product decisions only the owner can make.
- Put a dated status line on top when you take a handoff over (accepted, reviewed by whom, what still waits), and keep your changes in their own section.
- If the same correct fix keeps failing, the model of the problem is wrong: stop fixing and ask a question that distinguishes two explanations.

Review checklist and evidence rules: `references/review-of-delegated-work.md`.

## Independent review

The one who produced the work does not clear it. Use a different person or a fresh agent session that did not build it and receives the deliverable and the goal, not your argument for why it is right. The reviewer's brief omits what earlier reviewers found.

## References

| File | Holds | Read when |
|---|---|---|
| `references/briefing-template.md` | Brief skeleton and the handoff the delegate writes back | Writing any brief longer than a paragraph, or reading a handoff |
| `references/review-of-delegated-work.md` | How to review a delegated result and what evidence to require | Work came back and you must decide whether to accept it |
| `references/ai-agent-operating-rules.md` | Rules for AI agents working on a product | Setting up or briefing an AI agent, or after one overstepped |
| `references/project-instructions.md` | The project entry file: owner choices, docs index, routing rows | Creating or restructuring the instructions an agent reads at the start |
| `references/guardrails.md` | Holding risky actions with checks, approvals and tooling rules, including hook mechanics | A rule keeps being broken, or an action must never happen unasked |
| `references/agent-instructions.md` | Full method for the entry file: shape, two sections, loading, where things go, always-on rules, budgets, prose versus code, writing a rule | Creating or restructuring the entry file, or an agent ignored a rule it had |
| `references/agent-instructions-router.md` | Routing rows, release and mistake passes, filing without accretion, orphan check | Writing routing rows, a rule was missed at its moment, or a document was added |
| `references/agent-instructions-rules.md` | Budgets, prose versus code, writing a rule, working rules, memory graduation | Setting budgets, adding a rule, or writing the working-rules section |
| `references/handoff-package.md` | Fields of a handoff between roles, examples along a project's chain, acceptance and recording | A role finishes a stage, or a handoff arrives and must be accepted |
| `references/windows-shell.md` | Running agents on a Windows machine: shell and path pitfalls | Agents run on Windows, or a command failed over quoting or paths |
| `references/windows-shell-text-and-analysers.md` | Text encodings, line endings and analyser prompts when agents run on Windows | A script or an analyser misreads text or paths on Windows |
| `references/windows-shell-processes-and-versions.md` | Process cleanup, permissions and the retest table by tool version | Agents leave processes behind, or behaviour changed after an upgrade |
| `references/scripts.md` | Neutral checkers for instruction files and text: budgets, reachability, encodings, argument probing | You want to verify the project's instruction files or find shell quoting problems |

Related: `/pm:records` (evidence levels, decisions), `/pm:quality-launch` (verification levels), `/pm:risks` (risks found while delegating), `/pm:profile-setup` (the profile that sets writable paths and limits).

## How you can tell it worked

- Every brief states the goal and the decision it feeds, the binding constraints with traps, and the proof of done.
- No result was accepted on a report alone: each acceptance cites evidence you inspected or reran.
- The actions in the never-delegate table were done by the owner, and any product decision found in a handoff reached the owner as a decision, not a correction.
