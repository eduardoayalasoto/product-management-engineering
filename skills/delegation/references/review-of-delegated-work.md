# Reviewing delegated work

Purpose: decide whether a delegated result can be accepted, based on evidence you inspected rather than on the delegate's report.
Use it when: a person, team or AI agent hands back a deliverable, a summary, a register update or a "done".

## Principle

A report is a claim. Acceptance needs evidence the reviewer saw or reran. Match the evidence level to the stakes (levels in `/pm:records` and `/pm:quality-launch`: declared, seen, tested, accepted).

## Review in this order

1. **Did the work happen?** Open the file, record or register; check dates and authors. A run without access can return a convincing report with no change behind it.
2. **Compare with the brief.** Goal met? Each constraint and trap respected? Scope respected (nothing changed outside it)? Anything cut that the brief did not ask to cut? Count items before and after (rows, sections, scenarios) to catch silent deletions.
3. **Check load-bearing claims against primary sources.** Figures, dates, owners, quotes. Anything without a source becomes `[pending: confirm with <role>]`, never an assumed fact.
4. **Rerun the checks you named.** Recompute the totals, reread the source, replay the steps. Replace any evidence the delegate wrote with your own result.
5. **Look for what is missing.** Gaps the delegate did not flag; edge cases; derived documents that now disagree (`/pm:records`, propagation).
6. **Sort the findings.** Corrections you can accept yourself, product decisions only the owner can make (keep them separate), blockers, deferred items.
7. **Decide:** accept, accept with changes (list them), send back with specific reasons, or stop. Write a dated status line on top of the handoff.

## Evidence required, by type of claim

| Claim | Accept with |
|---|---|
| "I updated the register or document" | The changed rows seen in the file, with date and author |
| "Figures reconcile" | Your own recomputation from the source |
| "A stakeholder agreed" | The note, message or minute where it was said; otherwise mark pending |
| "A dependency is delivered" | The artifact received, seen in the target place |
| "Tested" or "validated" | The check you ran or the result you read; "written, not run" is not tested |
| "Nobody else does this" or "no data exists" | A primary-source search you can repeat; treat as extraordinary |
| "Fixed" | Behavior seen after the change; if two fixes failed, stop and rethink the cause |

## Rules of thumb

- Do not pass up "actions for the owner" untouched: do every one you can, then escalate only what needs a person (money, an approval, a judgement of taste).
- A builder's objection that is really a product decision goes to the owner as a decision.
- Independent review means a different person or a fresh agent session that did not produce the work and does not see your argument for it.
- Findings from a reviewer are claims too; weigh severity yourself before acting.
- When you take over a handoff, keep the delegate's text as written and add your own section below it.

## How you can tell it worked

- Each accepted item cites the evidence you inspected or reran, not "the delegate said".
- Corrections, owner decisions and blockers are listed separately, and the status line is dated.
- No figure, owner or date entered a register without a source or a pending mark.
