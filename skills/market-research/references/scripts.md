# Market research scripts

Purpose: command-line helpers for scoring alternatives, listing citations and sizing rough user groups. Plain Python 3.9 or later, standard library only, no network, nothing written to disk.
Use it when: you want a repeatable first pass that you then check against the evidence; none of these replaces reading the source.

Run each with `python -I <script> --help`; each has a built-in `--sample`.

| Script | Does | Typical call | Exit codes |
|---|---|---|---|
| `scripts/weighted_matrix.py` | Weighted score per name from a CSV of dimension scores; bands per cell; flags scorer disagreement above two points; lead and gap against your own row | `python -I scripts/weighted_matrix.py scores.csv --weights "ux=20,features=25,pricing=15" --self "Our product"` | 0, 2 bad input |
| `scripts/extract_citations.py` | Lists identifiers, web addresses, author-year mentions and numbered entries, merged and typed; leaves unknown fields empty | `python -I scripts/extract_citations.py paper.txt --json` | 0, 2 unreadable |
| `scripts/segment_users.py` | Rough archetypes (power, business, casual, mobile-first) from a JSON list of users, with sizes, top pain points and confidence | `python -I scripts/segment_users.py users.json` | 0, 2 bad input |

## Input shapes

- **Scores CSV:** first column the name; remaining numeric columns are dimensions (1 to the maximum, default 10); optional `scorer` column for several people scoring the same row. Weights are percentages and are rescaled.
- **Users JSON:** a list; fields used are `usage_frequency`, `features_used`, `primary_device`, `usage_context`, `tech_proficiency`, `pain_points`. Remove names and contact details before saving the file (`/pm:legal-privacy`).
- **Text for citations:** plain text of the document.

## Limits

- The matrix only multiplies the numbers you give it; weights and bands are conventions to agree first, and the scoring rules live in `references/competitive-teardown.md`.
- Citation patterns miss unusual styles and can match capitalised words by accident; check the list, then follow `references/research-summaries.md`.
- The archetype rules are crude. A persona needs at least two data sources and a validity check (`references/research-plan.md`).

## How you can tell it worked

- Each script runs with `--help` and `--sample` without errors.
- Results used in a deliverable name the input file and its date.
- Scores, citations and groups were checked against the underlying evidence before use.
