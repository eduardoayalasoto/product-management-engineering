# Discovery sprint, evidence rules and weekly cadence

Purpose: run discovery as a time-boxed sprint when the problem is ambiguous, or as a weekly habit when the product already exists, with rules for what counts as evidence and clear stop states.
Use it when: an idea needs a go, pivot or stop decision within one or two weeks, or the team talks to customers irregularly and you need a way to measure and restore the habit.

## 1. Choose the mode

| Situation | Mode |
|---|---|
| High ambiguity, several functions must agree, nothing built yet | Discovery sprint (ten working days) |
| Existing product, steady stream of decisions | Weekly cadence (section 4) |
| One risky belief | A single cheap experiment (`references/ideas-and-experiments.md`) |

## 2. The ten-day discovery sprint

| Days | Work | Output |
|---|---|---|
| 1-2 | Set one measurable outcome with baseline and horizon; frame opportunities from first-hand evidence | Outcome and a first opportunity tree |
| 3-4 | Map assumptions in four categories (desirable, viable, feasible, usable); score risk and certainty; design tests with the decision rule written first | Test plan with owners |
| 5-7 | Problem tests (interviews, behavior analysis) and solution tests (prototype, concept, fake door) | Raw evidence with date, segment and method |
| 8-9 | Synthesize; list decision options | Options with evidence for each |
| 10 | Decision review with the people who commit resources | Proceed, pivot or stop, recorded in `/pm:records` |

A shorter variant for very high ambiguity compresses learning into five steps: understand, sketch, decide, prototype, test. Use it only when the right people can be in the room for the week.

Daily evidence review (15 minutes): what did we learn, which belief moved, which test is next. End each sprint with a decision, never with a report alone.

## 3. Evidence rules

1. One source is never enough for a major decision; combine what people said with what they did and with data.
2. Write the decision criteria before running a test ("proceed if at least 4 of 6 complete the task unaided").
3. Archive evidence with date, segment, method and sample size.
4. Insights need recurrence across independent participants; a single story stays anecdotal.
5. Never edit a gate to make it pass; if the tree or log fails a check, fix the work.

**Problem validation** is enough when: the same pain appears across several target users, people already use a workaround, and the cost of the pain can be measured. Reject weak opportunities early.

**Solution validation techniques**

| Technique | Measures |
|---|---|
| Concept test | Whether the value proposition is understood |
| Prototype usability test | Task success and time to complete |
| Fake door or concierge | Demand signal before building |
| Limited beta | Activation and retention signals |

Measure behavior, not stated preference.

**Assumption quadrants** (risk if wrong against certainty): high risk and low certainty first; high risk and high certainty, confirm quickly; low risk and low certainty, defer; low risk and high certainty, write down and move on. A ranking helper is in `references/scripts.md`.

**Tree quality checks:** at least three distinct opportunities before converging; at least two candidate solutions on each targeted opportunity; at least one assumption test per solution; every branch tied to an evidence source; opportunities phrased as needs, never as features; no solution attached directly to the outcome. Keep the tree live and update it after each conversation or test.

## 4. Weekly cadence (continuous discovery)

Target: at least one customer conversation every calendar week, each tied to the current outcome, and at least one resolved assumption test every two weeks.

| Signal | How to measure | Healthy |
|---|---|---|
| Weekly streak | Consecutive weeks with a conversation | 4 weeks or more |
| Coverage | Weeks with a conversation over weeks observed | 75% or more |
| Outcome linkage | Conversations connected to the outcome | 80% or more |
| Test throughput | Resolved tests (validated or invalidated) over the target | One per two weeks |

A composite score (streak 30, coverage 30, linkage 20, throughput 20 points) gives HEALTHY at 70 or more, AT-RISK from 40 to 69, DORMANT below 40; `scripts/discovery_cadence.py` computes it.

**One loop iteration**

1. **Observe:** score the log. Fewer than two conversations means there is no cadence yet; book the first two and write the outcome, then stop.
2. **Choose:** the first gap is the action (book the missing touchpoint, re-anchor the guide on the outcome, test the top untested assumption).
3. **Act:** one bounded action with the matching method.
4. **Verify:** lint the tree (`scripts/ost_lint.py`), re-score the log; the score must not drop.
5. **Record:** update the log and the tree.
6. **Stop with a named state:** graduate (healthy plus a validated assumption: hand to `/pm:analytics` for an experiment or `/pm:definition` for a requirements document), escalate (dormant for four or more weeks: tell the product owner the habit has stopped), or clean no-op (healthy, no gaps: book next week and end).

## How you can tell it worked

- A sprint ends with a recorded proceed, pivot or stop decision and the evidence behind it.
- Test decision criteria were written before the test ran.
- The cadence log shows a conversation in each of the last four weeks, or the escalation was made.
- The tree passes its structure check before any roadmap cites it.
