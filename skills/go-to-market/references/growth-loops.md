# Growth loops and growth strategy

Design growth loops (flywheels) that compound acquisition through the product itself, then combine them with go-to-market motions into a 90-day growth plan.

Use it when: designing growth mechanisms, building referral or viral traction, reducing reliance on paid acquisition, analyzing a competitor's growth, or restarting stalled growth.

## Five loop types

| Loop | Mechanism | Illustration | Strength | Challenge |
|---|---|---|---|---|
| Viral | Users create content in the product, share it outside, new users discover it and sign up | A design file or recorded video shared by link | Exponential if output is inherently shareable | Needs shareable output and a reason to share |
| Usage | User creates, shares the creation, others consume and become engaged users | Public notes, articles or templates | Growth tied to usage and network effects | Creation friction must be very low |
| Collaboration | User creates, invites colleagues to co-create, colleagues see value | Shared documents, team projects, channels | Deep penetration inside organizations; high retention | Fits team products best |
| User-generated | User discovers others' content, creates similar content, shares, others discover | Short-video or pin-board style feeds | Content flywheel and network effects | Needs critical mass of quality content |
| Referral | User refers, referred user joins, referrer is rewarded, shares more | Signup credits, ride credits | Directly pays for acquisition; return is easy to measure | Reward must not erode unit economics |

## Procedure

1. **Define product value.** The primary user action, value created per action, network effects present, friction points.
2. **Evaluate loop fit.** Product type (collaborative, content, utility), user sharing habits, existing network effects, current user base and engagement. Rank all five.
3. **Design the mechanics.** Trigger that starts sharing or inviting; incentive (intrinsic or extrinsic); ease of sharing; invite-to-activation conversion; repetitions per user.
4. **Estimate the loop coefficient.** Measure or estimate: invites or shares per user per cycle, conversion of invites to new users, net new users per cycle, time per cycle. Coefficient = invites per user x conversion; above 1 compounds on its own. Use observed values where possible and label estimates as assumptions.
5. **Build the first test.** Start with the loop most natural to the product. State which step could break, what to measure, and how the result changes the next iteration.

## Growth strategy workflow

1. Understand context: product and users; user count, growth rate, channels; what works and what does not; how revenue relates to user growth; team and budget.
2. Evaluate loops (above) and motions (`references/gtm-motions.md`): for each, fit, expected acquisition cost, time to results, tools.
3. Produce the strategy:

```
## Growth strategy: [product]
Current state: [users, growth rate, channels]   Goal: [target]
### Recommended loops   Loop | Mechanism | Fit | Impact | Effort | Priority
### Primary loop        How it works | Requirements | Key metrics | Implementation plan
### Secondary loop      same format
### Motion mix          Motion | Investment | Expected return | Timeline | Tools
### Experiments         # | Experiment | Tests what | Effort | Expected learning
### Metrics             North star; loop health; acquisition cost by channel; payback target
### 90-day plan         Month 1 experiments; month 2 scale what works, cut the rest; month 3 optimize and systematize
```

## Rules of thumb

- Loops compound; tactics do not. Prioritize loops over one-off campaigns.
- Master one loop before adding another; layer them once at scale.
- Viral loops compound fastest but take time to build; collaboration loops give the strongest retention and lifetime value.
- Not every loop fits every product; a niche business-analytics tool will not go viral on a consumer video feed.
- Acquisition cost should stay under about one third of lifetime value; flag projections that exceed it.
- Budget follows learning: small experiments first, then scale. Review loop health weekly while optimizing.
- Offer follow-ups: a launch campaign, content for inbound, loop-health metrics (`/pm:analytics`), a referral program design.

## How you can tell it worked

- The chosen loop states who acts, what the action produces and how that brings the next user.
- The coefficient is computed from stated inputs, with measured and assumed values labeled.
- The first test measures the step most likely to break and has a decision attached.
