# Outcome roadmap

Purpose: rewrite a feature-and-date roadmap as outcomes, so it states what changes for whom and how it is measured, leaving the solution open.
Use it when: a roadmap is a list of features, the audience needs the why, or you need a now, next, later view tied to goals.

Output-focused roadmaps create false precision and align teams around features; outcome-focused roadmaps name the customer problem and expected business value and allow flexible execution.

## Procedure

1. **Accept the current roadmap** in any form (feature list, now/next/later, quarterly plan, spreadsheet, image). Extract per item: name, description, timeframe, context.
2. **Understand context:** goals for the period, the audience (executives, engineering, customers, board) and preferred format (now, next, later; quarterly; timeline).
3. **Transform each item.** Ask: what outcome is this trying to achieve? What customer problem? Which business metric improves? Is there a better way to reach the same outcome? Ask "so what?" until you reach real customer or business value. Then:
   - Identify the output (the feature or project).
   - Uncover the outcome (why; what changes).
   - Rewrite as an outcome statement:

> Enable **<segment>** to achieve **<outcome>** so that **<business impact>**.

   - Group items serving one outcome into one initiative; add a success metric to each outcome.
   - Items that serve no outcome: ask the owner to justify them or lower their priority.

4. **Before and after examples:** "Build single sign-on" becomes "Reduce onboarding friction for large accounts: 50% faster time to first value". "Redesign dashboard" becomes "Help frequent users find insights faster: 30% less time to insight". "Add file export" becomes "Let teams share data outside the product: 25% more shared reports".
5. **Add strategic context:** how the outcomes align with strategy, the assumptions about customer needs, flexible windows (quarters, not exact dates).

## Layout

```
Outcome roadmap: <product>, <period>. Strategic themes: <2-3>
Now (current quarter), per theme: outcome | success metric | key initiatives | status
Next (next quarter): outcome | success metric | key initiatives | confidence
Later: outcome | success metric | key initiatives | dependencies
Transformation notes: original item | outcome | why this framing
What changed: how the narrative shifted
```

## Rules

- An outcome is testable and measurable and has a clear done state.
- Several outputs may serve one outcome; that is intended.
- Executive versions show outcomes only; engineering versions may list deliverables under each outcome.
- "Later" items are less specific: outcomes without committed solutions.
- Dates: windows, unless a commitment to a third party exists, in which case it is a milestone stating what is demonstrated and who confirms it (`/pm:definition`).

## After the transform

Offer to add goal alignment (`references/okrs.md`), identify risks for the "now" items (`/pm:risks`), or prepare an audience presentation (`/pm:stakeholders`).

## How you can tell it worked

- Every roadmap row names a segment, an outcome and a metric, and no row is only a feature name.
- Outputs without an outcome were justified or demoted.
- "Later" rows have no committed solution or date.
