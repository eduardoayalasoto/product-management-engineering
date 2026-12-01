---
name: measure-operate
description: "Use when defining how a product will prove it is useful after launch, or when planning handover. Covers the metric types (north-star, adoption, quality, business outcome, delivery) with source, owner, frequency and thresholds, the adoption plan, operations (ownership, support, incidents, data, changes, post-delivery support), the closure or transfer checklist and lessons learned."
---

# Measurement and operation

A product does not end at launch: that is when it starts proving whether it works. This is where definitions are most often missing.

## Metrics

| Type | Question | Examples |
|---|---|---|
| **North-star metric** (best signal that the product delivers value) | Which number, if it rises, shows users receive the promised value? | Decisions made with the product per week; reports no longer built by hand |
| **Adoption** | Who uses it and how often? | Active users per area; sessions per user; areas with no usage |
| **Quality** | Does it work when needed? | Availability; errors; load time; data freshness |
| **Business outcome** | Did something the organization cares about change? | Cost avoided; time saved; better decisions |
| **Delivery** | Are we delivering at the planned pace? | Milestones on time; dependencies on time; risks that materialized without prior registration |

Each metric carries a data source, an owner, a measurement frequency and thresholds for "good", "watch" and "bad". A metric without a threshold is not a criterion.

## Adoption plan

Before launch: who the first users are, how they are trained, what brings them back, how they report problems, and what signals that someone stopped using it. After launch: measure adoption by area and talk to the people who do not use it.

## Operation

| Topic | What is defined |
|---|---|
| Ownership | Who owns the product after delivery and who operates it |
| Support | Channel, hours, response time and escalation |
| Incidents | How they are detected, who decides, how they are communicated, how the team learns (blameless review) |
| Data | Expected freshness, what happens if a load fails, who notifies |
| Changes | How an improvement is requested and prioritized (`/pm:definition`) |
| Post-delivery support | What the period after delivery includes, until when, and what is transferred at closure |

## Closure or transfer

List what is handed over: current documentation, administrator access, registers (open risks, decisions, dependencies) and who receives them. What is not transferred is archived with a date.

## Lessons learned

When closing a milestone or the product, hold a retrospective on what worked and what did not. Lessons that apply to other products move into the skills or the profile instead of staying in meeting minutes.

## End of life

Retiring a product or feature is its own procedure: readiness, a stakeholder sequence, internal enablement, the customer message, data and access handling and sunset checks. A pre-launch risk exercise is in `/pm:risks`.

## References

| File | Use it when |
|---|---|
| `references/adoption-and-launch-metrics.md` | Defining the north-star, adoption funnel, launch-window metrics and guardrails before launch |
| `references/post-launch-review.md` | The review date after launch arrives, a milestone closes, or lessons must become durable change |
| `references/end-of-life.md` | A product, feature or integration is being sunset or a project closes and the product stops being operated |
| `references/uptime-monitoring.md` | Setting up outside monitoring, health checks, job heartbeats, alert routes and honest status reporting |
| `references/project-closure.md` | closing a project: checklist, outcome vs plan, handover, archive, lessons learned |
| `references/benefits-tracking.md` | tracking success metrics at 30, 60 and 90 days after launch against the charter targets |

## Related skills

`/pm:quality-launch` for the launch gate and release notes, `/pm:records` for registers handed over at closure, `/pm:cadence` for the retrospective ceremony.

## How you can tell it worked

- The product has a north-star metric with a threshold and an owner.
- An adoption plan exists before launch.
- A named owner of operations exists.
- A written definition states what post-delivery support includes and when it ends.
