# Discovery scripts

Purpose: small command-line helpers for the discovery routines in this skill. Each is plain Python 3.9 or later, standard library only, no network, and writes nothing to disk.
Use it when: you want a quick, repeatable first pass; the output supports your judgment and never replaces reading the evidence.

Run each with `python -I <script> --help`. Every script has a built-in sample so you can see the output shape first.

| Script | Does | Typical call | Exit codes |
|---|---|---|---|
| `scripts/interview_analyzer.py` | Tags transcripts for pain, delight, asks, jobs, numbers, rivals; reports themes raised by 3 or more participants | `python -I scripts/interview_analyzer.py p1.txt p2.txt p3.txt --competitors "name a,name b"` | 0 |
| `scripts/assumption_mapper.py` | Ranks assumptions by risk x (1 - certainty), names the quadrant and suggests a test type | `python -I scripts/assumption_mapper.py assumptions.csv --top 10` | 0, 2 bad input |
| `scripts/ost_lint.py` | Checks an opportunity tree kept as JSON against five structure rules | `python -I scripts/ost_lint.py tree.json` | 0 clean, 2 violations, 3 unreadable |
| `scripts/discovery_cadence.py` | Scores the weekly conversation habit from a JSON log | `python -I scripts/discovery_cadence.py log.json --as-of 2026-06-02` | 0, 2 unreadable, 5 too few interviews |

## Input shapes

- **Assumptions CSV:** columns `assumption,category,risk,certainty`; risk and certainty between 0 and 1; categories desirability, viability, feasibility, usability (others get a generic test).
- **Tree JSON:** `outcome` with `statement` and `metric`; `opportunities` with `statement`, optional `target`, `children` and `solutions`; each solution has `statement` and `tests` (a list of `assumption` and `type`); `solutions` at the top level are orphans.
- **Cadence log JSON:** `outcome`, `interviews` (date, participant, outcome_linked, assumptions_tested) and `assumption_tests` (date, assumption, result of validated, invalidated or inconclusive).

## Limits to remember

- The interview tagger matches words, not meaning; it misses irony and context. Check every flagged line.
- Priority scores are only as good as the risk and certainty you assign; assign them as a group, independently first (group scoring rule in `/pm:definition`).
- The cadence score measures habit, not insight quality. A healthy score with no changed decisions means the conversations are not feeding the tree.
- Do not paste personal data into shared files; use participant ids and follow the project's consent rules (`/pm:legal-privacy`).

Method behind each tool: `references/interview-analysis.md`, `references/assumptions.md`, `references/opportunity-solution-tree.md`, `references/discovery-sprint-and-cadence.md`.

## How you can tell it worked

- Each script runs with `python -I <script> --help` and on its `--sample` without errors.
- Outputs you keep in a record cite the input file and its date.
- A flagged finding was checked against the source text before it entered a decision.
