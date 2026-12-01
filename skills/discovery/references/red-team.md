# Red team: attack the plan before reality does

Purpose: find the load-bearing assumptions that would make a plan fail, attack them in their strongest form and hand back, for each, the evidence to collect this week, a kill criterion and the cheapest test.
Use it when: before committing resources to a requirements document, roadmap, strategy memo or one-line bet; when a plan has only met polite feedback.

A red team is not a pre-mortem. A pre-mortem imagines the plan already failed and narrates why. A red team attacks the live assumptions now, while the cheapest test can still run. The aim is a sharper decision, not a longer risk list: five real kill-assumptions with tests beat twenty generic risks.

## Procedure

1. **Extract every claim** the plan asserts as true: about the user, market, constraint, mechanism, timeline. Split into load-bearing (if false, the plan dies) and cosmetic. Attack only the load-bearing ones.
2. **Steelman, then attack.** State the strongest reason the claim could be true, then attack that version. An attack on a weak version proves nothing.
3. **Write each failure mode as "Fails if ___"**, concrete and falsifiable. "Fails if activation is not the real constraint" beats "execution risk".
4. **Rank** by (impact if wrong) x (likelihood of being wrong) x (cheapness to test). The top of the list is what to test this week. Lead with the ranking.
5. **Self-refute; do not fabricate.** Treat a risk as real unless the plan already cites evidence against it. If a claim is well reasoned, say so plainly. Never invent a weakness; a red team that manufactures doubt is as useless as one that rubber-stamps.
6. **For each surviving kill-assumption** give the operator something to do:

| Field | Content |
|---|---|
| Claim | The load-bearing assertion |
| Fails if | The precise condition that breaks the plan |
| Evidence to get this week | The specific figure, query or conversation that confirms or kills it cheaply |
| Kill criterion | The threshold at which you stop or change course |
| Cheapest test | The smallest experiment that moves the belief |

7. **Optional second opinion.** Only when the user asks, run the same plan through a different reviewer or model and mark where the two disagree; different reviewers miss different things. Default is single review without that friction.

## Output layout

```
Red team: <plan in one line>
Top kill-assumptions (ranked, 3 to 5): claim / fails if / evidence this week / kill criterion / cheapest test
What is well reasoned: state it explicitly and why
What I could not assess: gaps where the plan gave too little to judge
What to do now: the one test to run first
```

## Rules

- No strawmen: attack the steelman or do not attack.
- No generic risk lists: every item is specific to this plan.
- No fabrication: if the plan is strong, say so and name the one thing still worth checking.
- End with what to do, not only what to fear.

## Offers after the review

Turn the top kill-assumption into an experiment (`references/ideas-and-experiments.md`); run a pre-mortem as a complement (`/pm:risks`); rewrite the riskiest section of the plan to address what survived.

## How you can tell it worked

- Three to five kill-assumptions, each with a "fails if" that someone could check.
- The output names what held up, not only what is weak.
- A named person can run the first cheapest test within the week.
