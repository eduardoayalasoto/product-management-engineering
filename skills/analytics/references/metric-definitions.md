# Metric definitions

A metric spec that removes ambiguity: one definition, one source, one owner, explicit thresholds. A metric without a threshold is not a criterion.

Use it when: adding a metric to a dashboard, resolving disagreement about a number, handing metrics to another team, or before writing a query.

## Spec template

| Field | Content |
|---|---|
| Name | Plain name, unique across the catalog |
| Question it answers | The decision it informs |
| Definition | Exact: numerator, denominator, time window, unit |
| Inclusions and exclusions | Test accounts, internal users, bots, refunds, trial users |
| Event or table source | System of record, table or event names, the field logic |
| Grain | One row per what (user, account, day) |
| Time zone and calendar | Which, and how weeks and months are cut |
| Refresh and latency | How often it updates; when a period is final |
| Owner | A role accountable for the definition and quality |
| Thresholds | Good, watch, bad values; direction (higher is better or lower) |
| Alert rule | Condition, recipient, response time |
| Related metrics | Inputs, guardrails, counter-metrics |
| Known limits | Biases, blind spots, data gaps |
| Version and change log | Date, change, reason, who approved |

## Writing the definition

- Write it as a calculation anyone could reproduce: "users with at least one [event] in the last 7 days / users with an account created at least 7 days ago".
- Name the identity used (user, account, device) and how merges are handled.
- State what counts as active, qualified or churned in event terms, not adjectives.
- Include the date range semantics: inclusive or exclusive, rolling or calendar.

## Thresholds

Base them on history and the decision they drive: good (no action), watch (investigate), bad (act). Write the reasoning. Review them when the product or segment changes.

## Quality checks

- Two analysts compute the same number from the spec alone.
- The spec lists the query or a link to it, kept read-only.
- Changes to a definition create a new version and note the break in the series.
- The metric is behavior-changing: someone knows what they would do if it moved (`references/metrics-dashboard.md`).

## Catalog table

| Metric | Owner | Source | Good | Watch | Bad | Version |
|---|---|---|---|---|---|---|

## Privacy

Define metrics on aggregates or pseudonymous ids; record which fields are personal data and who may access them.

## How you can tell it worked

- Two people compute the same value from the spec alone.
- Each metric has an owner, a source and good, watch and bad thresholds.
- Definition changes are versioned with the date and reason.
