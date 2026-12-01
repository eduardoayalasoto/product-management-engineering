# Scripts for project management

Purpose: what each bundled script does, its input, its exit codes and how to run it.
Use it when: you want a number computed the same way every time (health score, risk exposure, capacity gap, flow measures, loop gate) instead of by hand.

All scripts are standard-library Python 3.9 or later, read one JSON file, write nothing to disk, use no network and print results to the screen. Each has `--help` and `--sample`, which prints a valid input. Run them isolated, from the skill folder:

```
python -I scripts/<name>.py --help
python -I scripts/<name>.py --sample > input.json
python -I scripts/<name>.py input.json
```

Each header says: adapted from an MIT-licensed project; see the repository `NOTICE.md`.

| Script | Does | Input keys | Exit codes | Method reference |
|---|---|---|---|---|
| `scripts/project_health.py` | Scores timeline, budget, scope, quality and risk (weights 25, 25, 20, 20, 10), derives green, amber or red, intervention level, and flags projects reported greener than derived | `projects[]`: dates, budget, features, defects, coverage, `risk_score`, `reported_rag` | 0 fine, 1 a red or watermelon project, 2 unreadable input | `references/health-review.md` |
| `scripts/risk_analysis.py` | Weighted score, level, response band, expected monetary value, correlated portfolio exposure, three-point values and seeded schedule percentiles; reports open risks without owner or mitigation | `risks[]`, `correlations[]`, `schedule_tasks[]` | 0 fine, 1 a missing owner or mitigation or a score above 18, 2 unreadable input | `references/risk-quantification.md` |
| `scripts/capacity_plan.py` | Effective hours after overhead, utilization bands, required hours against allocation, candidates by skill, what-if scenarios | `people[]`, `work[]`, `scenarios[]`, optional `overhead` | 0 fine, 1 someone critical or a positive gap, 2 unreadable input | `references/capacity-and-resources.md` |
| `scripts/flow_metrics.py` | Work in progress, throughput, cycle time 50th, 85th, 95th percentile, item age with alerts, SLE conformance, seeded Monte Carlo forecast with `--forecast N` | list of tasks with `created`, `started`, `resolved`, `status` | 0 fine, 2 unreadable input, 3 forecast refused for thin history | `references/flow-forecasting.md` |
| `scripts/loop_gate.py` | Checks a loop plan against gates G1 to G6 in plan or close mode | `goal`, `budgets`, `tasks[]` | 0 pass, 2 plan violations, 3 unreadable input, 4 close refused | `references/agentic-delivery-governance.md` |

## Notes on use

- Dates are `YYYY-MM-DD`. `project_health.py` takes `--as-of` for repeatable results; `flow_metrics.py` uses the newest date in the data, never the clock; simulations use a fixed seed (`--seed`).
- The scripts compute; they do not decide. A red or a gate refusal opens a conversation with the accountable role (`references/raci-and-contact-matrix.md`).
- The score the risk script prints is a weighted analysis score; the register in `/pm:risks` keeps its own unweighted P x I score. Do not mix them in one column.
- Input quality bounds output quality: if fields are blank or invented, say so beside the result.

## How you can tell it worked

- `python -I scripts/<name>.py --help` prints usage for each script and `--sample` prints JSON that the script accepts.
- Running a script twice on the same file (same `--as-of` and `--seed`) prints the same result.
- A report that quotes a script number names the script, the input file and the date.
