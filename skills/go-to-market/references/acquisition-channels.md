# Acquisition channels

Compare individual channels with a common cost and learning model, and run small tests before committing budget. Motions (`references/gtm-motions.md`) describe the approach; this describes the channel and how to test it.

Use it when: deciding where to spend limited effort or money, ranking channels, or setting up the first channel experiments.

## Channel catalog

| Channel | Works when | Cost shape | Time to signal | Main risk |
|---|---|---|---|---|
| Organic search content | Buyers search for the problem | Writing time, upfront | Months | Slow; needs steady output |
| Email and newsletters | You hold or can borrow an audience | Low per send | Days to weeks | List quality |
| Social and professional networks | Audience gathers there publicly | Time, optional ads | Weeks | Attention; algorithm shifts |
| Paid search and social ads | Intent is expressed or audience is targetable | Per click or impression | Days | Cost rises; needs tuning |
| Partnerships and integrations | Another product shares your users | Negotiation, build effort | Months | Dependency |
| Communities and events | Peers trust each other | Time, venue cost | Weeks to months | Needs real participation |
| Direct outreach | Few, high-value accounts | Seller time | Weeks | Low response |
| Referrals | Existing users are happy | Reward cost | Weeks | Reward erodes economics |
| Marketplaces and directories | Buyers browse them | Listing fee or share | Weeks | Competition on the page |
| Earned media and analyst relations | Newsworthy and credible | Effort | Unpredictable | Little control |

## Cost model per channel

- Acquisition cost = total channel spend (money plus loaded time) / new customers from the channel.
- Payback period = acquisition cost / (monthly margin per customer).
- Compare against lifetime value; acquisition cost under about one third of it is a common target. Formulas in `/pm:analytics`.
- Attribute fairly: mark which customers came from several touches and note the attribution rule used.

## Test design

1. Pick two or three channels that fit the segment and your capacity.
2. For each, write a hypothesis, a minimum spend or effort, a duration, and the decision rule (scale, iterate or stop) with thresholds.
3. Run in parallel with one change at a time; log results in one table.

| Channel | Hypothesis | Spend or effort | Duration | Result | Cost per customer | Decision |
|---|---|---|---|---|---|---|

4. Scale only channels that beat the target twice; stop those that miss with reasons recorded.

## Pitfalls

Judging by clicks instead of activated customers; too many channels at once; ignoring time cost; no baseline; measuring a channel before the message is tested.

## How you can tell it worked

- Each tested channel has a hypothesis, a threshold and a recorded decision.
- Acquisition cost includes time cost and states the attribution rule.
- No channel was scaled on a single good result.
