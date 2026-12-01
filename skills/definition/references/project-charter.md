# Project charter

Purpose: one short document that states why the project exists, what it will and will not do, how success is judged, who is involved, and what it may cost and take. It is the baseline for change control.

Use it when: a project or time-boxed initiative starts, before sprint planning, or when scope, budget or sponsor changes and the baseline must be restated.

## Sections

| Section | What it holds | Rule |
|---|---|---|
| Purpose | The problem or opportunity and why now, in 3-5 lines | Problem first, not the solution |
| Scope | Closed list of what is delivered | One line per deliverable |
| Out of scope | Closed list of what is not delivered | Written and agreed; without it there is no change control |
| Objectives | Results the project must achieve | Results, not tasks |
| Success criteria | Metric, baseline, target, data source, owner, measurement date | A target without a date is not a criterion; include post-launch checks (benefits tracking in `/pm:measure-operate`) |
| Stakeholders | Sponsor, users, approvers, affected teams | Roles, not names, in shared copies (`/pm:stakeholders`) |
| Team and cadence | Roles, capacity, iteration length, ceremonies | Link to the sprint plan (`references/sprint-plan.md`) |
| Budget and timeline | Total, categories, contingency, milestones with what is demonstrated and who confirms | Detail lives in the budget register (`/pm:budget`) |
| Assumptions | What is taken as true and who confirms it | Each has an owner and a check date |
| Risks | Top risks with cause first | Detail in the risk register (`/pm:risks`) |
| Dependencies | What is needed from others and by when | Detail in `/pm:dependencies` |
| Approval | Who approves, the date, the version | Changes after approval go through `/pm:capacity-changes` |

## Template

```
# Charter: <project name>   Version: <n>   Date: <YYYY-MM-DD>
Purpose:
Scope:
Out of scope:
Objectives:
Success criteria: | Metric | Baseline | Target | Source | Owner | Date |
Stakeholders: | Role | Interest | Decision right |
Team and cadence:
Budget (currency, total, contingency):
Timeline (milestone, what is demonstrated, who confirms, date):
Assumptions: | Assumption | Owner | Check date |
Risks (top 5):
Dependencies:
Approval: | Role | Decision | Date |
```

## Process

1. Gather the purpose and constraints from the sponsor.
2. Draft scope and out-of-scope together; read both aloud with the sponsor.
3. Write success criteria with numbers, sources and dates.
4. Build the roles matrix (RACI matrix in `/pm:stakeholders`) and the budget register.
5. Get written approval. Store the charter as the first record; later changes are versioned, not overwritten.
6. Hand the scope, criteria and cadence to the delivery lead as the input to the first planning.

## How you can tell it worked

- Out of scope is written and signed off with the same date as scope.
- Every success criterion has a baseline, a target, an owner and a date.
- The budget and timeline in the charter match the register and the plan.
- A change to scope, budget or date refers to a version of the charter.
