# Capacity and resource planning

Purpose: compute usable capacity, compare it with required effort, find gaps and over-allocation, and test what-if staffing changes.
Use it when: the plan assumes people are free, someone looks overloaded, or a project needs to know whether to add or move people.

A script does the arithmetic: `references/scripts.md` (`capacity_plan.py`). Iteration-level capacity (planning with carry-over and leave) is in `/pm:cadence`; capacity as a registered assumption: `/pm:capacity-changes`.

## Effective capacity

Effective hours per week = scheduled hours x (1 - overhead). Default overhead shares, to be replaced by your measured ones:

| Overhead | Share |
|---|---|
| Meetings | 15% |
| Learning and development | 5% |
| Administration | 10% |
| Context switching between projects | 5% |
| Time off and sickness | 12% |

That leaves about 53 percent of scheduled time for project work, which is why a plan built on 40 hours a person is optimistic. Free capacity = effective hours x (1 - current utilization).

## Utilization bands

| Utilization | Band | Action |
|---|---|---|
| Under 60% | Under-used | Candidate for other work or a skill fit elsewhere |
| 60 to 85% | Target | Sustainable; keep 70 to 85 percent as the aim |
| 85 to 95% | Over-used | Watch quality and risk; relieve within weeks |
| Over 95% | Critical | Reallocate now; single points of failure live here |

Flag any team above 90 percent or below 60 percent for a reallocation conversation in the weekly health review (`references/health-review.md`).

## Required effort and gap

1. Estimate effort per work package (`references/schedule-and-critical-path.md`).
2. Multiply by complexity: simple 1.0, moderate 1.2, complex 1.5, very complex 2.0.
3. Required hours per week = adjusted hours / duration in weeks.
4. Gap = required hours per week - allocated hours per week. A positive gap is unfunded work.
5. Match skills: a person is a candidate when they have at least a working level in the needed skills (for example 0.6 or more on a 0 to 1 scale); rank candidates by skill match, then free hours. Role efficiency can scale a person's effective hours (for example a senior at 1.2, a junior at 0.7), but measure it before using it.

## What-if scenarios

Test: add a person, remove a person (leave, departure), move a person between projects, delay a start, cut scope. For each report free hours against open gaps and the cost change. A scenario "covers the gap" only when free hours of suitable people meet the required hours, not when headcount looks sufficient.

## Cost view

Cost of a work package = hours x rate by role. Use rates only for budgeting (`/pm:budget`), never to rank people.

## Common findings and responses

| Finding | Response |
|---|---|
| One person critical on several projects | Redistribute; cross-train; reduce the number of parallel projects |
| Gap on the critical path | Move capacity there first, or cut scope (`references/schedule-and-critical-path.md`) |
| Under-used people with the wrong skills | Training plan or hiring decision, shown at the quarterly review |
| Many projects urgent at once | A portfolio capacity problem: stop or delay something (`references/prioritization-models.md`) |

## How you can tell it worked

- Capacity in the plan uses effective hours (after overhead), and the overhead shares are written down.
- Every project shows required versus allocated hours per week, and each positive gap has an owner and a decision.
- No one stays above 95 percent utilization for two consecutive reviews without a recorded decision.
