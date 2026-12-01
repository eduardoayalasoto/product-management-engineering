# User story patterns and acceptance criteria

Purpose: story templates by type, acceptance criteria formats, the INVEST check with its failure patterns, and the antipatterns to fix at refinement.
Use it when: writing or reviewing a story, giving feedback on criteria, or deciding whether a story is ready. Ordering and splitting: `references/product-owner-craft.md`. Fuller definition and discovery guidance: `/pm:definition`.

## Standard format

```
As a [persona],
I want to [action or capability],
so that [benefit or value].
```

Example: as a marketing manager, I want to export campaign reports to a document, so that I can share results with people who have no system access.

## Templates by type

| Type | Template | Example |
|---|---|---|
| Feature | As a [persona], I want to [action] so that [benefit] | As a user, I want to filter results so that I find items faster |
| Improvement | As a [persona], I need [capability] to [goal] | As a sales rep, I need faster search to find records without interrupting a call |
| Bug fix | As a [persona], I expect [behavior] when [condition] | As a user, I expect my session to stay active when I move between tabs |
| Integration | As a [persona], I want to [connect with a system] so that [workflow gain] | As an admin, I want to sync users with the directory so that staff are provisioned automatically |
| Enabler | As a developer, I need to [technical task] to enable [capability] | As a developer, I need a caching layer to enable sub-second loads |

Personas to reuse: end user (efficiency, simplicity, reliability), administrator (control, visibility, security), power user (automation, shortcuts), new user (guidance, safety), manager (reporting, oversight), external user (access, security, documentation). Replace them with real personas from `/pm:discovery` when you have them.

## Acceptance criteria

Preferred: Given a precondition, When an action, Then an outcome.
- Given the user is signed in, when they choose export, then a download starts within two seconds.
- Given an invalid email format, when they submit the form, then an inline message asks for a valid address.
- Given the nightly sync did not run in 24 hours, when the scheduler fires at midnight, then all pending records are synchronized and logged.

Other patterns: should (expected behavior: "Should show a loading indicator when the call takes over half a second"), must (hard requirement: "Must encrypt data at rest to meet policy"), can (capability without harm: "Can undo the last action without losing other changes").

Coverage checklist per story:

| Category | Example |
|---|---|
| Happy path | Valid input gives a success message |
| Validation | Empty required field is rejected |
| Error handling | A user-friendly message when a service fails |
| Performance | Completes within a stated time |
| Accessibility | Reachable by keyboard only |
| Security | No sensitive data in addresses |

Minimum count by size: 1 or 2 points need 3 to 4 criteria; 3 to 5 points need 4 to 6; 8 points need 5 to 8; 13 or more, split the story. More than about 15 criteria means the story is too big.

Template for a ready story: title, epic, points, priority (must, should, nice), the story sentence, scenarios (happy, alternative, edge or error), notes (technical, dependencies, out of scope, links to designs), definition of done. Register templates: `/pm:work-system-setup`.

## INVEST check

| Letter | Question | Passes when | Red flag and fix |
|---|---|---|---|
| Independent | Can it be built without other uncommitted stories? | No blocking dependency | "After story X..." then combine or resequence |
| Negotiable | Is the solution open? | Several ways to deliver the value | Implementation inside the story: state the outcome instead |
| Valuable | Does a user or the business gain? | The "so that" is clear | No benefit clause: add one |
| Estimable | Can the team size it? | Understood well enough | "No idea": run a spike, then estimate |
| Small | Fits one sprint? | 8 points or less | Above 8: split |
| Testable | Can we verify it? | Criteria are measurable | "Should be better": add numbers |

## Story antipatterns

| Antipattern | Example | Fix |
|---|---|---|
| Solution story | "Implement a component" | "Show profile information" |
| Compound story | "Create, edit and delete users" | Three stories |
| Missing persona | "The system will..." | "As an admin, I want..." |
| No benefit | "I want to see a button" | Add the "so that" |
| Too vague | "Improve performance" | "Pages load in under two seconds" |
| Jargon | "Add a cache layer" | "Show results instantly" |

## Criteria antipatterns

| Antipattern | Example | Fix |
|---|---|---|
| Too vague | "Works correctly" | A specific given-when-then |
| Implementation detail | "Use this query" | State the outcome |
| Only the happy path | Success case only | Add error and edge cases |
| Untestable | "The user is happy" | Measurable behavior |
| Too many | 15 or more | Split the story |

## Spikes and bugs in the backlog

A spike is time-boxed learning; its output is an answer or a decision (recorded in the decision register, `/pm:records`) and it is not counted as delivered value. A bug is a story with the expected behavior and the condition; size it or reserve capacity for the expected rate.

## How you can tell it worked

- Each story names a persona, an outcome and a benefit, and a reviewer can state its INVEST result.
- Criteria cover the happy path, validation and at least one error case, and none uses "works", "better" or "user friendly" unmeasured.
- Nothing above 8 points sits in the ready area.
- Technical items are written as enablers that name the user capability they unlock.
