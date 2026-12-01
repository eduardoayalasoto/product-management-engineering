# Run queue register

The Markdown register that holds what the orchestrator will run, is running and has closed. Use it when you add, order, block, skip, close or reopen an item. Template: `assets/run-queue.md`.

## Fields

| Field | Content |
|---|---|
| ID | `Q-001`, `Q-002`...; never reused |
| Skill | Exactly one `/pm:` skill name (for example `risks`) |
| Purpose | One line: what this run must achieve for this product |
| Depends on | Queue ids that must be Closed first, or `—` |
| Inputs | Files, registers or answers needed, with paths |
| Expected output | The file or register change that will exist at the end |
| Closing evidence | Filled at close: path or row checked, evidence level (E0-E3) |
| Status | Queued, Running, Blocked, Closed, Skipped |
| Queued on / Started on / Closed on | Dates, YYYY-MM-DD |
| Owner | A role, never a person |

## Statuses

| Status | Meaning | Needs |
|---|---|---|
| Queued | Planned, not started | Purpose and expected output |
| Running | Being worked now | Started on; counts toward the WIP limit |
| Blocked | Cannot continue | An impediment id (from the impediment register) or a named blocker role and what it must deliver |
| Closed | Done against the skill's criteria | Closing evidence and Closed on |
| Skipped | Deliberately not run | Reason in Closing evidence and the user's approval |

Allowed moves: Queued to Running, Running to Blocked, Blocked to Running, Running to Closed, Queued to Skipped, Closed to Running (reopen).

## Rules

1. One skill per item. A request needing two skills becomes two items with a dependency.
2. An item cannot start while any `Depends on` item is not Closed or Skipped-with-approval.
3. Blocked without an impediment id or a named blocker is invalid; the audit flags it.
4. Skipped without a reason is invalid. A skipped required gate is also noted in the decision log.
5. Closing without evidence is invalid; see `references/closing-and-evidence.md`.
6. Reopen: set Running, clear Closed on, keep the old evidence in the note with its date, and add why. Reopen when evidence turns out false, a contradiction appears, or the skill's output was changed by a later decision.
7. Never delete rows. Wrong rows are Skipped with the reason "queued by mistake".
8. Recurring work (a weekly) is a new item each cycle, not a reopened one.
9. A partial close opens ONE follow-up item per skill that groups all unmet criteria, Blocked with the named blocker; never one item per criterion.
10. If an upstream item is Blocked, a dependent item may be re-pointed to the items that really gate it; record the change in its Inputs.

## Hygiene

- Keep at most 3 Running (default WIP).
- Review Queued items at each planning; drop or reorder what the stage no longer needs.
- Record the date of the last audit at the top of the file.

## How you can tell it worked

- Every row has one skill, a valid status and the fields that status requires.
- No Running item depends on an item that is not Closed.
- No row was deleted; changes are visible as dated notes or status moves.
- The table header matches the template exactly.
