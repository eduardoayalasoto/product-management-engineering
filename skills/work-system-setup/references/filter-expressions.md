# Filter expressions

A small, neutral query language for finding work items: fields, operators, functions, history tests and performance rules. Any tracker has its own syntax; this is the plain pseudo-syntax the plugin uses so a filter can be written once and translated.

Use it when: you write a saved filter, a board query, a dashboard source or an automation condition. Worked examples are in `references/filter-examples.md`.

## Shape

```
<field> <operator> <value> [AND|OR <field> <operator> <value> ...] [ORDER BY <field> ASC|DESC]
```

Strings with spaces go in quotes; lists in parentheses; dates as `YYYY-MM-DD` or relative (`-7d`, `-30d`, `-12h`).

## Operators

| Operator | Meaning |
|---|---|
| `=`, `!=` | Equals, not equals |
| `~`, `!~` | Text contains, does not contain |
| `>`, `<`, `>=`, `<=` | Comparison (numbers, dates) |
| `in (...)`, `not in (...)` | List membership |
| `is empty`, `is not empty` | Field has no value, has a value |
| `was`, `was in`, `was not` | The field held that value at some earlier time |
| `changed` | The field changed; refine with `to`, `from`, `by`, `after`, `before`, `during` |

## Functions

| Group | Functions |
|---|---|
| Date | `start_of_day()`, `end_of_day()`, `start_of_week()`, `end_of_week()`, `start_of_month()`, `end_of_month()`, `start_of_quarter()`, `start_of_year()`, `now()` (a day offset is allowed, for example `start_of_day(-1d)`) |
| Sprint | `open_sprints()`, `closed_sprints()`, `future_sprints()` |
| User | `current_user()`, `members_of("group")` |
| History | `status_history()` (items that passed through a state), `linked_items("ID")` |
| Release | `released_versions()`, `latest_released_version()` |

## Fields you will use most

type, state, state category, priority, owner, reporter, sprint, area or component, label, target release, created, updated, resolved, due date, estimate, parent or group, text (title and description), comment.

## Query habits

| Do | Why |
|---|---|
| Start with the narrowest field (project or area), then state, then person | Smaller sets evaluate faster |
| Use functions (`open_sprints()`) instead of hard-coded names | The filter stays correct next sprint |
| Use absolute dates for fixed reports, relative ones for live views | Reports must be reproducible |
| Avoid leading wildcards and `~` on large text fields | Text search is the slowest operation |
| Save a filter that is used twice | One definition, one owner, no drift |
| Always end with an explicit `ORDER BY` | Consistent boards and exports |
| Test a new filter on a small slice before using it for bulk changes | Bulk edits are hard to reverse |

Good and bad pairs:

```
good: area = "payments" AND state = "In progress" AND owner = current_user()
bad:  owner = current_user() AND state = "In progress" AND area = "payments"

good: sprint in open_sprints() AND state != Done
bad:  sprint = "Sprint 23" AND state != Done        (stale next sprint)

good: created >= 2026-01-01 AND created <= 2026-01-31
bad:  created >= -365d AND created <= -335d         (costly, unstable)
```

## Bulk change protocol

1. Write the filter and run it read-only.
2. Check the count and sample a few rows against your intent.
3. Apply in small batches first.
4. Record the filter, the field changed, the count and the date in the change log.

## Translating

Keep the filter in this form in the profile or backlog. When a tool is connected (`references/adapters.md`), translate field names, state names and functions once and keep the mapping beside the filter. With plain files, the same filter becomes a search over front matter: for example `type: bug`, `state != done`, `updated < today - 30`.

## How you can tell it worked

- A saved filter returns the intended items on a sample set and nothing else.
- No saved filter hard-codes a sprint name or relative window where a function would do.
- Each bulk change has its filter, count and date recorded.
