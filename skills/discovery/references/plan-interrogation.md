# Plan interrogation: one forcing question at a time

Purpose: question a fuzzy product plan until the decisions that define its outcome are locked, before any analysis, document or build starts.
Use it when: someone hands over a plan, roadmap, feature idea or strategy and you sense it has not been tested against basic discipline. It complements `references/red-team.md`, which attacks claims already written down; this one draws the missing decisions out of the owner.

## Rules of the session

1. **One question per turn.** Never a list.
2. **Offer a recommended answer** with its reason, so the owner can confirm or override quickly.
3. **Look before asking.** If the workspace already answers a question (a tree file, a discovery log, a scored backlog), read it and do not ask.
4. **Walk the tree depth first.** Finish a branch before opening the next; note which answers unlock which questions.
5. **Keep a ledger** of questions answered, overridden and open, with dates.
6. **Do not execute anything yet.** No analysis, no document, no loop, until the branches that define the outcome are resolved or the owner explicitly says to proceed with gaps flagged.

## The decision tree

| Branch | Forcing question | Recommended answer | If the owner cannot answer |
|---|---|---|---|
| 1. Outcome | Which single measurable outcome does this serve, with a number and a date? | Write it as the root of the opportunity tree before anything else | Stop: the plan has no target; go to `/pm:strategy` or `references/problem-statement-and-framing.md` |
| 2. Evidence | Which tested assumption says this will work, and how many independent participants back it? | Link the surviving test; one participant is an anecdote | Run the cheapest test first (`references/ideas-and-experiments.md`) |
| 3. Structure | Does the tree pass its structure check: opportunities as needs, two or more solutions on the target one, every solution with a test? | Run `scripts/ost_lint.py` and fix violations before any roadmap cites the tree | Rebuild the tree (`references/opportunity-solution-tree.md`) |
| 4. Prioritization | Would delaying any item by a quarter erode its value? | If yes, add a cost-of-delay view next to the score (below) and flag rank flips when one estimate changes by one step | Use `/pm:definition` prioritization and say which framework and why |
| 5. Measurement | Is the headline metric a leading measure of value delivered, with input metrics beneath it, or is it revenue or a vanity count? | A leading value metric with an input tree; each stage verdict needs a threshold | `/pm:go-to-market` north-star method and `/pm:analytics` |
| 6. Probabilistic features | If any feature gives uncertain outputs, where is the evaluation: a golden set of cases, a scoring rubric and guardrail limits? | Write the evaluation into the requirements before building; a launch judged by feel ships without tests | `/pm:ai-in-product` |

### Cost of delay in one paragraph

Score each candidate on three things, each from 1 to 10 relative to the others: user or business value, time criticality (value decays or a date is fixed), and risk reduction or opportunity enablement. Add them to get the cost of delay, divide by job size, and rank by the result (weighted shortest job first). It rewards small, urgent items and is only as good as the relative estimates, so show the ranking with its sensitivity: if moving one estimate by one step changes the order, say so.

## Per-turn format

```
Question i of n: <precise question>
Recommended: <answer and the reason>
Confirm, or override?
```

## Stop conditions

| Condition | Next step |
|---|---|
| All branches resolved | Hand the locked decisions, inlined, to the next skill (`/pm:definition`, `/pm:analytics` or the weekly loop in `references/discovery-sprint-and-cadence.md`) |
| Owner says "stop asking, just run it" | Proceed, and list every unresolved branch at the top of the output |
| Session abandoned | Save the partial ledger with its date so it can resume |

## Output after the session

A half-page decision ledger: outcome (number and date), evidence (tests and participant counts), tree status, prioritization method and result, headline metric and inputs, evaluation plan if relevant, and the open items with owners. Record durable choices in `/pm:records`.

## How you can tell it worked

- Each branch ends with a recorded answer, an override with its reason, or an open item with an owner.
- No analysis or build started while the outcome and evidence branches were open, unless the owner waived it in writing.
- The ledger names the outcome as a number with a date.
