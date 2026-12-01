# RACI matrix

Purpose: state, for each deliverable or decision, who does the work, who answers for it, who is consulted and who is informed. It removes the "I thought you had it" gap.

Use it when: a project starts (charter), a role is added or leaves, a handoff keeps failing, or two people both think a decision is theirs.

## Letters

| Letter | Meaning |
|---|---|
| R, Responsible | Does the work |
| A, Accountable | Answers for the result and has the final say |
| C, Consulted | Gives input before the decision; two-way |
| I, Informed | Told after; one-way |

## Rules

1. **Exactly one A per row.** Zero means nobody decides; two means a conflict.
2. At least one R per row. The A can also be R.
3. Keep C small; every extra C slows the decision.
4. Rows are deliverables and decisions, not tasks.
5. Columns are roles, not names, so the matrix survives staff changes.
6. A role with only I in every row probably belongs in the communication plan instead.

## Template

| Deliverable or decision | Sponsor | Product lead | Delivery lead | Engineering | Quality | Operations | Users' representative |
|---|---|---|---|---|---|---|---|
| Charter and scope | A | R | C | C | I | I | C |
| Budget and changes to it | A | R | C | I | I | I | I |
| Sprint plan and goal | I | A | R | C | C | I | I |
| Unblocking an impediment | I | C | A | R | I | I | I |
| Release decision | I | A | C | R | C | C | I |
| Executive report | I | A | R | C | I | I | I |
| Handover to operations | I | A | C | R | C | R | I |

Adapt the roles and rows; keep the rule of one A. A sponsor who is accountable for many rows is normal; the check flags overload only when a role is accountable for most rows.

## Conflicts

| Symptom | Fix |
|---|---|
| Two A in a row | Ask the sponsor to name one; the other becomes C |
| No A | Assign the role closest to the outcome |
| One role is R in most rows | Overload risk; log it in `/pm:risks` and `/pm:capacity-changes` |
| A is not available at decision time | Name a delegate in writing (`/pm:strategy`, decision rights) |

## How to review

1. Review at kickoff, at every change of team or scope, and at each phase gate.
2. Walk row by row and ask each A: "Do you accept this?"
3. Check escalation: when an R is blocked, who is told first.
4. Store the matrix with the charter; log changes as decisions (`/pm:records`).

## How you can tell it worked

- Every row has exactly one A and at least one R.
- Each A has confirmed the row.
- The matrix uses roles and has a version and date.
- The last disagreement over who decides was solved by looking at the matrix.
