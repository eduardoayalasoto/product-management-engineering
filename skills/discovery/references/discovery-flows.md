# Discovery flows (end-to-end sequences)

Purpose: five ready sequences that chain the discovery references into one guided session, each with checkpoints where the user can redirect.
Use it when: the user asks for a whole cycle (discover), ideas or experiments, an interview session, metrics setup or a request triage, rather than a single tool.

Rules for all flows: ask the most important question first and conversationally; accept files, pasted text or conversation as context; say up front that a full cycle takes 15 to 30 minutes; at each checkpoint let the user skip or go deeper; save the result in the living document named in the profile.

## Flow 1: Full discovery cycle

1. **Context.** Existing product (continuous discovery with real users) or new product (initial discovery of unvalidated demand)? What is explored, what is already known, which decision it informs (build or kill, prioritize, pivot).
2. **Diverge.** Generate ideas from three viewpoints, present the top ten (`references/ideas-and-experiments.md`). Checkpoint: pick three to five to stress-test.
3. **Assumptions.** For each selected idea list assumptions by risk area (`references/assumptions.md`); merge into one master list.
4. **Focus.** Impact x risk matrix, mark leaps of faith, rank, group testable-together items. Checkpoint: which feel most critical.
5. **Experiments.** One or two per critical assumption, with success criteria, effort and timeline; sequence by dependency and effort.
6. **Plan document.**

```
Discovery plan: <topic>, <date>, stage, discovery question
Ideas explored | selected ideas and why
Critical assumptions: # | assumption | category | impact | uncertainty | priority
Experiments: # | assumption tested | method | success criteria | effort | timeline
Details per experiment: hypothesis, setup, measurement, decision rule
Timeline: week 1 experiments, week 2 experiments, week 3 analysis and decision
Decision framework: if <experiment> succeeds -> <next step>; if it fails -> pivot, kill or investigate
```

7. **Next steps** to offer: write the requirements (`/pm:definition`), prepare an interview script, set up metrics, draft stories for the smallest version. New products emphasize desirability before feasibility; existing products check usage data first. Keep the plan alive as experiments run.

## Flow 2: Brainstorm (ideas or experiments)

Parse two dimensions: **ideas or experiments**, **existing or new** product; ask for whichever is missing. Gather context (existing: product, users, opportunity area, constraints, what was tried; new: concept, target, current alternative, stage, riskiest assumptions). Run the matching section of `references/ideas-and-experiments.md`. Output ideas as perspective lists plus a top-five table flagging quick wins against strategic bets; output experiments as hypotheses (XYZ form for new products), an experiments table and details, ranked by learning per effort. Offer to detail an idea, identify its assumptions, design experiments or rank it against the backlog.

## Flow 3: Interview (prep or summarize)

Prep: ask what you want to learn, who, how long, what decision. Build the script (`references/interviews.md`), fit question count to the slot, add probes for the hypotheses to test, flag leading questions. Summarize: accept a transcript or notes in any form, extract participant profile, jobs, current workflow, pains, satisfaction signals, quotes, surprises, assumptions validated or not, feature reactions, action items. Then offer to compare with earlier summaries, update the assumption register or derive personas from several interviews.

## Flow 4: Set up metrics

Ask what is measured, its stage (pre-launch, new, mature), the current goals, existing metrics and what is missing, and the analytics stack. Define north star, inputs, health and counter-metrics, thresholds, dashboard spec, review rhythm (`references/discovery-metrics.md`). Offer metric queries, goals aligned to the framework, a cohort baseline or a weekly review template.

## Flow 5: Triage requests

Accept the batch (preserve columns), gather context on goals and weighting, cluster and score, write the triage report (`references/feature-requests.md`). Offer stories for the top items, solutions for a theme, experiments to test demand, or a stakeholder summary.

## How you can tell it worked

- The user could stop after any step with a usable partial result.
- Checkpoints were offered where a decision narrows the scope (selected ideas, critical assumptions).
- The saved document ends with a decision rule for each experiment, not only a list.
