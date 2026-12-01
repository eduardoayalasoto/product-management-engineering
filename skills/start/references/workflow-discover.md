# Flow: discover (ideas to validated bets)

Purpose: take a product idea or opportunity from divergent thinking, through assumptions, to a discovery plan with experiments and decision rules. It also covers the lighter "brainstorm only" variant.
Use it when: you must decide what to build, kill or investigate and you have not yet validated demand, or you want ideas or experiments for an existing product.

Time: 15 to 30 minutes of structured work. Say so upfront. At each checkpoint the user may redirect, skip or go deeper.

## Inputs to ask for (most critical first)

- Stage: **existing product** (real users, usage data available) or **new product** (no validated demand; desirability before feasibility).
- What is being explored, what is already known (research, feedback, data), and which decision this feeds (build, kill, prioritize, pivot).
- Constraints (capacity, technical debt, platform limits), what was tried before, riskiest assumptions. Accept files, pasted text or conversation.

## Steps

| # | Step | Skill | Output | Gate |
|---|---|---|---|---|
| 1 | Frame the context and the decision | `/pm:discovery` | Stage, question, decision to inform | The decision is named |
| 2 | Diverge: ideas from three views (product, design, engineering); per idea give name, description, user impact, feasibility, impact and effort (H/M/L); top 10 with rationale; mark quick wins versus strategic bets | `/pm:discovery` | Idea list | **Checkpoint:** user picks 3 to 5 ideas to stress-test, or carries all |
| 3 | Surface assumptions per idea by risk category: value, usability, feasibility, viability, plus go-to-market for new products; use devil's-advocate views; merge into one master list | `/pm:discovery` | Assumption list | Every assumption has a category |
| 4 | Prioritize assumptions on impact by uncertainty; mark "leap of faith" ones (high impact, high uncertainty); group assumptions testable together | `/pm:discovery`, `/pm:definition` | Ranked assumptions | **Checkpoint:** user confirms what to validate first |
| 5 | Design 1 to 2 experiments per critical assumption. Existing product: A/B test, fake door, prototype, wizard-of-oz, concierge, spike, data analysis. New product: hypothesis in the form "X% of Y will do Z within S", pretotypes (landing page, explainer video, pre-order, concierge MVP). Give success criteria, effort, timeline; sequence by dependency and effort | `/pm:discovery` | Experiment table | Each experiment has a proceed or kill threshold |
| 6 | Compile the discovery plan (below) and log assumptions and decisions | `/pm:records` | Plan file | Saved to the living document named in the profile |
| 7 | Offer next steps: write a PRD, prepare an interview script, set up metrics, estimate effort and write stories | see Next flows | | |

## Brainstorm-only variant

Ask two questions if missing: ideas or experiments? existing or new product? Then run step 2 (ideas) or step 5 (experiments).

- Ideas: rank the top 5 with the reason and a quick-win flag. Sections: one list per perspective, top 5 table (rank, idea, why, quick win), next steps.
- Experiments: rank by learning per effort. Sections: hypotheses, experiment table (experiment, hypothesis tested, method, effort, timeline), details (setup, success criteria, risks, what you will learn).
- Offer: detail an idea into a spec, identify assumptions, design experiments, prioritize against the backlog (`/pm:definition`).
- Go broad first, then deep. If the user shares research or a transcript, extract insights before brainstorming.

## Discovery plan template

Date, product stage, discovery question; ideas explored; selected ideas with rationale; critical assumptions table (number, assumption, category, impact, uncertainty, priority); validation experiments table (number, assumption tested, method, success criteria, effort, timeline); experiment details (hypothesis, setup, measurement, decision criteria); timeline (week 1 experiments, week 2 experiments, week 3 analysis and decision); decision framework ("if X succeeds, proceed to Y; if it fails, pivot, kill or investigate"). Keep it a living document and update it as experiments run.

## Next flows

`references/workflow-write-prd.md`, `references/workflow-research-users.md`, `references/workflow-setup-metrics.md`, `references/workflow-write-stories.md`.

## How you can tell it worked

- The plan names the decision it feeds, and each critical assumption has an experiment with a numeric threshold.
- Both checkpoints (steps 2 and 4) were asked and the user's choices are recorded.
- For an existing product, usage data was checked before assumptions were written; for a new one, desirability risks come before feasibility risks.
