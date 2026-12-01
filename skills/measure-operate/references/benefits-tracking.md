# Benefits tracking

Purpose: after launch, check at fixed dates whether the success criteria of the charter are being met, and act when they are not.

Use it when: a project closes, a launch has targets such as adoption or quality, or a post-launch review date is coming.

## Setup (before closure)

Copy each success criterion from the charter (project charter in `/pm:definition`) into the table below. Confirm the data source exists and who can pull it.

| ID | Metric | Baseline | Target | Measure (how, from where) | Owner | 30 days | 60 days | 90 days | Status |
|---|---|---|---|---|---|---|---|---|---|
| BT-001 | Example: share of active users who use the new feature | 0% | 80% at day 90 | Usage events, weekly export | Product owner | | | | Open |

Status values: Open, On target, At risk, Missed, Met.

## Review dates

| Review | Date | Question |
|---|---|---|
| Day 30 | launch + 30 | Is the trend pointing at the target? Any quality issue? |
| Day 60 | launch + 60 | Are gaps closing? Do actions work? |
| Day 90 | launch + 90 | Is the target met? Decide: keep, improve or stop |

Set interim targets (for example 40%, 65%, 80%) so day 30 is judged against something. Record the date each measure was taken and its source.

## Reading results

| Result | Level | Reaction |
|---|---|---|
| At or above interim target | On target | Continue; note what worked |
| Within 10% of target | At risk | Owner proposes an action with a date |
| More than 10% below, or falling | Missed | Run the steps below |

## If a target is missed

1. Check the measure first: definition, data quality, period.
2. Find the cause: talk to people who do not use it, check funnel steps, check quality and support tickets (`references/adoption-and-launch-metrics.md`).
3. List options: fix the product, improve training or communication, change the target (with approval), accept and stop.
4. Open an improvement item through the normal intake (`/pm:definition`, `/pm:capacity-changes`) and give it an owner and a date.
5. Report the miss with cause first (executive report in `/pm:stakeholders`). Log decisions in `/pm:records`.
6. Re-measure at the next review.

## Close the tracking

At day 90 (or the last review), write the final reading per metric, the decision taken and who owns ongoing monitoring. Ongoing metrics move to operations (`/pm:measure-operate`); lessons go to the lessons-learned table (`references/project-closure.md`).

## How you can tell it worked

- Every charter criterion has a tracking row with baseline, target, owner and three dates.
- Each review has a dated reading and a status.
- Every missed target has a cause, an action and an owner.
- A final decision per metric exists at day 90.
