# Scrum scripts

Purpose: how to run the four bundled Python scripts, what input each needs, what they output and what they cannot tell you.
Use it when: you want numbers behind a planning, a forecast, a health review or a retro. All scripts are standard-library Python 3.9 or later, work offline and take JSON.

Run them with isolated mode, for example `python -I scripts/velocity_analyzer.py scripts/sample_sprint_data.json`. Each supports `--help`. Samples: `scripts/sample_sprint_data.json` (six sprints, five retros) and `scripts/sample_epic.json`.

## Input

One JSON file with `sprints` and `retrospectives`; build it from the sprint register and impediment register (`references/scrum-vs-this-plugin.md`).

```json
{
  "team_info": {"size": 5},
  "sprints": [
    {"sprint_number": 1, "planned_points": 23, "completed_points": 18,
     "added_points": 3, "removed_points": 2, "carry_over_points": 5,
     "stories": [{"points": 5, "status": "done", "blocked_days": 0}],
     "blockers": [{"resolution_days": 2}],
     "ceremonies": {"daily": {"attendance_rate": 0.92, "engagement_score": 0.85}}}
  ],
  "retrospectives": [
    {"sprint_number": 1, "attendees": 5, "went_well": ["..."], "to_improve": ["..."],
     "action_items": [{"description": "...", "owner": "role", "priority": "high",
                       "status": "done", "completed_sprint": 2}]}
  ]
}
```

Use roles, not people's names, in owners. Export from your tracker and map fields; a script never calls a tracker.

## velocity_analyzer.py

Rolling averages (3 and 5), volatility (coefficient of variation), six-sprint trend, outliers beyond two standard deviations, commitment accuracy, and a Monte Carlo forecast.

Options: `--format text|json`, `--sprints-ahead 6`, `--target 110` (probability of reaching a total), `--method normal|bootstrap`, `--iterations 10000`, `--seed 7` (fixed so runs repeat).
Needs 3 or more sprints; six or more for credible bands. Read bands as "X percent confident of at least N points". Method and caveats: `references/velocity-forecasting.md`.

## sprint_health_scorer.py

Six weighted dimensions to a 0 to 100 score, a grade, a per-sprint trend and an intervention order. Needs 2 or more sprints with the fields for each dimension; those it cannot score are listed and the weights renormalize. Definitions: `references/sprint-health-and-metrics.md`.

## retro_analyzer.py

Action-item completion (overall, by priority, by owner, sprints to finish), recurring themes, persistent themes, a keyword sentiment balance, a maturity stage and advice on how many new actions to take (at most three when completion is under 60 percent). Needs 3 or more retros for trends and maturity; with fewer it gives counts and themes. Keyword themes and sentiment are crude: use them to open a conversation. Context: `references/events-review-retrospective.md`, `references/team-dynamics.md`.

## story_generator.py

Drafts stories from an epic file (`--sample` prints one): a Given-When-Then criterion plus extras scaled to size, a points guess, a priority guess and an INVEST check; enablers for technical requirements. With `--capacity N` it loads a sprint: committed up to 85 percent of capacity, stretch up to 100 percent, items above 8 points marked "split first". These are drafts: rewrite each story and let the team size it. Patterns: `references/user-story-patterns.md`, `references/product-owner-craft.md`.

## Limits

- Small samples give wide, unstable results; the scripts say so but do not prevent a run.
- Metrics do not capture context: team changes, holidays, dependencies. Read them with your notes.
- Never publish a score or a forecast without the data behind it, and never use any number to rank people or teams.
- Output is a draft for the team to discuss; the product owner or scrum master decides what goes in a report.

## How you can tell it worked

- Each script runs with `python -I <script> --help` and with its sample file without errors.
- A forecast or score shared with others names the input file, the number of sprints used and any dimension not scored.
- Fewer sprints than the minimum produced a clear error message rather than a number.
- The input file was built from the registers and contains roles, not names.
