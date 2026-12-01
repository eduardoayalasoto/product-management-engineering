# Sentiment analysis

Purpose: analyse large volumes of feedback to find segments, measure satisfaction, extract themes and rank product improvements by impact.
Use it when: you hold reviews, survey answers, support tickets, NPS comments, social listening or interview notes and need structured insight by segment. Ongoing intake is in `references/voice-of-customer.md`.

## Intake questions
What kind of feedback is it (NPS, reviews, tickets, survey)? Which segments to analyse separately (tier, plan, region)? What are you looking for (general themes, a specific issue, trends over time)? What decision follows?

## Steps
1. **Ingest**: read all sources; create an inventory (source, count, period, known bias such as only angry users write tickets).
2. **Segment**: identify at least three segments or personas from the feedback (or use existing ones).
3. **Theme**: extract recurring topics; cluster related feedback; count mentions.
4. **Score**: classify each item positive, neutral or negative; assign a segment score from -1 to +1; add a recommend-likelihood proxy if there is a rating.
5. **Assess impact**: rank by frequency, severity and business impact (retention, revenue, support cost).
6. **Trend**: when dates exist, compare periods and look for shifts after releases or incidents.
7. **Synthesize** into segment profiles and an action list.

Keep a coding rule sheet (theme definitions and edge cases) so scoring is repeatable; spot-check a sample by hand, and report the sample checked and the disagreement rate. Automated scoring misses sarcasm, mixed statements and domain jargon.

## Output

**Overall**: counts and share positive, neutral, negative; average score; trend (improving, stable, declining); feedback analysed, source, period.

**Top themes table**: `| # | Theme | Mentions | Sentiment | Segments most affected |`

**Theme deep dive** (top five to eight): what users say with representative quotes; root cause; impact on retention, satisfaction or revenue; recommendation.

**Per segment**: profile and share of dataset; core job and desired outcomes; sentiment score and satisfaction drivers and detractors; top positive themes; top pains with quotes and unmet needs; product-segment fit; two or three highest-impact improvements (quick wins versus strategic moves); prioritize or de-prioritize.

**Segment table**: `| Segment | Volume | Average sentiment | Top theme | Key difference |`

**Also**: notable quotes (attributed by segment and sentiment, not by person); trends over time as chart-ready data; actionable insights; gaps and follow-up research. When the input was a table, also save it enriched with theme and score columns.

## Best practices
- Ground findings in actual feedback; cite sources.
- Show majority and minority perspectives.
- Separate feature requests from fundamental pains; a request is a proposed solution, the pain behind it is the finding.
- Consider the context and constraints users face.
- Flag segments with small samples or uncertain sentiment.
- Look for patterns across segments and universal pains.
- Present strengths and weaknesses in balance.

## Pitfalls
- Counting mentions without weighing severity or who said it.
- Treating review sites or ticket queues as the whole customer base.
- Reporting one overall score that hides segment differences.
- Ignoring silence: customers who left without writing.

## Next steps to offer
Personas from the patterns (`references/user-personas.md`); triage top themes as requests (`/pm:definition`); interview script for one theme (`/pm:discovery`).

## How you can tell it worked
- Findings cite counts and quotes, and the dataset inventory states sources, period and bias.
- Scores and themes are reported per segment, with small samples flagged.
- The action list separates quick wins from strategic changes, and gaps are named.
