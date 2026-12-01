# Product lifecycle and gates

A product goes through seven stages. They can overlap: the normal case is one **main stage** and one or two in parallel (for example, building module B while validating module A). Each stage ends in a **gate**: a set of criteria that are demonstrated, not declared.

| Stage | Question it answers | Exit gate (shown with evidence) | Typical artifacts |
|---|---|---|---|
| 1. Discover | Is there a problem worth solving, and for whom? | Problem and user described with first-hand evidence; critical assumptions prioritized | Interviews, opportunity tree, assumptions |
| 2. Define | What will be built and how will we know it worked? | Scope, measurable success criteria and use cases accepted by whoever approves | Vision, use cases, area artifacts, goals |
| 3. Plan | How and when, with whom and which dependencies? | Plan with critical path, computed capacity, baseline of risks and dated dependencies | Plan, milestones, risk and dependency registers |
| 4. Build | Are we moving at the plan's pace? | Each deliverable meets its "Done when" criterion, demonstrated | Planning, daily, review, artifacts with progress |
| 5. Validate | Does the person who will use it say it works? | Acceptance by the areas (written record) and independently verified quality | Quality checklist, approvals, acceptance tests |
| 6. Launch | Is it ready for real use, and can it be reverted? | Launch gate passed; rollback plan; communication ready | Gate, release notes, adoption plan |
| 7. Operate | Is it used, does it work, does it improve? | Adoption and quality metrics in range; support and ownership defined | Metrics dashboard, incident log, improvement backlog |

## How the stage is determined

1. Start from `current_stage` in the profile (and `parallel_stages`).
2. Verify with evidence: is the previous stage's gate passed? If not, the real stage is the previous one, whatever the calendar says.
3. If work from two stages runs at once, state which is the critical path; that one is the main stage.
4. Return rule: if during Validate a scope change invalidates a Define criterion, the stage goes back to Define for that module and is logged as a change (`/pm:capacity-changes`).

## What the plugin does in each stage

| Stage | Skills that activate | Question the diagnosis asks |
|---|---|---|
| Discover | `/pm:discovery`, `/pm:stakeholders` | Which assumption, if false, kills the product? What is the cheapest test? |
| Define | `/pm:discovery`, `/pm:definition`, `/pm:capacity-changes` | Who approves and how is it recorded? What stays out? |
| Plan | `/pm:definition`, `/pm:risks`, `/pm:dependencies`, `/pm:capacity-changes` | What depends on whom and by when? What is the critical path? Is there capacity? |
| Build | `/pm:cadence`, `/pm:risks`, `/pm:dependencies`, `/pm:client-governance` | What was demonstrated and what was only said? What is stuck and why? |
| Validate | `/pm:stakeholders`, `/pm:quality-launch` | Who has yet to accept? What if one area does not respond? |
| Launch | `/pm:risks`, `/pm:client-governance`, `/pm:quality-launch` | What can go wrong on day one? How is it reverted? Who tells whom? |
| Operate | `/pm:measure-operate`, `/pm:risks` | Which metric says it works? Who handles an incident? What is retired or improved? |

## Product size

The method does not change with size; the number of skills used does:

| Size | Used | Omitted |
|---|---|---|
| Small (under 4 weeks, 1 or 2 people) | Lifecycle, risks, dependencies, decisions, single source of truth | Formal strategy, full stakeholder map, communication plan |
| Medium | All of the above plus weekly cadence, stakeholders and sign-off | Advanced operations metrics |
| Large or with a client | Every skill, including client governance | Nothing |

## How you can tell it worked

- For the product's current stage there is a list of gate criteria, each with its status and evidence.
- Nobody moves to the next stage unless the previous gate is demonstrated or an exception is recorded with its decision.
- When stages overlap, the critical-path stage is named as the main one.
