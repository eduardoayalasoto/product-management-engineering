# Why-what-acceptance (WWA) items

Purpose: write backlog items that carry their strategic reason, a short description and high-level acceptance criteria, so the team can decide with business context and keep the item negotiable.
Use it when: communicating strategic intent to a cross-functional team, writing product increments, or breaking features into work items where the reason must travel with the item.

## Format

| Part | Content | Limit |
|---|---|---|
| Title | What will be delivered | one line |
| Why | Connection to strategic context and team objectives | 1-2 sentences |
| What | Short description and design link; a reminder of the discussion, not a specification | 1-2 paragraphs |
| Acceptance | High-level observable outcomes, not detailed specification | 3-5 bullets |

## Procedure

1. Define the strategic why: link the work to business and team objectives (goal, key result or milestone).
2. Describe the what concisely and reference the designs.
3. Write acceptance criteria at outcome level.
4. Ensure independence: items can be built in any order.
5. Keep them negotiable: invite conversation rather than fix constraints; detail emerges while building.
6. Make each item valuable: it delivers measurable user or business value.
7. Ensure testability: outcomes are observable and verifiable.
8. Size for one sprint estimate; split if not (`references/epic-hypothesis-and-breakdown.md`).

## Template

```
Title: <what is delivered>
Why: <strategic context, 1-2 sentences, naming the objective>
What: <short description, design link; detailed specifications emerge in conversation>
Acceptance:
- <observable outcome>
- <observable outcome>
- <observable outcome>
```

## Example (shape only)

Title: real-time spending tracker. Why: users need immediate feedback to make conscious budget decisions; supports the goal of improving financial awareness. What: add a tracker that updates as expenses are logged and shows the current week against the budget. Acceptance: totals update within two seconds of logging; budget progress is shown with a bar; remaining budget is visible at a glance; multiple categories are handled correctly.

## When to prefer another format

Use user stories when the role is the key variable (`references/user-stories.md`); use job stories when the situation drives the design (`references/job-stories.md`). A WWA item is a good wrapper for a technical or enabling item whose value is only visible through its reason.

## How you can tell it worked

- Each item's why names a goal that exists in the plan.
- Acceptance bullets are outcomes a reviewer can observe, not implementation steps.
- Items can be re-ordered without breaking one another.
