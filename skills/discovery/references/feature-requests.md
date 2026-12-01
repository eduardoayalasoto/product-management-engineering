# Feature requests: analyze and prioritize

Purpose: turn a pile of requests (tickets, sales notes, surveys, chat) into themes, a ranked shortlist and a record of what was declined and why.
Use it when: reviewing requests in bulk, triaging a backlog, or ranking feature ideas against goals. For a single incoming request use `references/incoming-request-triage.md`.

Core principle: never let requesters design the solution. Prioritize the problem behind the request. "Add dark mode" may mean "reduce eye strain in long sessions".

## Procedure

1. **Accept input in any form** (pasted list, file, columns such as requester, date, request). Preserve the columns and enrich them. Extract per request: the core ask, context (who, when, why) and frequency signals (how many asked the same).
2. **Confirm the goal**: product, stage, current objectives, constraints (team size, debt, deadlines) and any segments whose requests weigh more (large accounts, at-risk users, power users). Ask conversationally, not as a questionnaire.
3. **Cluster into themes** and name each. Count unique requests per theme.
4. **Assess each theme:** strategic alignment (high, medium, low, none), segment source, sentiment (frustration, churn threats, delight).
5. **Evaluate** the themes and the strongest individual requests:

| Factor | Question |
|---|---|
| Impact | How many users, how severely? Use the opportunity score when you have importance and satisfaction data |
| Strategic alignment | Does it serve current goals? |
| Effort | T-shirt size S, M, L, XL |
| Risk | Technical and market uncertainty; what happens if we do nothing? |
| Revenue signal | Tied to deals, retention or expansion? |

6. **Recommend the top five** (or top three for a small batch) with rank, rationale, trade-offs and what was deprioritized. For each top item add alternative solutions, its high-risk assumptions and a minimal test (`references/assumptions.md`).
7. **Flag conflicts** between requests ("simplify the UI" against "add configuration") and gaps between asks and underlying needs.
8. With 50 or more requests, summarize themes first and offer to drill into one theme at a time.

## Report layout

```
Feature request triage: <date>, <n> requests, <n> themes
Theme table: # | theme | requests | top ask | alignment | impact | effort | priority
Priority 1 act now        (theme, count, why urgent, top requests, action: build / prototype / investigate)
Priority 2 plan next
Priority 3 collect more signal
Priority 4 decline or defer (with rationale)
Notable individual requests (high value, did not cluster)
Patterns and insights (what users are telling us; segment patterns; need vs ask)
```

If the input was structured data, also return the enriched table as a file.

## Scoring options

Opportunity score, ICE and RICE are defined in `/pm:definition`. Use the opportunity score for customer problems and ICE for quick ranking of initiatives. Collect scores independently before discussing them.

## How you can tell it worked

- Each theme is a problem statement, not a feature name, and has a request count.
- The shortlist states what was declined and the reason, so the same request is not relitigated.
- Every top item has at least one assumption and a cheap test attached.
