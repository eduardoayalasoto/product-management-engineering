# Strategy types and the goals each implies

Purpose: choose which of five strategic emphases leads this period (growth, retention, revenue, innovation, operational) and derive company, product and team objectives from it.
Use it when: a planning round starts and leadership has not said what matters most, or goals from different sources pull in different directions.

## 1. Select

| If the priority is | Primary | Secondary |
|---|---|---|
| Scaling the user base | Growth | Retention |
| Reducing churn | Retention | Revenue |
| Raising revenue per customer | Revenue | Retention |
| Standing out in the market | Innovation | Growth |
| Improving efficiency | Operational | Revenue |
| Entering a new market | Growth | Innovation |

| Company stage | Typical emphasis | Why |
|---|---|---|
| Before fit is proven | Innovation | Find what works |
| Early growth | Growth | Scale acquisition |
| Growth | Growth plus retention | Balance getting and keeping |
| Scale | Revenue plus retention | Tune unit economics |
| Mature | Operational plus revenue | Efficiency and margin |

Questions to settle before choosing: what is the company's first priority this quarter; what is leadership measured on; where are the largest gaps against alternatives; what do customers stress; what can really move in ninety days.

## 2. The five types

For each: use when, company objectives with key result templates, how product cascades, sample team focus, metrics to track.

### Growth (acquisition and expansion)

Use when: fit is validated, channels scale, and you are ready to invest in growth loops.

| Company objective | Key result templates |
|---|---|
| Accelerate acquisition and expansion | Active users from X to Y; Z% period growth; N new markets |
| Reach fit in new segments | X users in the segment; Y% activation; Z use cases validated |
| Build a sustainable growth engine | Cut acquisition cost X%; referral rate to Y; organic share to Z% |

Product cascade: shareable features (referrals per user), a better first-run experience (activation up, time to value down), loops that make use invite use. Team focus: growth (signup and activation), platform (capacity and uptime), mobile (installs and mobile activation). Track: active users, growth rate, acquisition cost, activation rate, referral rate, channel efficiency.

### Retention (lasting value)

Use when: churn is above the norm, lifetime value against acquisition cost is weak, or stickiness is low.

| Company objective | Key result templates |
|---|---|
| Create lasting value and loyalty | Retention X% to Y%; satisfaction score X to Y; churn below Z% |
| Deliver a superior experience | Stickiness X%; satisfaction Y/10; support contacts down Z% |
| Maximize customer lifetime value | Lifetime value up X%; ratio to acquisition cost Y; expansion revenue up Z% |

Product cascade: sticky experiences (daily over monthly active ratio, weekly return), habit-forming features (adoption, sessions per user), expansion paths (upgrade touchpoints). Team focus: growth (retention loops, first-week churn), data (churn signals and model), platform (error rates, load time). Track: retention at day 1, 7, 30, 90; churn; satisfaction; stickiness; session frequency.

### Revenue (monetization)

Use when: profitability matters, pricing is being revised, or expansion revenue is the priority.

| Company objective | Key result templates |
|---|---|
| Grow revenue sustainably | Recurring revenue X to Y; Z% growth; gross margin at X% |
| Optimize monetization | Revenue per user up X%; Y pricing efficiency; Z new plans |
| Raise revenue per customer | Expansion revenue up X%; revenue churn to Y; upsell rate up Z% |

Product cascade: conversion to paid, premium capabilities with adoption targets, pricing aligned to value (see `references/pricing-and-monetization.md`). Team focus: growth (trial to paid, time to upgrade), platform (usage metering, billing cases), data (revenue forecast, expansion signals). Track: recurring revenue, revenue per user, gross margin, net and gross revenue churn, expansion revenue, lifetime value to acquisition cost.

### Innovation (differentiation)

Use when: the market is commoditizing, rivals are catching up, or a new technology opens a path.

| Company objective | Key result templates |
|---|---|
| Lead through innovation | N breakthrough capabilities; Y% revenue from new products; Z protected inventions |
| Lead the category on a chosen dimension | Rank first for X; Y recognitions; Z% awareness |
| Build a competitive moat | Shrink the parity gap X%; Y unique capabilities; Z switching barriers |

Product cascade: ship faster (time to market, experiments per quarter), unique technical capability, extensibility (interfaces, integrations). Team focus: platform (core technology), data (models and accuracy), mobile (mobile-first features). Track: time to market, revenue from new products, uniqueness, filings, innovation velocity.

### Operational (efficiency)

Use when: scaling strains the organization, costs are high, productivity or quality is falling.

| Company objective | Key result templates |
|---|---|
| Improve efficiency | Throughput up X%; cycle time Y days; Z% automation |
| Scale operations sustainably | X users per engineer; cost per transaction down Y%; operating leverage Z |
| Achieve operational excellence | Incidents down X%; team satisfaction Y; on-time delivery Z% |

Product cascade: faster delivery (review time, deploy frequency), less toil (automation, on-call load), quality (defects, coverage). Track: velocity or throughput, cycle time, deploy frequency, change failure rate, incident count and recovery time, team satisfaction (flow measures are explained in `/pm:analytics`).

## 3. Combining types

| Pairing | Rough split | Balanced goal |
|---|---|---|
| Growth and retention | 60/40 | Grow while keeping people |
| Revenue and retention | 50/50 | Monetize without churn |
| Innovation and growth | 40/60 | Differentiate to acquire |
| Operational and revenue | 50/50 | Efficiency for margin |

A balanced set might hold a growth objective, a retention objective and an operational objective, each with three key results. More than three emphases in one period dilutes all of them.

## How you can tell it worked

- One primary emphasis is named, with the reason from stage and evidence, and at most two secondary ones.
- Each company objective traces to product and team objectives (`references/okr-cascade.md`).
- The metrics listed for the chosen type exist in the dashboard (`/pm:analytics`).
