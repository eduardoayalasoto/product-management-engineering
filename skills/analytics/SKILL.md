---
name: analytics
description: "Use when a product decision depends on data: analyzing an A/B test result, running cohort or retention analysis, writing or reviewing SQL from a business question, designing a metrics dashboard, specifying a metric, computing SaaS unit economics, designing an experiment, or investigating why a metric moved. Routes to focused methods with templates, formulas and checks, and enforces read-only querying, precise metric definitions and privacy-safe handling of user data."
---

# Analytics

Analytics turns a question into a decision someone can defend. The work is mostly in the question and the definition, then the query, then the interpretation. This skill is a router plus principles; each method lives in a reference file.

## Principles

1. **Define before you compute.** "Active user" means nothing until the event, window and denominator are written down (`references/metric-definitions.md`).
2. **Decision first.** Start from the decision the number informs and what result would change it.
3. **Compare, do not snapshot.** Ratios, rates and trends over time reveal more than totals.
4. **Statistical is not practical.** A significant lift can be too small to matter; a big lift on a tiny sample can be noise.
5. **Check the data before the result.** Missing values, duplicates, time zones and ratio mismatches break conclusions silently.
6. **Quantity needs quality.** Numbers say what; interviews and recordings say why.
7. **Label certainty.** Separate measured values, estimates and assumptions.

## Safety rules

- **Query read-only.** Use select statements against a replica or warehouse; never run writes, deletes or schema changes as part of analysis. Show a query to its owner before running it on a production system.
- **Privacy.** Use the minimum personal data needed; prefer aggregates and pseudonymous ids; do not paste personal or customer-identifying data into shared documents or prompts; follow the organization's retention and consent rules; suppress very small groups when reporting.
- **Reproducibility.** Save the query or script and its date range with the result.

## Which method, when

| Question | Start with |
|---|---|
| Did the test win, and do we ship? | `references/ab-test-analysis.md` |
| How should we design the experiment? | `references/experiment-design.md` |
| How does retention vary by group and over time? | `references/cohort-analysis.md`, `references/retention-diagnostics.md` |
| I have a business question, need a query | `references/sql-queries.md` |
| What should the dashboard show, and when to alert? | `references/metrics-dashboard.md` |
| How exactly is this metric defined, owned and thresholded? | `references/metric-definitions.md` |
| Are unit economics healthy? | `references/saas-metrics.md` |
| Why did this metric move? | `references/usage-data-investigation.md` |
| Which single metric shows value delivered? | North-star method in `/pm:go-to-market` |
| What do p-value, interval, power and MDE mean for my decision? | `references/experiment-statistics.md` |
| Which framework and indicators fit our stage, and how do I define adoption? | `references/metric-frameworks.md` |

## Typical flow

1. State the decision and the metric (definition, source, owner).
2. Check data quality and size.
3. Analyze (query, cohort, test).
4. Interpret with practical significance and caveats.
5. Recommend and name the next question or experiment.

## References

| File | Use it when |
|---|---|
| `references/ab-test-analysis.md` | Evaluating an experiment: validity, significance, guardrails, ship/extend/stop |
| `references/experiment-design.md` | Planning hypothesis, sample size, guardrails and stopping rules |
| `references/cohort-analysis.md` | Building retention tables, curves and feature-adoption comparisons |
| `references/retention-diagnostics.md` | Diagnosing why retention is low or changed |
| `references/sql-queries.md` | Turning a business question into a readable, safe query |
| `references/metrics-dashboard.md` | Designing metric layers, dashboard layout, cadence and alerts |
| `references/metric-definitions.md` | Writing a metric spec with source, owner and thresholds |
| `references/saas-metrics.md` | Computing recurring-revenue, retention and efficiency metrics |
| `references/usage-data-investigation.md` | Investigating a metric movement step by step |
| `references/product-instrumentation.md` | Instrumenting a released product: what to track, keeping it cookieless and private, reading the data back |
| `references/delivery-metrics.md` | Measuring team delivery and flow: velocity trend, throughput, cycle and lead time, defect escape |
| `references/experiment-statistics.md` | Explaining p-values, intervals, MDE and power; test types, stopping traps, ranking experiments, launch checklist and readout |
| `references/metric-frameworks.md` | Choosing a funnel, experience or north-star framework; indicators by stage; feature adoption; reading retention curves |
| `references/scripts.md` | Running the sample-size calculator or the retention, cohort and funnel tables |

## Related skills

`/pm:go-to-market` for the north-star method and growth work, `/pm:measure-operate` for post-launch measurement, `/pm:discovery` for the qualitative side, `/pm:risks` when data gaps threaten a plan, `/pm:records` to log decisions the analysis supports.

## How you can tell it worked

- Every number in the output has a written definition, a source and a date range.
- Queries ran read-only, and personal data was minimized or aggregated.
- The recommendation states practical significance, caveats and the next step.
