# Flow measures and probabilistic forecasting

Purpose: measure how work moves (work in progress, throughput, cycle time, age), set a service level expectation and answer "when will it be done" with a range and a confidence, not a date.
Use it when: a date is requested, the team reports velocity or story points as a forecast, or delivery feels slow and the cause is unknown.

A script computes everything below from a task export: `references/scripts.md` (`flow_metrics.py`). Sprint-level measures (velocity, ceremonies) are in `/pm:scrum`.

## The four flow measures

| Measure | Definition | Why it matters |
|---|---|---|
| Work in progress (WIP) | Items started and not finished | Too much WIP lengthens everything |
| Throughput | Items finished per unit of time (week) | The input to forecasting |
| Cycle time | Elapsed time from started to finished | How long one item takes |
| Work item age | Elapsed time of items started and not finished | The earliest warning of a slip |

Plus a **service level expectation (SLE)**: "items of this type finish within N days, X percent of the time". Default: N = the 85th percentile of cycle time. Measure how many finished items fell inside it (conformance).

Age is a leading indicator: an in-progress item older than the 85th percentile is already outside the expectation. Cycle time only tells you afterward. Where the start timestamp is missing, cycle time from created to finished overstates it; say so beside the number.

## Percentiles, not averages

Cycle times are skewed, so the average misleads. Report the 50th, 85th and 95th percentiles. Commit externally at the 85th, plan internally at the 50th, use the 95th as the tail-risk allowance.

## Monte Carlo forecast

To answer "when will N items be done":
1. Take the weekly count of finished items over the whole observed span, including weeks with zero (they are real observations; dropping them makes the forecast optimistic).
2. Repeat 10,000 times: draw a random week from the history, subtract its count from N, count weeks until N reaches zero.
3. Read the 50th, 70th, 85th and 95th percentile of weeks.

Rules:
- Refuse to forecast on fewer than 10 finished items or fewer than 4 observed weeks: thin history gives confident nonsense.
- Use a fixed random seed so the same data gives the same answer (audit trail).
- Answer as a range with a confidence: "85 percent likely within 10 weeks", never one date.
- Re-run weekly; a forecast is a living number. For a date-driven forecast ("by this date, how many items?") run the same method forward.
- Split items to a similar size first; wildly different sizes weaken the method (`/pm:definition`).

## Outcome measures above flow

Flow says whether delivery is smooth, not whether it is valuable. Pair it with: delivery outcomes (stability, lead time, failures and recovery), the four value views in `references/portfolio-kpis.md`, and a spread across satisfaction, performance, activity, communication and efficiency (a set made only of activity counts is the known anti-pattern). Where tools or agents increase individual output, check that team-level delivery rose too; they amplify the existing strengths and weaknesses of a team.

## Reading the numbers

| Pattern | Likely cause | First action |
|---|---|---|
| High WIP, low throughput | Starting too much | Limit WIP; finish before starting |
| Old items piling up | Blocked or unclear work | Swarm on the oldest; split or drop it |
| Wide gap between 50th and 95th percentile | Mixed sizes or hidden waits | Split; map the waiting stages |
| Throughput stable, dates still missed | Date promised at 50th percentile | Re-state at the 85th with assumptions |

## How you can tell it worked

- Every forecast is a range with a confidence level, produced from at least 10 finished items, with the seed and data window noted.
- Work item age is checked each week and the items older than the 85th percentile have a named response.
- The SLE and its conformance appear in the weekly report, and the date commitments quote the 85th percentile.
