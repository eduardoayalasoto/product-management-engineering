# Recurring-revenue business metrics

Formulas and reading guidance for subscription-style businesses: revenue, retention, unit economics and efficiency. Always state the period, the definition of "customer" and the data source.

Use it when: building the business layer of a dashboard, sizing growth, judging channel or plan economics, or preparing a financial-style product review.

## Revenue and growth

| Metric | Formula |
|---|---|
| Monthly recurring revenue (MRR) | Sum of normalized monthly subscription fees of active customers |
| Annual recurring revenue (ARR) | MRR x 12 |
| New MRR | MRR from customers new this month |
| Expansion MRR | Increase from existing customers (upgrades, extra seats, usage) |
| Contraction MRR | Decrease from existing customers |
| Churned MRR | MRR lost from cancelled customers |
| Net new MRR | New + expansion - contraction - churned |
| MRR growth rate | (MRR now - MRR previous) / MRR previous |

## Retention

| Metric | Formula |
|---|---|
| Logo churn rate | Customers lost in period / customers at start |
| Gross revenue retention | (Start MRR - contraction - churned) / start MRR (cannot exceed 100%) |
| Net revenue retention | (Start MRR + expansion - contraction - churned) / start MRR (above 100% means existing customers grow) |
| Customer lifetime (simple) | 1 / churn rate per period |

Measure on a fixed cohort of customers that existed at the start, so new customers do not contaminate it.

## Unit economics

| Metric | Formula |
|---|---|
| Average revenue per account (ARPA) | MRR / active customers |
| Gross margin | (Revenue - cost of delivering the service) / revenue |
| Customer acquisition cost (CAC) | Sales and marketing spend in period (loaded, including salaries) / new customers in period |
| Lifetime value (LTV), simple | ARPA x gross margin / churn rate per period |
| LTV to CAC ratio | LTV / CAC; around 3 or higher is a common target, treat it as a heuristic |
| CAC payback (months) | CAC / (ARPA x gross margin) |

LTV with a very low churn rate explodes; cap the horizon (for example 3-5 years) and show the sensitivity.

## Efficiency

| Metric | Formula |
|---|---|
| Burn multiple | Net cash burned / net new ARR |
| Magic number | Change in quarterly revenue x 4 / prior-quarter sales and marketing spend |
| Quick ratio | (New + expansion MRR) / (contraction + churned MRR); above 4 is often read as healthy growth |
| Rule of 40 | Revenue growth % + profit margin % |
| Sales efficiency | Net new ARR / sales and marketing spend |

## Product-linked ratios

Activation rate, trial-to-paid conversion, seats activated / seats purchased, feature adoption among paying accounts, support cost per account.

## Reading guidance

- Segment before averaging: by plan, size, channel and cohort. Averages hide the good and bad segments.
- Watch lag: churn shows months after the cause; track leading indicators (usage drop, unresolved tickets).
- Use consistent calendar and treat annual plans by normalizing to monthly.
- Never present a ratio without its numerator, denominator and period.
- Thresholds quoted here are heuristics; set yours from your own history and context.

## Output

A metric table with value, previous period, change, definition link (`references/metric-definitions.md`) and a note on data quality.

## How you can tell it worked

- Every figure lists numerator, denominator, period and source.
- Retention is measured on a starting cohort, and LTV shows its horizon and sensitivity.
- Results are segmented, and heuristics are labeled as such.
