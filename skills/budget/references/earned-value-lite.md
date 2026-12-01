# Earned value, lite

Purpose: answer "is the money spent in line with the work finished?" Spending 50% means little if 30% of the scope is done.

Use it when: the project has a plan with milestones or story points, and the update needs one view of cost and schedule together.

## Definitions

| Term | Meaning | How to get it |
|---|---|---|
| Budget at completion (BAC) | Total approved budget | Register |
| Planned value (PV) | Budget of the work that should be done by today | BAC x planned % complete by today |
| Earned value (EV) | Budget of the work actually done | BAC x actual % complete |
| Actual cost (AC) | Money actually spent | Register, Spent column |

Percent complete must come from something checkable: milestones accepted, stories done, or points completed over total points. Never from effort felt.

## Indices

| Index | Formula | Reading |
|---|---|---|
| Schedule performance (SPI) | EV / PV | Above 1: ahead; below 1: behind |
| Cost performance (CPI) | EV / AC | Above 1: under cost; below 1: over cost |
| Schedule variance | EV - PV | Negative: behind |
| Cost variance | EV - AC | Negative: over cost |
| Estimate at completion (EAC) | BAC / CPI | Projected final cost if the trend continues |
| Variance at completion | BAC - EAC | Negative: expected overrun |

## Worked example

Budget 50,000 over 8 weeks. At week 4, the plan says 50% done, 45% is actually done, and 25,000 is spent.
PV = 25,000. EV = 22,500. AC = 25,000. SPI = 0.90. CPI = 0.90. EAC = 55,556, an expected overrun of about 5,556.

## Reading the pair

| SPI | CPI | Meaning | Typical action |
|---|---|---|---|
| >= 1 | >= 1 | On track | Continue |
| < 1 | >= 1 | Slow but cheap | Check capacity, blockers |
| >= 1 | < 1 | Fast but costly | Check rework, rates |
| < 1 | < 1 | Late and costly | Escalate with options |

Defaults: 0.95-1.05 green, 0.85-0.95 amber, below 0.85 red.

## Cautions

- Early in the project the indices swing; read them from about 20% complete.
- Count work as done only when it meets the "Done when" criterion (`/pm:definition`).
- If the budget includes fixed costs paid up front, compare AC with a plan that also shows them up front.

## How you can tell it worked

- PV, EV and AC come from stated sources and the date is written.
- SPI and CPI are shown together with EAC.
- Percent complete is based on accepted work, not opinion.
- An index outside the green range has a recorded reaction.
