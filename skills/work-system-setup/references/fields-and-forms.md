# Work item types, fields and forms

How to define the shape of a work item: which types exist, which fields each carries, which form shows them, how items link, how privacy levels work, and how a project is created and handed on. Extends `references/tracker-design.md`.

Use it when: a project is created, data you need is missing from items, or forms are cluttered.

## Project creation sequence

1. Choose the project style: sprint-based, continuous flow, bug tracking or request desk.
2. Create the project from the matching template (or the plain-file folder).
3. Set name, short key, description, lead and default owner.
4. Set the notification rules and the permission set (`references/permission-schemes.md`).
5. Define item types and workflows (`references/workflow-patterns.md`).
6. Add fields only when the type table below says they are needed.
7. Create the first board and backlog view (`references/boards-and-dashboards.md`).
8. Verify: a sample item can be created, moved through every state and found by a filter.
9. Hand over to whoever runs the sprints (`/pm:cadence`).

## Type, field and form model

| Concept | Meaning | Rule |
|---|---|---|
| Work item type | A category with its own template and workflow | Five or fewer; each has one template |
| Field | One named piece of data | Reuse an existing field before creating one |
| Field context | The projects and types where a field applies | Narrow contexts keep forms short |
| Form | The set of fields shown on create, edit or a transition | One create form per type; transition forms only when needed |
| Type set | The types a project may use | Same set for similar projects |

## When to create a field

- The data is not in a standard field, or it is specific to your process.
- A report or an automation needs it.
- Somebody will read it. If nobody reads it, remove it.

Field kinds: text, number, date, single choice, multiple choice, cascading choice, person.

Steps: create the field, set its context, add it to the right forms, and make sure filters can search it.

Naming: prefix custom fields consistently, use Title Case for type names, keep one meaning per field name.

## Required versus optional

| Moment | Required |
|---|---|
| Create | Title, type, reason |
| Leave backlog | Estimate, area |
| Enter a sprint | Owner |
| Leave test | Evidence of the criteria |
| Close | Resolution |

Make a field required at the transition where it is needed, not at creation, so capturing ideas stays cheap.

## Linking items

| Link | Use |
|---|---|
| Blocks / is blocked by | Real dependencies (`/pm:dependencies`) |
| Relates to | Context without ordering |
| Duplicates / is duplicated by | Merge candidates; close the duplicate |
| Clones / is cloned by | Copies |
| Parent and child | Groups of stories, sub-tasks |

Rules: group stories under a parent for feature grouping; use blocking links to show dependencies; write the reason for a link in a comment.

## Privacy levels

Define levels (for example public, internal, confidential) that restrict who sees an item. Assign a level at creation when an item holds sensitive data, review who holds each level, and record changes. Never put secrets or personal data in an item, whatever its level.

## Bulk operations

1. Find targets with a filter (`references/filter-expressions.md`).
2. Preview the changes and confirm the filter matches only the intended items.
3. Apply to a small batch, then the rest.
4. Watch the background task and record the count.

Bulk state changes are useful for sprint cleanup and need the matching permission.

## Data quality

- Enforce required fields with validators on transitions.
- Keep id patterns consistent per project type.
- Clean up stale and orphaned items on a schedule.
- Archive finished projects instead of deleting them.

## Escalation and collaboration

| Escalate to the access administrator when | Work with the sprint facilitator when | Work with the project lead when |
|---|---|---|
| A new permission set or org-wide workflow is needed; users must be added or removed; licences or system settings change | Boards, backlog views, team filters or sprint reports change | Portfolio reports, cross-project dashboards or dependencies are needed |

Hand-offs: the project lead supplies structure, fields, reporting and integration needs; the tracker expert returns cross-project metrics, trends, workflow bottlenecks and data-quality findings; the sprint facilitator receives configured boards, velocity and burndown views, and capacity views.

## How you can tell it worked

- Every custom field has a named reader, a context and a place on a form.
- A new item of each type can be created with only the create-form fields, and cannot leave backlog without estimate and area.
- A bulk change was previewed and its count recorded.
