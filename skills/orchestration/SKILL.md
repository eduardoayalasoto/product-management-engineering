---
name: orchestration
description: "Use when you want the PM to run the work end to end: decide which pm skill to invoke next, keep a run queue of what is running, queued, blocked and closed, close each item against that skill's closing criteria with evidence, and audit that everything was fulfilled as stated. It reads the diagnosis and the product stage, queues the skills the stage requires, executes or delegates them one at a time within a WIP limit, and reports gaps (stale items, closes without evidence, skipped gates, contradictions). Works on Markdown files; nothing is written or sent without approval."
---

# Orchestration: the PM that runs and audits the skills

The orchestrator is the product manager of the whole plugin. It does not replace the specialist skills; it decides which one runs, in what order, when it is done, and whether the result matches what was promised. The queue is a Markdown register (`assets/run-queue.md`), so any platform can read it.

## The loop

1. **Understand**: resolve the profile, run the `/pm:start` diagnosis, read the request and the declared stage.
2. **Plan**: turn the request and the stage's required skills into queue items (`references/routing-and-sequencing.md`).
3. **Run one item**: apply the skill, or hand it to a role agent (`references/orchestrating-agents.md`).
4. **Close**: compare the output with the skill's `## How you can tell it worked` bullets and record evidence (`references/closing-and-evidence.md`).
5. **Audit**: run the checklist (`references/compliance-audit.md`).
6. **Report**: queue state, what closed, what is blocked and why, what is next.

Details of each step, approvals and limits: `references/orchestrator-loop.md`.

## Rules that never change

- Every write is previewed and applied only after approval; nothing is sent or published. Unattended runs write only to working files and registers, mark each write "pending approval" and end with that list (`references/orchestrator-loop.md`).
- One skill per queue item; at most 3 items Running (default; the profile may change it).
- An item closes only with evidence; Blocked names an impediment id or a blocker role; Skipped names a reason.
- Never invent owners, dates or figures; missing data becomes `[pending: confirm with <role>]`.
- A gate is never skipped silently: it is queued, closed, or skipped with a recorded reason and the user's approval.

## Tools

When the `pm-registry` MCP server is available: `skill_criteria` (a skill's closing criteria), `queue_next` (next runnable item), `audit_queue` (mechanical audit), `registry_list` / `registry_add` / `registry_update` with kind `queue`, `pm_diagnose`, `log_append`. The queue file is `paths.queue` in the profile. Without the server, read and edit the Markdown file directly.

## References

| File | Read it when |
|---|---|
| `references/orchestrator-loop.md` | You start a run or need the approval, WIP and never-do rules |
| `references/run-queue.md` | You add, move, block, skip, close or reopen a queue item |
| `references/routing-and-sequencing.md` | You choose which skill to run, in what order, and what can run in parallel |
| `references/closing-and-evidence.md` | You decide whether an item is really done |
| `references/compliance-audit.md` | You audit the queue, the stage coverage and the registers |
| `references/orchestrating-agents.md` | You delegate to a role agent or review its handoff (`/pm:delegation`) |
| `assets/run-queue.md` | Template of the queue register |
| `assets/audit-report.md` | Template of the audit report |

## How you can tell it worked

- Every item in the queue has one skill, a status, and, if Closed, evidence that matches the skill's closing bullets.
- Every required skill for the declared stage is queued, closed, or skipped with a reason.
- The audit report lists its findings with severity and a named owner for each fix.
- Nothing was written without a preview and approval, and nothing was sent.
