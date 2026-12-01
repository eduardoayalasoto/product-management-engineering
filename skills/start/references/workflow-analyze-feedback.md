# Flow: analyze-feedback (voice of the customer and request triage)

Purpose: turn feedback at volume into themes, sentiment and segment patterns, and turn a pile of feature requests into a prioritized, reasoned list.
Use it when: you hold reviews, survey or NPS responses, support tickets, sales notes or a request list and must decide what they mean and what to act on.

## Mode A: analyze feedback

1. Accept CSV or Excel (text plus optional date, segment, rating), pasted text, or tool exports. Ask the kind of feedback, segments to separate (tier, plan, geography) and what to look for (themes, issues, trends). (`/pm:market-research`)
2. Analyze: sentiment per item (positive, neutral, negative); recurring themes clustered and counted; segment breakdown; trend over time if dates exist. Look for the need behind the request.
3. Report: date, count, source, period; overall sentiment split and trend; top-themes table (theme, mentions, sentiment, segments most affected); deep dive per top 5 to 8 themes (what users say with quotes, root cause, impact on retention or revenue, recommendation); segment table (volume, average sentiment, top theme, key difference); notable quotes; trends; actionable insights; gaps and follow-up research.
4. Rules: sentiment is approximate, so flag sarcasm, mixed sentiment and non-English text; note low confidence on small segments; for NPS read detractors (0 to 6), passives (7 to 8) and promoters (9 to 10) separately; when the input was a table, also deliver the enriched table with sentiment scores. (`/pm:analytics` for the computation.)

## Mode B: triage feature requests

1. Accept requests in any format and keep structured columns (requester, date). Extract the core ask, context and frequency signal.
2. Ask conversationally: product and stage, strategic goals, constraints (capacity, debt, deadlines), segments whose requests weigh more.
3. Categorize: cluster into themes, count unique requests, rate alignment with goals (High, Medium, Low, None), identify segment drivers and sentiment signals (frustration, churn threats). (`/pm:definition`)
4. Prioritize each theme and its top requests on impact (who and how severely), strategic alignment, effort (S, M, L, XL), risk of not doing it, and revenue signal (deals, retention, expansion).
5. Report: date, requests analyzed, themes; theme table (theme, requests, top ask, alignment, impact, effort, priority); then four groups: **Priority 1 act now** (with the recommended action: build, prototype or investigate), **2 plan next**, **3 collect more signal**, **4 decline or defer with rationale**; notable one-off requests; patterns (segment patterns, gaps between asks and needs).
6. Rules: flag conflicting requests ("simplify the UI" versus "add configuration"); above 50 requests summarize themes first and drill on demand; return enriched data if the input was a table.

## Next flows

Stories for top items (`references/workflow-write-stories.md`), solution ideas (`references/workflow-discover.md`), interview script for a theme (`references/workflow-research-users.md`), stakeholder update (`/pm:stakeholders`), log accepted decisions and declined requests (`/pm:records`).

## How you can tell it worked

- Every theme shows its count, an alignment rating and at least one quote, and declined items carry a reason.
- The report states sample sizes and limits instead of asserting patterns from thin data.
- Priority 1 items have a named recommended action, not only a rank.
