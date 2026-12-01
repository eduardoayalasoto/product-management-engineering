# Activation and retention

Define the moment a new user first gets value (activation), find where they fall away, and choose fixes. Retention measurement itself lives in `/pm:analytics`.

Use it when: signups do not become active users, early retention is weak, or onboarding needs a redesign.

## Define activation

Activation is the first action that predicts staying, not a signup or a login. Find it by comparing retained and churned users: which early action (within the first days) separates them most? State it as an event with a time window, for example "completes the core task within seven days of signup".

| Field | Content |
|---|---|
| Activation event | The precise action |
| Window | Time allowed after signup |
| Evidence | Cohort comparison supporting it |
| Rate and baseline | Share of new users reaching it |
| Time to value | Median time from signup to the event |

## Diagnose the drop

Build the funnel from signup to activation and note the biggest drop. Then classify the cause:

| Cause | Typical signal | Typical fix |
|---|---|---|
| Unclear value | Quick exit; no first action | Sharper promise on the page; first-run guidance |
| Too much friction | Stalls at forms, setup or integrations | Fewer steps; defaults; import tools |
| Wrong user | Never fits the profile | Tighten targeting and qualification |
| Missing trigger | Never returns after day one | Reminders tied to progress, not noise |
| Value not reached | Tries, then fades | Shorter path to the first outcome; templates; examples |

Combine numbers with qualitative evidence: session recordings, short interviews with drop-offs.

## Retention levers

- Habit: a regular reason to return (a recurring task, report or notification of something relevant).
- Depth: more of the product's value discovered (second and third use cases).
- Switching cost: data, integrations and collaborators that make leaving costly, earned by value and not by lock-in tricks.
- Support and success contact for accounts with risk signals.

## Plan template

| Step | Metric | Baseline | Target | Intervention | Owner | Test |
|---|---|---|---|---|---|---|

Prioritize by impact on the activation rate and cost to build; test one change at a time with an experiment (`/pm:analytics`).

## Guardrails

Do not pad activation with trivial actions. Track downstream retention of activated users to confirm the event really predicts staying.

## How you can tell it worked

- Activation is one event with a time window, supported by a cohort comparison.
- The largest funnel drop has a diagnosed cause and an owner-assigned test.
- Activated users show higher later retention than the rest, confirming the definition.
