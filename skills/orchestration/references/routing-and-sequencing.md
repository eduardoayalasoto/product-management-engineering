# Routing and sequencing

How the orchestrator picks the skill to run from the user's intent, the product stage and its gates, and how it orders and parallelizes the queue. Use it when planning items or when a request does not name a skill.

## From intent to skill

| The user wants... | Queue |
|---|---|
| To know where things stand | `/pm:start` (diagnosis) |
| To open the week or run a ceremony | `/pm:cadence` |
| Sprints, backlog, estimates | `/pm:scrum` |
| A charter, plan, RACI, change control | `/pm:project-management` |
| Costs, funding, forecast | `/pm:budget` |
| Tools, access, templates, documentation space | `/pm:work-system-setup`, `/pm:access-control` |
| A risk or a dependency | `/pm:risks`, `/pm:dependencies` |
| A report or a stakeholder plan | `/pm:stakeholders`, `/pm:writing` |
| Whether it can ship | `/pm:quality-launch` |
| A scope or capacity change | `/pm:capacity-changes` |
| Records and propagation | `/pm:records` |

If the intent matches two rows, queue both as separate items. If it matches none, ask one question before queueing.

## Stage to required skills

The skills that normally must have run (or be run) before leaving a stage.

| Stage | Required skills |
|---|---|
| Discover | `/pm:discovery`, `/pm:market-research` |
| Define | `/pm:definition`, `/pm:strategy`, `/pm:project-management` (charter), `/pm:stakeholders` |
| Plan | `/pm:project-management`, `/pm:risks`, `/pm:dependencies`, `/pm:budget`, `/pm:capacity-changes`, `/pm:work-system-setup` |
| Build | `/pm:cadence`, `/pm:scrum`, `/pm:risks`, `/pm:dependencies`, `/pm:quality-launch` |
| Validate | `/pm:quality-launch`, `/pm:stakeholders`, `/pm:records` |
| Launch | `/pm:quality-launch`, `/pm:go-to-market`, `/pm:app-lifecycle`, `/pm:risks` |
| Operate | `/pm:measure-operate`, `/pm:analytics` |

Stage detection follows `/pm:start`; the declared stage in the profile is a starting point verified against the files. A skill that does not apply (for example `/pm:budget` for an unfunded internal tool) is Skipped with a reason, never omitted.

## Sequencing

1. Foundations first: profile, charter and registers before ceremonies; access and tools before sprint planning.
2. Risks and dependencies are re-run whenever another skill changes scope, plan or team.
3. Quality and launch items depend on the build items they check.
4. Use `Depends on` for real order only; do not chain items out of habit.

## Parallelism

Items run in parallel when they have no dependency between them, write different files, and fit the WIP limit. Example: `/pm:market-research` and `/pm:stakeholders` can run together; `/pm:budget` waits for the plan.

## Handoffs between roles

When an item changes hands, the sender produces a handoff package (`/pm:delegation`) and the receiver is the item's Owner. The orchestrator accepts the package only if it carries evidence, then closes or continues the item. See `references/orchestrating-agents.md`.

## Conflicts

If two skills' outputs disagree (plan dates vs capacity), queue a `/pm:capacity-changes` or `/pm:records` item and show both sources; do not pick one.

## How you can tell it worked

- Every queued item traces to a user request or to a required skill of the stage.
- No stage-required skill is missing without a Skipped row and its reason.
- Parallel items share no dependency and no output file.
- A request that matched no skill produced a question, not a guess.
