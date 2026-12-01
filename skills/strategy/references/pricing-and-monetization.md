# Pricing and monetization

Purpose: pick how a product earns money, design the price structure, estimate willingness to pay and plan pricing experiments.
Use it when: exploring revenue models, setting or changing prices, comparing free versus paid approaches, or preparing a migration for existing customers.

## 1. Monetization strategies (brainstorm three to five distinct)

For each strategy record:
1. **Name and description**: who pays and what they get.
2. **How it works**: revenue mechanics, value exchange, payment frequency and size, retention mechanisms.
3. **Audience fit**: why it resonates, needs it matches, addressable size.
4. **Unit economics**: estimated acquisition cost, lifetime value, break-even timeline, target gross margin (all labelled estimates).
5. **Risks**: adoption, price or feature sensitivity, competitive vulnerability, churn, implementation complexity.
6. **Competitive position**: how others monetize, what differentiates, switching barriers, defence against price cuts.
7. **Validation experiment**: cheap test (survey, landing page, pilot, free tier, waitlist), success metric and decision criterion, timeline and resources.

| Model | How | Fits | Typical risk | Test |
|---|---|---|---|---|
| Free base plus paid premium | Core free, advanced gated | High-volume, low-touch products | Low conversion (often a few percent); upgrade value must be clear | Launch free tier, track conversion and upgrade feedback |
| Subscription | Recurring access and updates | Continuous value | Churn; annual versus monthly cannibalization | Offer to beta users, measure churn and satisfaction |
| Usage-based | Pay by volume | Platforms, APIs, variable needs | Unpredictable revenue; customer cost anxiety | Track usage, pilot with 5-10 customers, model revenue |
| Seat-based | Price per user or team | Team and organization adoption | Sales complexity, long contracts | 5-10 interviews, validate seat price, define support |
| One-time purchase | Single upfront licence | Niche tools, templates | Launch-time revenue concentration; no recurring revenue | Limited launch, track conversion and satisfaction |
| Marketplace fee | Share of transactions | Platforms linking supply and demand | Liquidity cold-start; trust | MVP with few sellers, free period for supply |
| Advertising or sponsorship | Ads or partnerships | High-traffic consumer products | Experience degradation; advertiser concentration | Small segment test, measure engagement and revenue |

**Prioritize** by strategic fit (revenue, growth, profitability), ease of implementation, market validation potential and competitive advantage. Recommend one or two to test first, with a testing roadmap and success criteria. Most products end up hybrid.

**Consider:** revenue needed and by when; whether pricing must support growth; whether customers are ready to pay and for what; how competitors will respond; the gross margin required.

## 2. Pricing strategy

Steps:
1. **Understand delivered value**: core proposition; the customer's alternative and its cost; quantifiable outcomes (time saved, revenue gained, cost reduced); willingness to pay implied.
2. **Evaluate models**: flat rate (simple, predictable); per seat (collaboration); usage-based (infrastructure, APIs); tiered (distinct segments); free base (viral or network effects); free base plus usage (platforms); value-based (high-impact enterprise tools). Recommend the best fit.
3. **Analyse competitor pricing**: tiers and what is included; where you sit (premium, mid, budget); gaps; conventions.
4. **Design structure**: two to four tiers with clear differentiation; feature gating by value metric, not arbitrary limits; choose the **value metric** (users, events, storage, calls); anchor so the target tier looks like the obvious choice; annual discount commonly 15 to 20 percent.
5. **Estimate price sensitivity** with a four-question price sensitivity survey: price at which it is too cheap (quality doubt), cheap (good value), expensive (hesitation), too expensive (no purchase). Without survey data, estimate from competitor prices and value delivered and label it so.
6. **Plan experiments**: test pricing pages (price points, tier names, bundles); founder- or owner-led sales conversations; landing pages with different anchors; cohort conversion by price point.

## 3. Pricing recommendation output

```
Recommended model: <type>      Value metric: <unit charged>
| Tier | Price | Target segment | Key features | Positioning |
Free or trial strategy: what is free, what is gated, conversion triggers
Competitive benchmark: | Competitor | Model | Price range | Positioning |   (source + read date)
Revenue scenarios: conservative / expected / optimistic with assumptions
Migration plan (if changing): grandfathering, communication, timeline
Experiments: | Experiment | What it tests | Method | Duration |
Key assumptions: assumption -> how to test
Risks: risk | likelihood | impact | mitigation
Metrics: conversion by tier, revenue per user, upgrades and downgrades, churn by price sensitivity, elasticity signals
```

## Principles
- Start from customer value, not cost; cost-plus pricing leaves value uncaptured.
- Simple and predictable beats clever.
- A free tier works only if free users create value (network effects, referrals, liquidity).
- Pricing can change; customer trust is harder to rebuild. Always design a migration path.
- Monitor competitors; do not race to the bottom.
- Flag assumptions that need validation before launch.

## How you can tell it worked
- Three or more models were considered, one recommended with a reason tied to delivered value.
- A value metric is named and each tier states its target segment.
- Every estimate (willingness to pay, unit economics, revenue) is labelled and paired with a test.
- Changes to existing customers include a migration plan.
