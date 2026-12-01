# Business case, return and cost calculations

Purpose: the calculations behind a business case and a benefits review: return on investment, net present value, payback, risk-adjusted value, cost variance and forecast, and what to show a sponsor.
Use it when: a project needs approval, an investment must be compared with another, or benefits are checked after delivery.

All amounts are in one currency and one price basis; state the discount rate and the horizon next to every result.

## Business case contents

1. Problem or opportunity and the cost of not acting.
2. Options considered, including "do nothing", with the reason each was kept or dropped.
3. Costs by category (people, licences, infrastructure, external services, training, run cost after delivery) with contingency (`references/risk-quantification.md`).
4. Benefits, quantified where possible (revenue, savings, avoided loss, time saved) and described where not (satisfaction, capability); each with an owner who will measure it and a measurement date.
5. Return metrics (below), risks and assumptions, recommendation, decision needed and by when.

Separate cash benefits from soft ones in the totals; report them in separate lines.

## Formulas

- Return on investment: ROI = (total benefit - total cost) / total cost x 100.
- Net present value: NPV = sum over periods t of (benefit_t - cost_t) / (1 + r)^t, where r is the discount rate and t counts periods from zero.
- Payback period: the time until cumulative net benefit turns positive (interpolate between periods).
- Internal rate of return: the rate r that makes NPV zero (find it by iteration).
- Benefit-cost ratio = present value of benefits / present value of costs; above 1 pays back.
- Risk-adjusted budget = base budget x (1 + risk premium), premium = portfolio risk score x tolerance factor.
- Risk-adjusted NPV = NPV x (1 - risk score x penalty rate); penalty per score point 0.8 percent conservative, 0.5 moderate, 0.2 aggressive.
- Expected value of a risk event: probability x impact; the sum is the contingency to carry.

Worked example (currency units): cost 100 at time zero, benefits 40 in each of years 1 to 3, discount rate 10 percent. NPV = -100 + 40/1.1 + 40/1.21 + 40/1.331 = -0.5; ROI = (120 - 100)/100 = 20 percent without discounting. The project is break-even once discounted: say so, and look at whether benefits continue after year 3.

## Tracking cost during the project

- Budget at completion (BAC), planned value (PV), earned value (EV, budgeted value of accepted work), actual cost (AC).
- Cost variance = EV - AC; schedule variance = EV - PV; CPI = EV / AC; SPI = EV / PV.
- Estimate at completion = BAC / CPI (if the current efficiency continues); estimate to complete = EAC - AC; variance at completion = BAC - EAC.
- Cost tolerance for health scoring: 5 percent over green, 5 to 15 amber, over 15 red (`references/health-review.md`).
- Forecasts are updated at each review; the baseline changes only through change control (`references/charter-and-scope-baseline.md`).

## Benefits review after closure

1. At the date the case promised, measure each benefit with its owner and method.
2. Compare to the case: achieved, partly, not achieved; give the cause before the effect.
3. Feed the result into the next estimate: if benefits are routinely over-claimed, discount them by your observed realization rate.
4. Report the share of projects meeting projections within 12 months (`references/portfolio-kpis.md`).

## Presenting to a sponsor

One page: the decision asked, the options with cost, benefit and risk, the recommendation and why, what happens if no decision is made by the date. Put assumptions with the largest effect on the result next to the number, and show a low and a high case instead of one figure. Report format: `references/status-and-executive-reporting.md`; stakeholder voice rules: `/pm:stakeholders`. Budget structure: `/pm:budget`.

## How you can tell it worked

- Each result states discount rate, horizon and the currency basis, and a do-nothing option is present.
- Every benefit has an owner, a measure and a review date.
- Cost variance and the forecast at completion appear in each review, computed from accepted work.
