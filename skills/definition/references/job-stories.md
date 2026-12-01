# Job stories

Purpose: express backlog items through the situation, motivation and outcome of the person, instead of a role, with acceptance criteria that prove the outcome is reached.
Use it when: context and trigger matter more than who the user is, the team works with jobs to be done (`/pm:discovery`), or role-based stories read as generic.

## Format

`When <situation>, I want to <motivation>, so I can <outcome>.`

- Situation: the trigger or circumstance, observable and specific.
- Motivation: what they want to do in that moment, free of solution detail.
- Outcome: the result they care about, in measurable words where possible.

## Procedure

1. Identify the situations that trigger the need (from interviews or observation).
2. Define the motivation behind the behavior.
3. Clarify the outcome the person wants.
4. Focus on the job, not the role; the same person in two situations gives two stories.
5. Write 6 to 8 acceptance criteria that validate the outcome is achieved, in observable and measurable language.
6. Link design mockups or prototypes.
7. Check size and independence as for any story (`references/user-stories.md`).

## Template

```
Title: <job outcome or result>
When <situation>, I want to <motivation>, so I can <outcome>.
Design: <link>
Acceptance criteria:
1. The situation is recognized (the trigger is detected or the entry point is available)
2. The system enables the motivation
3. Progress or feedback is visible
4. The outcome is reached efficiently (state the measure)
5. Edge cases are handled gracefully
6. Integrations and notifications work
```

## Example (shape only)

When I am preparing my weekly allowance for snacks, I want to see quickly how much I have spent so far, so I can be sure I do not run out of money before the weekend. Criteria: a weekly spending overview section; totals update when an expense is logged; a progress bar from 0 to 100% of the weekly budget; the remaining amount is highlighted; a log with breakdown by category; a notification at 80% of the budget; a reminder at 90% by Thursday evening; easy navigation to the detailed breakdown.

## Quality checks

- Replace the role with the situation: if the story reads the same with any role, it is a user story in disguise.
- The outcome is testable: someone can say yes or no.
- The situation came from evidence, not imagination; mark invented ones as assumptions (`/pm:discovery`).

## How you can tell it worked

- Each story names a concrete situation and an outcome a tester can confirm.
- Criteria cover recognition of the situation, the action, feedback, outcome and edge cases.
- Two situations of the same person produced two stories rather than one blended one.
