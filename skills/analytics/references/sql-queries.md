# SQL queries

Turn a business question into a readable, correct and safe query, with the assumptions written down.

Use it when: writing a report query, exploring a database, translating a question such as "users who signed up last month but never finished onboarding", or reviewing someone else's query.

## Safety first

- Read-only: select statements only. No inserts, updates, deletes, drops or schema changes in analysis work.
- Prefer a replica or warehouse; limit rows while exploring; estimate cost on large tables before running.
- Privacy: select only needed columns; aggregate where possible; do not output personal identifiers into shared notes; hash or drop identifiers when sharing.

## Step 1: Understand the question

Identify metrics, dimensions, filters, time range and granularity, grouping, ordering and the expected output shape. If a term is ambiguous ("active users"), ask for the exact definition (`references/metric-definitions.md`).

## Step 2: Learn the schema

Read any provided DDL, documentation or diagram: tables, columns, types, keys, relationships, indexes. If none exists, ask which SQL dialect is used and infer a plausible model from common conventions, then ask the user to confirm. Do not assume vendor-specific functions; name the dialect and note where syntax differs (date truncation, date arithmetic, string and array handling).

## Step 3: Write the query

- Use common table expressions (CTEs) in readable order instead of deep nesting.
- Comment the intent of every non-obvious step; analysts will inherit it.
- Name columns clearly; qualify every column with its table alias.
- Handle edge cases: null values, time zones (state the one used), duplicate rows and fan-out from joins, inclusive versus exclusive date bounds, incomplete latest periods.
- Choose join types deliberately (inner versus left); count rows before and after joins to catch fan-out.
- Filter early on indexed or partitioned columns; select only needed columns; avoid functions on filtered columns that defeat indexes.

## Step 4: Explain and check

Provide: dialect, tables used, the query, what it returns (columns, grain of one row, expected size), assumptions (schema and business logic), and performance notes.

Validate: compare a total with a known figure; spot-check a few ids by hand; confirm that row grain is unique with a count versus distinct count; test on a small date range first.

## Patterns worth keeping

| Need | Pattern |
|---|---|
| Daily active users | Distinct user ids by day from an events table, with the activity definition in a CTE |
| Funnel | One CTE per step keyed by user, left-joined, with counts per step |
| Cohort retention | Cohort date by user, activity by period index, retained count / cohort size |
| Period comparison | Window functions (lag) or a self-join on shifted dates |
| Top N per group | Rank within partition, filter on the rank |
| Latest record per entity | Row number over partition ordered by timestamp descending |

## Output template

```
## SQL query: [what it does]   Dialect: [..]   Tables: [..]
[query with comments]
Returns: [columns, grain, expected size]
Assumptions: [schema, business logic]
Notes: [performance, edge cases handled or flagged]
```

Offer to adapt it (filters, grouping, range), write a companion query, or provide another dialect if unsure which is used.

## How you can tell it worked

- The query is read-only, commented, and states dialect and assumptions.
- Row grain is stated and verified (count equals distinct count of the key).
- A control total or spot check confirms the result.
