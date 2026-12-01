# Customer journey map

Purpose: map the end-to-end experience of one persona from first awareness through advocacy, with emotions, pains and improvement opportunities per stage.
Use it when: diagnosing conversion, onboarding or retention problems, or finding where to invest in experience. Inputs: interview transcripts, survey data, analytics, support tickets or an existing map.

## Steps
1. **Define the persona**: one specific persona with a job to be done, not a generic user (`references/user-personas.md`, or `references/proto-personas.md` flagged as a hypothesis).
2. **Set the stages** (adapt to the product):

| Stage | Question |
|---|---|
| Awareness | How do they first learn the product exists? |
| Consideration | What do they evaluate; which alternatives do they compare? |
| Acquisition | How do they sign up or buy? |
| Onboarding | First experience; how long to first value? |
| Engagement | Regular use; habit building |
| Retention | What keeps them; what might cause churn? |
| Advocacy | When and why do they recommend it? |

3. **For each stage record**: touchpoints (website, email, in-product, support, social, people); user actions; thoughts and questions ("is this worth my time?"); emotions on a simple scale or labels (excited, confused, frustrated, delighted); pain points (friction, confusion, drop-off risks); opportunities.
4. **Identify critical moments**: the aha moment (first experience of core value); moments of truth (decisions to commit or leave); churn triggers (where people most often drop off).
5. **Build the table**:

`| Stage | Touchpoint | User action | Emotion | Pain point | Opportunity |`

6. **Prioritize improvements**: which pains most affect conversion or retention; quick wins; deeper investments with large payoff. Rank by impact and effort.

## Evidence rules
- Each cell cites its source (interview count, ticket theme, analytics step) or is labelled an assumption.
- Pair emotion ratings with quotes.
- Put funnel numbers (drop-off by stage) beside the stage when you have them; see `/pm:analytics`.
- Map the current journey first; design the future journey afterwards.

## Output
Persona and goal; stage table; critical moments; ranked improvement list with owner suggestions; evidence and gaps. Save as markdown; for a visual map, draw it from the table in any whiteboard or diagramming tool.

## Variations
- **B2B**: add a row per role (user, buyer, approver) and the handoffs between them.
- **Service or offline**: add front-stage and back-stage actions and the systems behind each touchpoint.
- **Post-sale**: extend beyond advocacy to renewal and expansion.

## Pitfalls
- Mapping the process you designed rather than what customers experience.
- Averaging many personas into one map that fits no one.
- A beautiful poster with no ranked actions.

## Next steps to offer
Prioritize pains as feature opportunities (`/pm:definition`); analyse sentiment by stage (`references/sentiment-analysis.md`); interview scripts for the weakest stage (`/pm:discovery`).

## How you can tell it worked
- The map covers one named persona, and each cell cites a source or is labelled an assumption.
- Aha moment, moments of truth and churn triggers are identified.
- The output ends with a ranked list of improvements, split into quick wins and larger bets.
