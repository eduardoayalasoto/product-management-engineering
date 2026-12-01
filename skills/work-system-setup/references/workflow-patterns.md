# Workflow patterns

Rules for designing the state machine behind a work item: states, transitions, who may move an item, what must be true first and what happens after. Extends the state table in `references/tracker-design.md`.

Use it when: a workflow is being designed or repaired, people argue about what a state means, or items get stuck or skip gates.

## Design principles

1. Mirror the real process; do not force artificial states.
2. A state exists only where the item waits for a different action or a different person.
3. Every state has an obvious responsible party.
4. Always provide a path back for rejected or reopened items.
5. Separate waiting from working: "In review" (queue) is not "Reviewing" (active). Pick one and say which.
6. Start with five states; add one only when a recurring problem proves it is needed.

## State categories

Map every state to one of three categories so boards, filters and metrics work across workflows.

| Category | Meaning | Examples |
|---|---|---|
| To do | Not started | Backlog, Open, New |
| In progress | Active or queued work | In progress, In review, Testing |
| Done | Finished | Done, Closed, Released |

Avoid an "undefined" category: a state nobody can classify is a state to delete.

## State sets by team type

| Team | States |
|---|---|
| Engineering | Backlog, Ready, In progress, Code review, QA, Done |
| Support | New, Triaged, In progress, Waiting on customer, Resolved, Closed |
| Design | Backlog, Research, Design, Review, Approved, Handoff |
| Bug tracking | Open, In progress, Fixed, Verified, Closed (Reopened returns to Open) |
| Minimal | Open, In progress, Done |

## Transitions

A transition is the action that moves an item between two states. Name it as a verb ("Start work"), not as the target state.

| Property | Meaning |
|---|---|
| Name | The action label |
| Form | Data collected during the move, only when needed |
| Conditions | Who may trigger it |
| Validators | What must be true before it runs |
| Post-actions | What the system does after it runs |

### Patterns

| Transition | Condition | Validator | Post-action |
|---|---|---|---|
| Start work | Assignee only | Item has an assignee | Clear any previous resolution |
| Submit for review | Assignee or project lead | All child items are done | Comment "submitted for review" |
| Approve | Member of the reviewers group | A comment is present | Set resolution, notify |
| Reject | Reviewer | A comment is present | Return to In progress, notify owner |
| Release | Release owner | Release version is set | Notify stakeholders |
| Close | Project lead | Time or effort recorded where the team tracks it | Set resolution |

## Conditions

| Condition | Use when |
|---|---|
| Only assignee / only reporter | Ownership matters |
| Has permission | A permission already models the right |
| In group or in role | A team gate, for example reviewers |
| Children resolved | Parent must wait for sub-items |
| Came from state X | A step must not be skipped |

Combining: several conditions on one transition all have to pass (AND). For OR, create parallel transitions with different conditions.

## Validators

| Validator | Checks |
|---|---|
| Required field | A field is filled |
| Field was changed | The field changed during the move |
| Pattern match | A field follows a format |
| Has permission | The actor holds a right |
| Previous state | The item came from a required state |

Examples: comment required on Reject; release version required on Release; effort recorded before Close.

## Post-actions and order

Typical actions: set a field, add a comment, assign to the lead or the reporter, clear a field, copy a value from the parent, notify. Order matters:

1. Set the state (always first).
2. Add the comment.
3. Update fields.
4. Write the change history (always near last).
5. Notify (last, so the message shows final values).

## Mapping item types to workflows

One workflow set per project; each item type points to one workflow.

```
Project: <name>
  Bug       -> bug-tracking workflow
  Story     -> development workflow
  Task      -> minimal workflow
  Epic      -> epic workflow
  Sub-task  -> follows its parent
```

## Cautions

- A "cancel from any state" transition is convenient and bypasses every gate; restrict who may use it.
- Screens or forms on a transition slow people down; use them only when the data cannot be captured earlier.
- Test with real users on a sample item; a diagram that looks fine can still confuse.
- Describe each state and transition in one line so a newcomer can read the workflow.
- Audit quarterly: remove states used by fewer than 5% of items.
- Lint the design before building it: `scripts/workflow_validator.py` finds dead ends, unreachable states, no terminal state and loops that cannot finish (`references/scripts.md`).

## How you can tell it worked

- The validator reports no error on the workflow file, and every state has a one-line meaning.
- A sample item completes every transition, including one rejection and one reopen.
- Every gate (reviewer, release, close) has a validator that blocks the move when its input is missing.
