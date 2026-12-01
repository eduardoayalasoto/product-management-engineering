# Experiment design

Plan an experiment so its result can drive a decision: hypothesis, metrics, sample size, duration, guardrails and stopping rules, fixed before data arrives.

Use it when: you want to test a change, planning an A/B test, or deciding whether an experiment is the right tool. Analyze results with `references/ab-test-analysis.md`.

## Is an experiment the right tool?

Use one when the change is reversible, traffic is enough to detect a meaningful effect in reasonable time, and units can be randomized. Otherwise use a before/after comparison with caveats, a staged rollout, user research, or a fake-door or prototype test.

## Experiment card

| Field | Content |
|---|---|
| Hypothesis | "If we [change], then [metric] will [direction, size] for [population], because [reason]" |
| Decision | What we will do for each outcome (ship, iterate, stop) |
| Population and unit | Who is included; the randomization unit (user, account, session) |
| Primary metric | One metric tied to the decision; exact definition |
| Guardrail metrics | Things that must not degrade: revenue, errors, load time, support volume, churn |
| Minimum detectable effect (MDE) | Smallest change worth acting on |
| Sample size and duration | From baseline, MDE, confidence and power |
| Split | For example 50/50 |
| Stopping rules | Fixed before launch |
| Owner and dates | Start, planned end, review |

## Sample size intuition

- Needed sample grows with the square of 1 / MDE: halving the detectable effect needs about four times the users.
- Noisier or rarer metrics (small baseline rates, high variance) need more.
- Typical settings: 95% confidence, 80% power. Rough per-variant size for a rate: n = (Z for confidence x 2 x p x (1 - p)) / MDE squared with p the baseline and MDE absolute; use a calculator for precision.
- If traffic is too low, choose a bigger change, a more sensitive metric, a longer run or a different method; do not run an underpowered test and read "no effect".
- Randomize at the level the effect occurs (account for team products), and keep users in one variant.

## Duration

Cover at least one to two full business cycles (whole weeks), and enough time for novelty to fade. Do not decide by calendar alone; also reach the planned sample.

## Guardrails and quality

- Choose a small set of guardrails in advance and set a harm threshold for each.
- Check the sample ratio against the planned split.
- Keep exposure logging independent from outcome logging; verify tracking in a short pilot.
- Avoid overlapping tests on the same users unless designed for it.

## Stopping rules

Write down before launch: the planned sample or end date; the harm condition that stops early (guardrail breach); that you will not stop on a good-looking early result; and what happens if the result is inconclusive. If you must look early, use a method built for repeated looks, or accept a stricter threshold.

## Multiple comparisons

Each extra metric or segment raises false-positive risk. Declare one primary metric; treat other cuts as exploratory and confirm in a follow-up.

## Record

Keep the card, the data, the analysis script and the decision together (`/pm:records`) so later teams can reuse the learning.

## How you can tell it worked

- Hypothesis, primary metric, guardrails, MDE and stopping rules were written before launch.
- Sample size and duration derive from baseline and MDE, not convenience.
- The decision for each outcome was agreed before data arrived.
