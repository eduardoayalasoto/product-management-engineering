---
name: strategy
description: "Use when a product needs direction or a strategic choice: writing a vision, building a strategy canvas, designing a value proposition or value curve, choosing or comparing a business model (Business Model Canvas, Lean Canvas, startup canvas), setting pricing or monetization, scanning the environment (SWOT, PESTLE, Five Forces, Ansoff growth options), running a strategy session, assigning decision rights, or researching a company or competitor. Routes to the right method, states the principles that make strategy useful (focus, trade-offs, defensibility, testable hypotheses) and tells you which reference to open."
---

# Strategy

Strategy is a set of choices that reinforce each other: who you serve, what you offer them, what you will not do, and why others cannot easily copy it. This skill routes a strategy question to a method, keeps the output honest (hypotheses are labelled as hypotheses) and hands off to neighbouring skills once the direction is set.

## Principles

1. **Start from the customer's problem, not the product.** Markets are defined by problems and jobs to be done, not by demographics.
2. **Strategy is mostly what you say no to.** An explicit trade-off list is the cheapest test of whether a strategy exists.
3. **One segment per value proposition.** Mixed segments produce vague messages and curves with no shape.
4. **Coherence over completeness.** Every section must reinforce the others; defensibility comes from the whole set of choices, not one advantage.
5. **Label evidence.** Each claim is a fact (with source and date), an inference, or an assumption to test. Never present an assumption as a finding.
6. **Strategy ends in experiments.** Close every strategy output with the hypotheses that must be true and the cheapest test for each.
7. **Revisit on a cadence.** Review quarterly or when the market shifts; the vision changes slowly, the strategy more often.

## Router

| If the question is... | Open | Then often |
|---|---|---|
| "What are we aspiring to? Write a vision." | `references/vision-and-strategy.md` | value proposition |
| "Build the full product strategy." | `references/vision-and-strategy.md` | `references/strategy-flow.md` |
| "Why would a customer pick us?" | `references/value-proposition.md` | value curve |
| "How do we compare with alternatives on what matters?" | `references/value-curve.md` | competitor analysis in `/pm:market-research` |
| "What is our business model?" | `references/business-model-and-canvases.md` | pricing |
| "How should we charge? How do we make money?" | `references/pricing-and-monetization.md` | business model |
| "What is happening around us?" (internal and external factors, macro) | `references/situation-analysis.md` | industry and growth |
| "How attractive is this industry? Where can we grow?" | `references/industry-and-growth.md` | situation analysis |
| "Which methods, in which order?" | `references/strategy-flow.md` | - |
| "Align leaders on direction in a workshop." | `references/strategy-session.md` | decision rights |
| "Who decides what?" | `references/decision-rights.md` | `/pm:stakeholders` |
| "Set goals that cascade from company to teams." | `references/okr-cascade.md` | `references/strategy-types.md` |
| "Plan the quarter, the horizons, or decide on a pivot." | `references/strategic-planning.md` | `references/okr-cascade.md` |
| "Brief me on a company or competitor." | `references/company-and-competitor-research.md` | `/pm:market-research` |

## Working method

1. **Frame.** Ask what the product does, who it is for, its stage (idea, MVP, growth, mature), and what triggered the need (new product, pivot, planning cycle, funding, pricing change). Read any supplied documents first.
2. **Pick the lightest method that answers the question.** Quick hypothesis testing: Lean Canvas. New product needing strategy plus model: startup canvas. Mature business or investor material: Business Model Canvas. Messaging or fit: value proposition.
3. **Fill specifically.** Each section carries content for this product, not generic advice. Early-stage sections that are guesses are marked as hypotheses.
4. **Check coherence.** Do segment, value proposition, trade-offs, growth and defensibility fit together?
5. **Surface hypotheses and experiments.** List what must be true, ranked by risk, with a low-effort test each.
6. **Save and hand off.** Save as markdown. Offer the next step (see Hand-offs).

## Output conventions

- Date, product, stage and the evidence status at the top.
- Tables for segments, trade-offs, capabilities and metrics; short prose for vision and defensibility.
- A one-page condensed version when the audience is executive.
- Sources and read dates beside every external figure; "no source found" instead of an estimate.

## Hand-offs

| After strategy you may need | Use |
|---|---|
| Segment evidence, personas, sizing, competitor facts, surveys | `/pm:market-research` |
| Problem validation with customers | `/pm:discovery` |
| Turning strategy into objectives and a roadmap | `/pm:definition` |
| Launch, positioning and channels | `/pm:go-to-market` |
| Metrics and instrumentation for the North Star | `/pm:analytics` |
| Strategic risks and dependencies | `/pm:risks`, `/pm:dependencies` |
| Aligning sponsors and decision makers | `/pm:stakeholders` |

## References

| File | Use it when |
|---|---|
| `references/vision-and-strategy.md` | Writing a vision or the nine-section strategy canvas |
| `references/value-proposition.md` | Designing the six-part value proposition and its statements |
| `references/value-curve.md` | Comparing offerings on one segment's needs and choosing where to be unique |
| `references/business-model-and-canvases.md` | Choosing or filling the Business Model Canvas, Lean Canvas or startup canvas |
| `references/pricing-and-monetization.md` | Choosing monetization models, designing tiers, estimating willingness to pay |
| `references/situation-analysis.md` | Running SWOT or PESTLE, or a combined environment scan |
| `references/industry-and-growth.md` | Assessing Five Forces or choosing growth moves with the Ansoff Matrix |
| `references/strategy-flow.md` | Choosing the order of methods and the end-to-end command flows |
| `references/strategy-session.md` | Facilitating a product strategy session |
| `references/decision-rights.md` | Agreeing who recommends, decides, consults and is informed |
| `references/company-and-competitor-research.md` | Producing a research brief on a company or competitor |
| `references/okr-cascade.md` | Linking company, product and team objectives, scoring alignment and keeping the quarterly rhythm |
| `references/strategy-types.md` | Choosing the leading emphasis (growth, retention, revenue, innovation, operational) and deriving goals from it |
| `references/strategic-planning.md` | Running the quarterly cycle, a multi-horizon roadmap, or a structured pivot analysis |
| `references/scripts.md` | Checking a cascade of objectives with the alignment script |

## How you can tell it worked

- Every strategy section holds product-specific content, and anything unproven is labelled a hypothesis.
- The trade-off list names things the team will not do, and the value proposition names the alternative customers use today.
- The output ends with ranked hypotheses, each with a cheap test and a review date.
- Every external figure shows a source and read date, or "no source found".
