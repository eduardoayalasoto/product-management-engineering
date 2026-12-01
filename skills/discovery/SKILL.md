---
name: discovery
description: "Use when exploring a problem before deciding scope: framing the problem, preparing or summarizing user interviews, jobs to be done, building an opportunity tree, brainstorming ideas and cheap experiments, logging and prioritizing assumptions, triaging one request or a batch of feature requests, setting discovery metrics, proposing what to build from an idea, comparing strategic options, writing a vision statement, or stress-testing a plan with a red team review. Acts as research partner and critic, not as the single author of vision or strategy: the user decides. Outputs go to the living document named in the project profile."
---

# Discovery and strategy

Role of the AI here: **research partner and critic**, not a one-pass generator. Explore options, prepare before a conversation with a person, and challenge what the user has already written with conviction. Vision and strategy are the user's decision. This is stages 1 and 2 of the lifecycle (`/pm:start`).

## Discovery

| Tool | When | How |
|---|---|---|
| **Problem statement** | A request arrives as a solution or the team disagrees on the problem | Who, goal, obstacle, evidence, impact; reframe before committing. See `references/problem-statement-and-framing.md` |
| **Interview** | Before any scope decision | Guide with goal, segment, constraints and method; ask about past behavior, not opinions about what would be built; summarize each interview with quotes and one actionable finding |
| **Opportunity tree** | A desired outcome and several ideas | Outcome, then opportunities (needs), solutions, experiments. Prioritize the problem, never the feature |
| **Assumption register** | At every stage | Category (value, usability, viability, feasibility, plus ethics, go-to-market, strategy, team for new products), risk if false, evidence, owner. See `/pm:capacity-changes` |
| **Cheap experiment** | A critical assumption with no evidence | The smallest test that moves belief: a conversation, a query on the data, a paper prototype, a fake door |

**Rule:** a user does not design the solution. Ask what they are trying to achieve, what they do today and what it costs them; the team proposes the solution and checks it against that.

## Strategy

1. **Vision:** one sentence on who the product is for, what changes for that person and what success looks like. It must be able to be false.
2. **Options:** at least two real paths (build or buy; wide or minimal scope; now or later), each with cost, risk and what you would have to believe for it to be the right one. Market, positioning and value curves belong to `/pm:strategy` and `/pm:market-research`.
3. **Decision and record:** the chosen option and why, in the decision register (`/pm:records`), with what was discarded.
4. **Adversarial review (red team):** before committing resources, extract the load-bearing claims (if false, the plan dies), attack each in its strongest form and return for each: fails if, evidence to get this week, stop criterion, cheapest test. Rank by impact x probability of being wrong x cheapness to check; five at most; say what is well reasoned; end with what to do. Full procedure in `references/red-team.md`.

## References

| File | Use it when |
|---|---|
| `references/discovery-flows.md` | the user wants a whole cycle: discover, brainstorm, interview, set up metrics or triage requests |
| `references/problem-statement-and-framing.md` | stating or reframing the problem, or writing a testable hypothesis |
| `references/jobs-to-be-done.md` | clarifying jobs, pains and gains, or switching forces |
| `references/interviews.md` | preparing an interview script or summarizing a transcript |
| `references/opportunity-solution-tree.md` | mapping outcome, opportunities, solutions and experiments |
| `references/ideas-and-experiments.md` | generating ideas from several viewpoints or designing experiments (existing or new product) |
| `references/assumptions.md` | identifying risks across risk areas and prioritizing what to test first |
| `references/feature-requests.md` | analyzing and ranking a batch of requests |
| `references/incoming-request-triage.md` | deciding what to do with one incoming request |
| `references/discovery-metrics.md` | choosing north star, input, health and counter-metrics and thresholds |
| `references/propose-a-product.md` | an owner has an idea and wants it researched and proposed, interface first |
| `references/red-team.md` | stress-testing a plan before committing resources |
| `references/interview-analysis.md` | coding transcripts, rating pain severity, and deciding which findings are patterns (three or more participants) |
| `references/discovery-sprint-and-cadence.md` | running a ten-day discovery sprint, applying evidence rules, or measuring and restoring a weekly customer-conversation habit |
| `references/plan-interrogation.md` | questioning a fuzzy plan one forcing question at a time before anything is executed |
| `references/scripts.md` | running the interview tagger, assumption ranker, tree structure check or cadence score |

## Where outputs live

Outputs go into the living document named in the profile (vision, strategic options, assumptions). If the profile has no place for them, propose one in the diagnosis; do not create one unprompted.

## Hand-offs

Critical assumptions and new risks found here: `/pm:risks` and `/pm:capacity-changes`. Once scope is clear: `/pm:definition`. People to interview or align: `/pm:stakeholders`. Go-to-market assumptions: `/pm:go-to-market`.

## How you can tell it worked

- Every scope decision cites at least one piece of first-hand evidence.
- Every critical assumption has an owner, a test and a date.
- The strategy record shows at least two real options and what was discarded.
