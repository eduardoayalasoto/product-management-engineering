# Jobs to be done

Purpose: describe what people are trying to get done, with the pains in the way and the gains they want, so solutions are judged against a job rather than a persona or a feature.
Use it when: clarifying unmet needs, preparing or coding interviews, repositioning a product, or writing job stories (`/pm:definition`).

## Core ideas

- People "hire" a product to make progress in a situation. The job is stable; the solutions around it change.
- A job has a functional side (the task), an emotional side (how they want to feel) and a social side (how they want to be seen).
- Competition is whatever else gets the job done, including spreadsheets, manual work and doing nothing.
- Segment by job and situation, not by demographics.

## Job statement

`When <situation>, I want to <motivation>, so I can <outcome>.` The situation is a trigger you can observe; the outcome is measurable by the customer.

## Canvas (fill from interview evidence)

| Block | Question | Evidence needed |
|---|---|---|
| Job | What is the person trying to accomplish? Main job, related jobs | Quote or observed behavior |
| Situation | When does the need arise, how often? | Specific recent instance |
| Pains | What blocks, costs or frustrates them? Workarounds? Severity | Quote and severity |
| Gains | What outcome would delight them? What does good look like? | Their words |
| Current solution | What do they use today and what do they like about it? | Named alternative |
| Desired outcomes | Measurable criteria such as "minimize the time to...", "reduce the chance of..." | Importance and satisfaction |
| Switching forces | What pushes them away (push), what pulls them to a new option (pull), what holds them back (habit, anxiety about change) | Switching story |

## Procedure

1. Collect jobs from interviews (`references/interviews.md`): ask for the last time they did the thing, not what they want.
2. Write one job statement per distinct situation. Merge duplicates; split jobs that have different success criteria.
3. For each, list pains and gains in the customer's words with an evidence reference.
4. Rate each desired outcome for importance and current satisfaction (0 to 1). Opportunity score = importance x (1 - satisfaction); see `/pm:definition`.
5. Feed the top opportunities to the opportunity solution tree (`references/opportunity-solution-tree.md`) and the value proposition work in `/pm:strategy`.
6. Check solutions: does this idea remove a ranked pain or deliver a ranked gain for a named job? If not, drop it or explain why it matters.

## Pitfalls

- A job is not a solution ("use a dashboard"). Test: can the job exist without your product category?
- Do not average different situations into one vague job.
- Pains and gains without a quote are guesses; mark them as assumptions (`references/assumptions.md`).

## How you can tell it worked

- Each job statement names a trigger situation and a measurable outcome, and contains no solution.
- Every pain and gain points to an interview or observation.
- The ranked job list explains at least one decision to build, delay or drop something.
