# Scripts

Six small checkers and generators for the work system. All are standard-library Python 3.9 or later, work offline, read a local file and print a report; none writes to a tool.

Use it when: you want to lint a workflow before building it, turn a phrase into a filter, plan a documentation space, audit content or permissions, or create a template file.

Run every script as `python -I scripts/<name>.py`. Each has `--help`; all but the filter builder and template scaffolder also have `--sample`, which prints a ready input file (copies are in `assets/samples/`).

| Script | Input | Output | Exit code |
|---|---|---|---|
| `workflow_validator.py` | `assets/samples/workflow.json` | Score, findings | 1 if any error |
| `filter_builder.py` | A phrase | A filter expression | 1 if nothing recognized |
| `space_structure_generator.py` | `assets/samples/team.json` | Page tree, labels, permissions, creation plan | 0 |
| `content_audit.py` | `assets/samples/pages.json` | Health score, archive and update lists | 0 |
| `permission_audit.py` | `assets/samples/permission-grants.json` or `assets/samples/permissions.json` | Risk findings | 1 if any critical |
| `template_scaffolder.py` | A type or section list | A Markdown template | 2 on unknown type |

## workflow_validator.py

```
python -I scripts/workflow_validator.py assets/samples/workflow.json
python -I scripts/workflow_validator.py my-workflow.json --format json
```

Input: `states` (list), `transitions` (list of name, from, to), optional `initial_state` and `terminal_states`. Terminal names recognized by default: done, closed, resolved, completed, released, cancelled.

Rules: state count (warning above 10, error above 15), dead end, unreachable state, no terminal state, duplicate transition names, undefined state reference, no path to a terminal state, self transition. Score is 100 minus 20 per error, 10 per warning, 3 per info; grades excellent from 90, good from 75, fair from 55. Design rules behind it: `references/workflow-patterns.md`.

## filter_builder.py

```
python -I scripts/filter_builder.py "high priority bugs assigned to me"
python -I scripts/filter_builder.py "overdue stories in payments" --format json
python -I scripts/filter_builder.py --patterns
```

Exact phrases map to a library of named filters; longer requests are built from keywords (type, priority, owner, dates, state, label, area, sprint, blocked). The result uses the neutral syntax in `references/filter-expressions.md`. Read the result before using it: an unknown word may be read as an area (the script says so in a note).

## space_structure_generator.py

```
python -I scripts/space_structure_generator.py assets/samples/team.json
python -I scripts/space_structure_generator.py team.json --format plan
```

Input: `name`, `size`, `type` (engineering, product, marketing, support, operations or project) and `projects`. Output includes labels per page, permission suggestions and sizing notes. The `plan` format lists ordered create-under-parent steps. Patterns: `references/doc-space-architecture.md`.

## content_audit.py

```
python -I scripts/content_audit.py assets/samples/pages.json --today 2026-06-01
```

Input: list of pages with `title`, `last_modified`, `view_count`, `author`, `labels`, `word_count`. Defaults: stale after 90 days, outdated after 180, low engagement under 5 views, oversized above 5,000 words, undersized under 50. Weights are in `references/doc-content-governance.md`. Pass `--today` to make a run reproducible.

## permission_audit.py

```
python -I scripts/permission_audit.py assets/samples/permission-grants.json
python -I scripts/permission_audit.py assets/samples/permissions.json --format json
```

Input: either a list of schemes with grants, or a scheme document that expands roles to groups. Rules and scoring are in `references/permission-schemes.md`.

## template_scaffolder.py

```
python -I scripts/template_scaffolder.py --list
python -I scripts/template_scaffolder.py meeting-notes --out templates/meeting-notes.md
python -I scripts/template_scaffolder.py custom --title "Workshop" --sections "Overview,Goals,Action items"
```

Types: meeting-notes, decision-record, runbook, project-kickoff, retrospective, how-to-guide, status-report. Each file starts with an owner, version, status, created and last-reviewed header, a contents list when it has four or more sections, and ends with a change history, as `references/template-governance.md` requires. Placeholders are `{{PROJECT_NAME}}`, `{{DATE}}` and `{{OWNER}}`.

## Safety

- Scripts read only the file you name and write only with `--out`.
- Never put real names, credentials or personal data in input files; use roles and group names.
- A clean report is evidence, not proof: still try the workflow, filter or permission with a sample user.

## How you can tell it worked

- `python -I scripts/<name>.py --help` prints usage for every script and each sample input runs without error.
- The workflow sample scores 100, and the permission-grants sample reports one critical finding with exit code 1.
- A report from your own input leads to a recorded decision for every finding.
