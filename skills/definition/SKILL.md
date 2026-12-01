---
name: definition
description: "Use when defining or prioritizing what to build: writing a requirements document, scope and out-of-scope, measurable success criteria, user stories, job stories or why-what-acceptance items with acceptance criteria, story mapping, epics as testable hypotheses, splitting stories that are too big, backlog refinement, goals (OKR), milestones that state what is demonstrated and who confirms it, critical path, 'Done when' criteria, test scenarios, sprint planning, sample data, scoring opportunities (opportunity score, ICE, RICE, weighted matrix, MoSCoW), independent group voting, and outcome-based roadmaps. Prioritizes the problem, not the feature."
---

# Definition and prioritization

Stages 2 and 3 of the lifecycle (`/pm:start`). Output goes in the living documents named in the project profile (`paths.plan`, `paths.deliverables_matrix`, area artifacts).

## What is defined, and in what order

| Artifact | What it answers | Rule |
|---|---|---|
| Scope and out-of-scope | What is in and what is not, as a closed list | The "out of scope" is written and agreed; without it there is no change control |
| Success criteria | How we will know it worked | Measurable, with data source and measurement date |
| Use cases or stories | What the person using the product does | One story = one verifiable outcome; acceptance criteria as given / when / then |
| Goals (OKR) | Which result the work contributes to | Results, not tasks; one set per product unless the profile says otherwise |
| Milestones | What must work and by when | Each milestone says **what is demonstrated** and **who confirms it**, not just the date (profile `milestones[].confirms`) |
| Critical path | Which chain of dependencies sets the final date | Draw it once and review it before moving any date |

**Requirements document, yes or no.** It is optional. If the profile says the product is defined through other artifacts (area artifacts or specifications), do not recreate one. What cannot be missing is that scope, success and use cases are written in some living document. When one is wanted, keep it lean (`references/create-prd.md`).

## Writing a good "Done when" criterion

1. Describe what any team member can **do and see** at the end, not what was built.
2. Name the environment (local, development, production) and the data (real, test).
3. It is demonstrated on review day; if it cannot be, rewrite it in planning.
4. "Done" without a demonstration is "in progress".

## Well-split stories

If a story does not fit in one week or cannot be demonstrated alone, split it. Patterns: by workflow step, by business rule, by user type, by data variant, by happy path then exceptions, simplest case first. Each part keeps value for whoever uses it. Full list in `references/epic-hypothesis-and-breakdown.md`.

## Prioritization

Prioritize **the problem**, not the feature. Opportunity score = importance x (1 - satisfaction), both 0-1. ICE = impact x confidence x ease. RICE = (reach x impact x confidence) / effort. Weighted matrix for multi-criteria consensus. MoSCoW only to trim a closed scope. **Independent voting:** collect votes before discussion so the most senior opinion does not anchor the rest. Formulas, selection guide and the nine-framework overview: `references/prioritization-frameworks.md`.

## Outcome roadmap

> Enable **<segment>** to achieve **<outcome>** so that **<business impact>**.

Each outcome carries its metric, dependencies and a window (a period, not an exact date) unless it is a milestone committed to a third party. Procedure: `references/outcome-roadmap.md`.

## References

| File | Use it when |
|---|---|
| `references/create-prd.md` | writing or reviewing a lean requirements document with six-part value propositions |
| `references/user-stories.md` | writing stories and choosing between the three formats; decomposing a feature |
| `references/job-stories.md` | the situation matters more than the role |
| `references/wwas.md` | each item must carry its strategic reason (why, what, acceptance) |
| `references/user-story-mapping.md` | the backlog needs a whole-journey view or release slices |
| `references/epic-hypothesis-and-breakdown.md` | framing a big initiative as a testable bet or splitting an oversized item |
| `references/backlog-refinement.md` | items are not ready, estimates diverge, planning drags |
| `references/okrs.md` | setting objectives and key results |
| `references/outcome-roadmap.md` | converting a feature roadmap into outcomes |
| `references/prioritization-frameworks.md` | scoring and ranking problems or initiatives |
| `references/sprint-plan.md` | planning an iteration: capacity, selection, risks, definition of done |
| `references/project-charter.md` | turning the charter's success criteria, scope and out-of-scope list into stories and the definition of done (the charter itself is in `/pm:project-management`) |
| `references/test-scenarios.md` | turning criteria into executable tests |
| `references/sample-data.md` | producing fake data for development, tests or demos |
| `references/prd-formats.md` | choosing between a full document, one page, a feature brief or an epic, and running the review cycle |
| `references/prd-from-code.md` | writing requirements from an existing codebase, screen by screen, in business language |
| `references/rice-and-capacity.md` | scoring with fixed RICE scales, testing the ranking, balancing the portfolio and fitting capacity |
| `references/roadmap-communication.md` | presenting a roadmap or its changes to executives, engineers and customers; announcements and change drafts |
| `references/scripts.md` | running the RICE scorer, the code map or the changelog drafter |

Red-team review of a plan lives in `/pm:discovery` (`red-team`).

## Hand-offs

Dependencies discovered while planning: `/pm:dependencies`. Capacity and scope changes: `/pm:capacity-changes`. Risks of the plan: `/pm:risks`. Weekly execution of the plan: `/pm:cadence`. Release gating: `/pm:quality-launch`.

## How you can tell it worked

- Each deliverable has a demonstrable "Done when" criterion.
- Each milestone names who confirms it.
- The out-of-scope list is written and agreed.
