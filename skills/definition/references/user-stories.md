# User stories

Purpose: break a feature into backlog items that follow the three C's and the INVEST checks, with testable acceptance criteria. Also holds the shared procedure for choosing between the three story formats.
Use it when: writing stories, decomposing a feature or requirements document, or defining acceptance criteria. Alternatives: `references/job-stories.md`, `references/wwas.md`.

## Choosing a format

| Format | Shape | Pick when |
|---|---|---|
| User story | As a <role>, I want <capability>, so that <benefit> | Default; the role matters |
| Job story | When <situation>, I want <motivation>, so I can <outcome> | Context matters more than role; jobs-to-be-done teams |
| Why-what-acceptance | Why (strategy), what (deliverable), acceptance | Cross-functional teams that need business context in each item |

If the team has no preference, use user stories. Conversion between formats keeps the same acceptance criteria.

## The three C's and INVEST

- **Card:** a short title and one line. **Conversation:** the detail comes from talking with the team. **Confirmation:** acceptance criteria that prove it.
- **INVEST:** Independent, Negotiable, Valuable, Estimable, Small, Testable. One story is one deployable unit of value; if it needs another story to be useful, merge them. Write error handling and edge cases as their own stories, not bullets inside a happy-path story.

## Procedure

1. Analyze the feature from the supplied design and context; identify user roles and distinct journeys.
2. Decompose into 5 to 15 independent stories, each small enough for one sprint (if the feature has 15 or more, group into epics or phases: `references/epic-hypothesis-and-breakdown.md`). Order by dependency and priority.
3. For each story write: title, description line, design reference (a link or file to the design), and 3 to 6 acceptance criteria that QA can check without extra interpretation: observable behavior, validations, edge case, accessibility or performance when relevant, integration point.
4. Use plain language that a non-expert can read.
5. Flag stories that need design input or a technical spike before estimation. Tag priority (P0, P1, P2), effort (S, M, L) and dependencies.

## Template

```
Story n: <title>
As a <role>, I want <capability>, so that <benefit>.
Design: <link>
Acceptance criteria:
- [ ] <clear, testable>
- [ ] <edge case>
Priority | Effort | Dependencies
```

Backlog layout: header (feature, format, count, estimated effort), stories, a story map ordering must-have, should-have, nice-to-have (`references/user-story-mapping.md`), technical notes (API changes, data migration, infrastructure) and open questions that block implementation.

## Example (shape only)

Title: Recently viewed section. Description: as an online shopper, I want a "recently viewed" section on the product page, so that I can revisit items I considered. Criteria: shown at the bottom for users who viewed at least one product; hidden on the first product page of a session; excludes the current product; cards show image, title, price and when viewed; clicking a card opens that product page.

## Next

Test scenarios for each criterion: `references/test-scenarios.md`. Sample data for development: `references/sample-data.md`. Capacity check: `references/sprint-plan.md`.

## How you can tell it worked

- Every story passes INVEST and fits one sprint; oversized ones were split or flagged.
- Each acceptance criterion can be checked by someone who did not write it.
- Edge cases and errors have their own stories.
