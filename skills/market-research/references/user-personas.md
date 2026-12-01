# User personas

Purpose: build research-backed personas that capture real diversity in the user base: jobs, pains, gains and one unexpected insight each.
Use it when: you have interviews, surveys, tickets or analytics and need personas to guide product decisions. With no data yet, use `references/proto-personas.md`.

## Inputs
CSV or spreadsheet data, survey responses, interview transcripts, other research files. Read them directly and extract patterns, demographics, motivations and behaviours. Note sample size and who is missing.

## Steps
1. **Collect**: review all provided research and documents.
2. **Recognize patterns**: recurring characteristics, goals, pains and behaviours.
3. **Group** users by shared motivations and jobs to be done (not by demographics alone) into three to four distinct personas.
4. **Enrich**: build a coherent profile for each.
5. **Validate**: cross-check every insight against the research; drop anything not supported.

## Persona template

| Section | Contents |
|---|---|
| Name and demographics | Memorable label (a role-based name, not a real person); age range, role, company size if B2B, key traits |
| Primary job to be done | The core outcome; context and frequency, written as "When <situation>, I want to <motivation>, so I can <outcome>" |
| Top three pains | Specific obstacles with impact and severity |
| Top three desired gains | Outcomes sought and how they measure success |
| One unexpected insight | A counterintuitive pattern from the data and why it matters for decisions |
| Product fit | How the product addresses (or could address) their needs; friction and unmet needs |
| Behavioural pattern | How they use the product; tools used with it |
| Prevalence | Share of the base, if the data allows |
| Evidence | Quote or two, sample size behind this persona, confidence (high, medium, low) |

## Best practices
- Ground everything in data; do not add assumptions silently.
- Use direct quotes where available, attributed to the persona not an individual.
- Prefer behavioural patterns over demographic categories.
- Keep personas distinct and non-overlapping.
- Flag data gaps and recommend follow-up research.
- Limit to three or four; more than that stops guiding decisions.
- Use them: attach a persona to each roadmap item or story it serves.

## Pitfalls
- Stereotypes: a stock photo and a hobby list add no decision value.
- One persona per stakeholder opinion; personas come from data, not politics.
- Never refreshed: review when research changes or the market shifts.

## Related
Segments (`references/user-segmentation.md`), journey (`references/customer-journey-map.md`), value proposition for the top persona (`/pm:strategy`), interview scripts to go deeper (`/pm:discovery`).

## How you can tell it worked
- Each persona traces to named sources and a sample size, and has its own job and pains.
- One insight per persona would surprise the team and changes a decision.
- Gaps and low-confidence parts are labelled, and the personas are used in planning.
