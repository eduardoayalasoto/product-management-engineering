# Research flow

Purpose: chain the market-research methods for three common requests: user research from data, competitive analysis, and feedback analysis.
Use it when: the request is broad ("help me understand our users", "who are we up against", "what are people telling us") and you need an order of steps and a report shape.

## Flow A: user research

Inputs, in any mix: survey responses, interview notes or transcripts, support tickets or requests, analytics, satisfaction scores, or only a product description (exploratory, with everything labelled a hypothesis).

Ask: what research exists and in what format; what you want to understand (who the users are, how they differ, where the friction is); which decisions it informs (roadmap, positioning, pricing, onboarding).

1. **Personas**: three or four from the data (`references/user-personas.md`): job, pains, gains, behaviour, an unexpected insight each; prevalence where the data allows. No data: `references/proto-personas.md`.
2. **Segments**: behavioural segments (`references/user-segmentation.md`, `references/market-segments.md`): size, job, product fit, willingness to pay, engagement; find the highest-value and the highest-growth segment; map segments to personas.
3. **Journey**: awareness through expansion and advocacy (`references/customer-journey-map.md`): touchpoints, emotions, pains, aha moments; biggest drop-offs; moments of delight worth amplifying.
4. **Report**:
```
User research report: <product>   Date   Data sources   Sample size
Executive summary (3-5 sentences)
Personas: name and a representative quote; who; job; pains; gains; behavioural pattern; prevalence
Segments: | Segment | Size | Primary job | Product fit | Value | Growth |
Journey: | Stage | Touchpoints | Emotion | Pain points | Opportunities |
Key insights (each with evidence)    Recommendations (tied to findings)
Open questions and suggested follow-up research
```
5. **Offer**: interview scripts for one persona (`/pm:discovery`); sentiment across segments; a value proposition for the top persona (`/pm:strategy`); journey pains as feature opportunities (`/pm:definition`).

## Flow B: competitive analysis

Ask: product and category; named competitors or should they be found; the lens (features, positioning, pricing, go-to-market); how the analysis will be used (strategy, sales, pitch, roadmap).

1. Identify five direct and two or three indirect competitors; note emerging players; use current web research.
2. Analyse each: positioning, strengths, weaknesses, pricing, traction signals, recent moves, with sources and dates (`references/competitor-analysis.md`).
3. Produce the report: market overview; landscape table; feature or need matrix; positioning map; differentiation opportunities; threats; recommendations (double down, close the gap, ignore).
4. Offer: a sales battlecard, differentiated positioning (`/pm:strategy`), feature gaps for the roadmap, a monitoring routine (`references/competitive-intelligence-watch.md`).

## Flow C: feedback analysis

Accept: spreadsheet or CSV with feedback text and optional metadata (date, segment, rating); pasted text; exports from feedback tools. Ask what kind of feedback it is, which segments to separate, what you are looking for (themes, a specific issue, trends).

1. Score sentiment, extract themes, count frequency, break down by segment, detect trends if dates exist (`references/sentiment-analysis.md`).
2. Report: overall sentiment and trend; top-themes table; deep dive on the top five to eight (what users say, root cause, impact, recommendation); segment table; notable quotes; trends over time; actions; gaps. If the input was tabular, also save the enriched table.
3. Offer: personas from the patterns; triage of top themes as requests (`/pm:definition`); an interview script for a theme; setting up a standing programme (`references/voice-of-customer.md`).

## Combining flows
- Competitor weaknesses plus feedback themes show where a segment is underserved.
- Sizing (`references/tam-sam-som.md`) after segmentation ranks segments by opportunity.
- A survey (`references/survey-design.md`) follows interviews when you need counts.
- Always finish with `references/research-synthesis.md` when several sources feed one report.

## How you can tell it worked
- The chosen flow matches the request, and each step's output feeds the next.
- The report states data sources, sample and period, and ends with recommendations and open questions.
- Offered next steps name the skill or reference that would carry them out.
