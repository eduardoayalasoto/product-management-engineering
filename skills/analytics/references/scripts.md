# Analytics scripts

Purpose: two small command-line helpers, one for sample size and one for retention, cohort and funnel tables. Plain Python 3.9 or later, standard library only, no network, read-only.
Use it when: you want a quick, reproducible number to check against your warehouse or product-analytics tool; save the command and input date range with the result.

| Script | Does | Typical call | Exit codes |
|---|---|---|---|
| `scripts/sample_size.py` | Per-variant and total sample for a two-rate test; days from traffic; shows the cost of halving the MDE | `python -I scripts/sample_size.py --baseline 0.12 --mde 0.02 --mde-type absolute --daily-traffic 4000` | 0, 2 bad input |
| `scripts/metrics_calc.py` | Day-N retention, cohort tables by week or month, and funnel conversion from an event CSV | `python -I scripts/metrics_calc.py cohort events.csv --grain month --max-age 6` | 0, 2 bad input |

Run `python -I <script> --help` for options; `--sample` runs each on built-in data.

## Input shapes

- **Retention and cohort:** columns `user_id,cohort_date,activity_date` (dates as YYYY-MM-DD); column names can be remapped. Use pseudonymous ids, never names or contact data (`/pm:legal-privacy`).
- **Funnel:** columns `user_id,stage`, one row per stage reached; give the stage order with `--stages`; `--strict` counts a user at a stage only if all earlier stages were reached.

## Definitions and limits

- Retention here is "active on exactly day N"; rolling or "within N days" retention is higher, so state which one you quote.
- Cohorts under five users are marked small; do not read their rates.
- Sample size uses the normal approximation for two proportions, one primary metric and a fixed horizon. Other designs (several variants, repeated looks, continuous metrics) need other methods.
- None of this checks data quality: look for duplicates, time zones and missing days first (`references/usage-data-investigation.md`).

Concepts: `references/experiment-statistics.md`, `references/metric-frameworks.md`, `references/cohort-analysis.md`.

## How you can tell it worked

- Each script runs with `--help` and `--sample` without errors.
- A quoted number carries its command, input file and date range.
- Small cohorts and the retention definition are stated beside any figure shared.
