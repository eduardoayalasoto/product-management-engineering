# Flow: analyze-data (queries, cohorts, experiment results)

Purpose: answer product questions with data: write queries from plain language, analyze retention by cohort, and decide whether an experiment should ship, extend or stop.
Use it when: you hold usage data or experiment results, or must ask an analyst a precise question.

All three modes run through `/pm:analytics`; follow-on decisions go to `/pm:definition` and `/pm:records`.

## Mode A: write a query

1. Parse the question: metrics, dimensions, filters, time range and granularity, grouping and order, output shape (raw, aggregated, ranked).
2. Determine the schema from an uploaded diagram, table definitions or a description. If none exists, ask for the database type, infer a reasonable schema, and have the user confirm it. If a term is ambiguous ("active users"), ask for a precise definition.
3. Write the query in the right dialect: readable first (common table expressions over nested subqueries), commented, with edge cases handled (nulls, time zones, duplicates).
4. Present: what it does, dialect, tables used; the query; what it returns (columns, rows, shape); assumptions (schema and business logic); notes (performance on large data, edge cases). Offer modification, a companion query, a dashboard, a cohort version, or other dialects. PMs share queries with analysts, so comments must explain intent.

## Mode B: cohort analysis

1. Two paths: with a user-level file (user, signup date, activity date, event type) or without data (then design the framework, the queries and a template).
2. Define: what makes a cohort (signup period, channel, plan, first feature), the retention event (a meaningful action, not just a login), granularity (daily, weekly, monthly), range.
3. Analyze: build cohort tables, compute retention per cohort per period, draw curves, find improving or declining cohorts, seasonal effects and anomalies, compare feature adoption.
4. Report: cohort definition, event, granularity; retention table (cohort, size, week 1 to week 12); key findings with data; best and worst cohort and the trend; benchmarks (your rate, reference, gap); recommendations; follow-up queries. Save the report and the table; keep the script so the analysis can be re-run.
5. Cautions: early cohorts can differ because of founder bias; calendar effects can look like trends. Offer: another dimension, alerts on retention thresholds, experiments for the weakest cohort.

## Mode C: experiment analysis

1. Accept summary statistics, raw event data, a platform screenshot or a description.
2. **Validate the design first:** sample size sufficient (power analysis)? ran long enough to cover weekly cycles (at least one or two business cycles)? randomization clean (check for sample ratio mismatch)? external factors during the period? Flag flaws, because results from a flawed test mislead.
3. Analyze: significance (p-value, confidence interval), effect size (absolute and relative), practical significance (does it matter to the business), segment effects if data allows.
4. Report: test name, date, duration, total sample; results table (variant, sample, metric, rate, 95% interval); relative lift with interval, p-value, significance verdict, minimum detectable effect; sample size check (required versus actual per variant, verdict: sufficiently powered, underpowered, overpowered); **decision: ship, extend or stop** with reasoning that weighs statistical and practical significance; business impact if shipped to everyone (expected change, revenue if applicable, confidence, best and worst case from intervals); caveats (validity, segment differences, novelty effects); follow-up (next test, post-launch monitoring for 2 to 4 weeks).
5. Rules: significance is not importance (a tiny lift can be significant with enough data); an underpowered test usually means extend, not "no effect"; check sample ratio mismatch before trusting anything.

## How you can tell it worked

- Every query states its dialect and assumptions, and ambiguous terms were defined with the user.
- Cohort and experiment reports name the event, sample sizes and limits, and keep the script or query for re-running.
- An experiment verdict is ship, extend or stop with both statistical and practical reasoning, and design flaws are listed before results.
