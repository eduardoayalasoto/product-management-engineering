# Flow: grill-pm (interrogate a delivery plan before running it)

Purpose: question a delivery plan one decision at a time, with a recommended answer for each, until the outcome, measures, ownership, risk and limits are fixed; nothing runs before that.
Use it when: a plan or goal is fuzzy ("make delivery better", "get the project back on track") and you are about to start the project loop or a health review.

Method behind it: `/pm:project-management` (flow forecasting, agentic delivery governance, PM loop playbook) and `/pm:risks` (pre-mortem).

## Rules of the interview

1. One question per turn.
2. Always give a recommended answer and the reason.
3. Look in the workspace before asking: a saved report, register or task export may already answer it.
4. Walk the decision tree depth first; note which answers depend on earlier ones.
5. Track answered questions in a short list so none repeats.
6. Execute nothing during the interview.

Turn format:

```
Question i of n: <one precise question>
Recommended: <answer, with the reason>
(Confirm, or override?)
```

## Decision tree

| Branch | Question | Recommended answer |
|---|---|---|
| 1 Outcome | What single observable outcome means done, and which check proves it? | A named artifact plus a check that passes or fails against it |
| 2 Measurement | Are you measuring flow (work in progress, throughput, cycle time, item age) before forecasting? | Measure first; a forecast over unmeasured flow is noise (`/pm:project-management`) |
| 3 Forecast honesty | Is any date in this plan a single-point promise? | Replace it with a range and a confidence; refuse forecasts on fewer than 10 finished items |
| 4 Ownership | For each task an agent will execute, who is the human owner and who reviews? | Name both now; the loop gate refuses the plan otherwise |
| 5 Decision rights | Who is accountable for each deliverable and decision, and whom do you address first? | Fill the RACI and the directory (`/pm:project-management`, RACI and contact matrix) |
| 6 Risk | Has a pre-mortem been run on this plan? | Thirty minutes: "it failed; why?"; turn the top clusters into owned risks (`/pm:risks`) |
| 7 Dependencies | Which external inputs does the critical path need, and are they dated and confirmed? | List each with provider and date (`/pm:dependencies`) |
| 8 Budgets | What are the retry and iteration caps, and who reviews escalations? | 3 attempts per task, 12 iterations per goal, a named person |
| 9 Derived status | Is status self-reported or derived from signals? | Derive it and diff against the report to find watermelons |

Adapt the branches to the plan: a pure planning question may stop after branches 1 to 3 and 5 to 7.

## Stop conditions

- All branches settled: hand the locked decisions to the right flow: a question goes to the health review (`references/workflow-project-health.md`), a goal goes to the loop (`references/workflow-pm-loop.md`).
- The user says to stop and run: proceed with the unresolved branches listed as open assumptions (`/pm:capacity-changes`).
- Abandoned: offer to save the partial list of questions and answers for later, and write it only with approval.

## How you can tell it worked

- Each branch has a confirmed or overridden answer, or is listed as an open assumption.
- The hand-off names the locked outcome, its check, the owners and the limits.
- No step of the plan ran before the interview ended.
