# Voice of customer

Purpose: set up and run a continuous programme that collects, organizes and acts on what customers say, so it reaches product decisions regularly instead of in bursts.
Use it when: feedback is scattered across inboxes and tools, nobody owns it, themes surface only during crises, or you want a regular customer input to planning.

## Sources and what each is good for

| Source | Good for | Watch out for |
|---|---|---|
| Support tickets and chats | Pains, defects, confusion, cost of support | Bias to people who contact support |
| Sales and success notes | Buying reasons, objections, losses, expansion | Rep interpretation; capture verbatim words |
| Surveys (relationship and event-based) | Trends, comparison across segments | Non-response, coverage (`references/survey-design.md`) |
| Interviews | Reasons and context | Small samples (`/pm:discovery`) |
| Reviews and public forums | Unfiltered language, competitor comparisons | Extremes over-represented |
| In-product feedback prompts | Contextual feedback at the moment of use | Interrupting tasks |
| Usage data and cancellations | What people actually do; why they leave | Needs a reason capture at exit |
| Advisory or customer panels | Depth with engaged customers | Not representative |

## Programme design
1. **Purpose and owner**: name the decisions it feeds and one accountable owner (a role, not a person).
2. **Capture**: one intake path per source into a single repository; mandatory fields: date, source, segment, customer type, verbatim text, product area. Strip personal data or store it separately with access limits.
3. **Tag**: a shared taxonomy (product area, job, theme, sentiment, severity, request or pain). Review and merge tags monthly.
4. **Link to accounts and segments** so volume can be weighed by who is speaking (revenue, tenure, segment).
5. **Analyse** on a fixed cadence: weekly triage of urgent items, monthly theme review (`references/sentiment-analysis.md`), quarterly deep synthesis (`references/research-synthesis.md`).
6. **Act and close the loop**: each top theme becomes a decision, a backlog item, a documented "not now" with reason, or a research question. Tell the customers who raised it what happened.
7. **Measure the programme**: time from feedback to decision, share of top themes with a recorded decision, loop-closure rate, coverage by segment.

## Triage rules
- **Urgent** (data loss, security, safety, outage): route immediately to the incident path (`/pm:measure-operate`).
- **Pain with high severity or frequency**: into the monthly review with evidence.
- **Feature request**: capture the underlying job and context; do not log solution ideas as demand.
- **Praise**: tag and share; it shows what to protect.

## Rituals
- Weekly: five-minute review of new themes in the team meeting.
- Monthly: theme report to product leadership with top five themes, trend and decisions.
- Quarterly: customer insights readout; feed planning (`/pm:cadence`, `/pm:definition`).
- Every release: check feedback on the changed area two and six weeks later.

## Report template (monthly)
`Period | Volume by source | Top themes with counts and segments | Sentiment trend | Notable quotes (by segment) | Decisions made | Items closed with customers | Gaps (segments or sources underrepresented)`

## Pitfalls
- A tagging taxonomy that grows without limits.
- Counting volume by loudest channel rather than by customer value and segment.
- Collecting without owners or decisions.
- Using verbatim quotes with names attached.
- Treating requests as specifications.

## How you can tell it worked
- Every source flows to one repository with the same required fields, and one role owns the programme.
- Monthly themes have counts, segments and a recorded decision or reasoned deferral.
- Customers who gave top-theme feedback were told the outcome, and loop-closure is measured.
