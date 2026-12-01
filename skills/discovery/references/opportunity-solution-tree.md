# Opportunity solution tree

Purpose: structure discovery so the team maps the problem space before choosing solutions. The tree links one desired outcome to customer opportunities, candidate solutions and the experiments that test them.
Use it when: there is a target outcome and many ideas, when ideas jump straight to features, or when you must decide what to build next.

## The four levels

| Level | What goes there | Rules |
|---|---|---|
| Desired outcome (top) | One measurable product or business result, for example "raise 7-day retention to 40%". It comes from the goals or strategy | One outcome per tree. If you have three, draw three trees |
| Opportunities | Customer needs, pains or desires found in research. Written from the customer's side: "I struggle to...", "I wish I could..." | They are problems, not features. Group related ones; split big ones into children |
| Solutions | Possible ways to address one opportunity | At least three per opportunity before choosing. The whole product trio (product, design, engineering) ideates; engineering often has the best ideas |
| Experiments | Fast, cheap tests of the riskiest assumption behind a solution | Prefer tests where the participant risks something (time, money, reputation) over opinion tests. See `references/assumptions.md` and `references/ideas-and-experiments.md` |

## Procedure

1. **Fix the outcome.** Confirm a single measurable outcome. If it is vague, rewrite it with a metric, a baseline and a window.
2. **Map opportunities.** From interviews, analytics, support and requests, list 3 to 7 opportunities. Cluster duplicates. Phrase each as the customer would.
3. **Prioritize opportunities.** Score with the opportunity score (importance x (1 - satisfaction), both normalized to 0-1) when you have survey data; otherwise rank qualitatively. Details in `/pm:definition`. Keep the top two or three.
4. **Generate solutions.** For each kept opportunity, three or more solutions from product, design and engineering viewpoints. Do not commit to the first idea.
5. **Design experiments.** For the most promising solutions, one or two experiments with hypothesis, method, metric and success threshold.
6. **Draw the tree** as an indented hierarchy:

```
Outcome: <metric, baseline -> target, window>
+- Opportunity A (score, evidence)
|  +- Solution A1
|  |  +- Experiment: <hypothesis | method | metric | threshold>
|  +- Solution A2
|  +- Solution A3
+- Opportunity B
   +- ...
```

## Operating principles

- Opportunities, not features: customers describe needs; the team designs the solution.
- Compare and contrast: choosing among three beats accepting one.
- Discovery is not linear: when an experiment fails, kill the solution, return to the opportunity, explore another branch.
- Update weekly as interviews, analytics and experiments arrive; a tree that is not edited is dead.
- Link each opportunity to the evidence it came from (interview, query, ticket).

## How you can tell it worked

- The tree has exactly one outcome and every opportunity cites evidence.
- Each prioritized opportunity has at least three solutions and the chosen one has a running or planned experiment.
- The tree changed since the last review (a branch was added, killed or promoted).
