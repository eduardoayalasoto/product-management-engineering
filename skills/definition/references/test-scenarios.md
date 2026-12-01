# Test scenarios

Purpose: turn stories or acceptance criteria into scenarios a tester can execute without further interpretation: objective, starting conditions, role, steps with expected results.
Use it when: writing test cases or a test plan, defining acceptance tests for a story, or validating an implementation against its criteria.

## Procedure

1. Review the story and its acceptance criteria (or requirement, specification section, feature description).
2. Define the test objective: the specific behavior to validate.
3. Establish starting conditions: system state, data setup, configuration, permissions.
4. Identify the user role performing the test.
5. Break the interaction into steps, each with an observable expected result.
6. Add edge cases (invalid input, boundaries, concurrency) and failures.
7. Output scenarios ready for execution.

## Scenario categories

| Category | Covers |
|---|---|
| Happy path | The expected flow works. Write these first |
| Edge cases | Boundaries, unusual inputs, concurrent operations |
| Error handling | What happens when things go wrong; negative tests where it must fail gracefully |
| Security (if applicable) | Authentication, permissions, data access |
| Performance (if applicable) | Load, timeouts, large data; stated limits such as "loads within two seconds" |
| APIs | Rate limiting, timeout, malformed requests, authentication failures |

Every acceptance criterion maps to at least one scenario. Flag scenarios that need a special environment or third-party mocking.

## Template

```
Scenario: <clear name>
Tests: <story or requirement id>
Objective: <what this validates>
Starting conditions: <state>, <data or configuration>, <user setup or permissions>
User role: <who>
Steps:
| Step | Action | Expected result |
Expected outcomes: <observable results>
Postconditions: <state after completion>
Priority: critical | high | medium | low
```

After the scenarios:

```
Coverage matrix: requirement | happy path | edge cases | error handling | notes
Test data requirements: what data must exist to run them
```

## Example (shape only)

Scenario: view the "recently viewed" section. Conditions: the user has viewed at least two products and is on a different product page. Steps: open a product page and see the section at the bottom with previously viewed items; scroll to it and check thumbnails, titles and prices; check the current product is absent; click a card and arrive at the matching product page. Outcomes: the section appears only after at least one prior view; each card shows a "viewed" time; the section loads within two seconds.

## Next

Data to execute them: `references/sample-data.md`. Stories behind them: `references/user-stories.md`. Release gating and defect handling: `/pm:quality-launch`.

## How you can tell it worked

- Each acceptance criterion appears in the coverage matrix with at least one scenario.
- Negative and error cases exist, not only happy paths.
- A tester who did not write the story can run a scenario and decide pass or fail from the expected results alone.
