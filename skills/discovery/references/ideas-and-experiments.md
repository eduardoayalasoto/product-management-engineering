# Ideas and experiments

Purpose: generate solution ideas from several viewpoints, then design cheap experiments to test them. Covers existing products (continuous discovery) and new products (initial discovery).
Use it when: an opportunity is chosen and you need options, or an idea exists and you need the cheapest way to learn whether it works.

## 1. Brainstorm ideas

Discovery is done by a trio: product, design and engineering. Ideas from all three beat ideas from one.

| Step | Existing product | New product |
|---|---|---|
| Frame | Confirm product, objective, segment and desired outcome. Read research and the opportunity tree if present | Confirm concept, target segment and what users want to achieve. Initial discovery asks whether the product should exist at all |
| Ideate | Five ideas per viewpoint (15 total) | Five specific feature ideas per viewpoint |
| Product viewpoint | Business value, strategic fit, customer impact | Market fit, value creation, competitive edge |
| Design viewpoint | Usability, delight, accessibility | First-use experience, onboarding, engagement |
| Engineering viewpoint | Technical possibilities, data leverage, scalable solutions | Technical novelty, integrations, platform capabilities |
| Select top five by | Fit with objective, impact on outcomes, feasibility and effort, differentiation | Core value delivery (solves the main problem?), speed to validate, differentiation |
| Per selected idea | Name, one sentence, why chosen, key assumptions to validate | Same |

Output layout: perspective sections (idea, description, impact H/M/L, effort H/M/L), then a top-five table (rank, idea, why, quick win or strategic bet) and next steps. Go wide first, evaluate second. If research is attached, extract insights before ideating.

## 2. Design experiments

Principles for both modes: measure behavior, not opinions; test responsibly (do not put users or the business at risk; state the mitigation for any production test); aim for maximum validated learning per unit of effort; rank by learning per effort.

### Existing product

Candidate methods: first-click or task-completion test on a prototype; feature stub or fake door; technical spike; production A/B test with risk mitigation; wizard of Oz (a person behind the screen); behavioral survey (what people did, not what they would do). For each experiment fill:

| Field | Content |
|---|---|
| Assumption | What we believe |
| Experiment | Exactly what we will do |
| Metric | What is measured |
| Success threshold | The value expected if we are right |

### New product (pretotypes)

1. Write an XYZ hypothesis: "At least X% of Y will do Z". X = share of the market expected to engage; Y = a specific target group; Z = the concrete action. Add a time window S when the test has a deadline ("within S days"), so the hypothesis can fail on a date.
2. Pick two or three pretotypes: landing page (sign-ups or clicks); explainer video (engagement); email campaign (response and click-through); pre-order or waitlist (willingness to pay); concierge or manual service (deliver by hand to test value).
3. Apply two rules. **Skin in the game:** only real commitment of time, money or reputation is a reliable signal; interest is cheap. **Your own data first:** collect data from your own experiments; other people's market reports and analogies do not describe your idea.
4. For each experiment state the hypothesis tested, method, metric and success threshold.

Experiment output table: `# | experiment | tests hypothesis | method | effort | timeline`, then a detail block per experiment (setup, success criteria, risks, what you will learn).

## Hand-offs

Assumptions behind the top ideas: `references/assumptions.md`. Ranking against the backlog: `references/feature-requests.md`, and the scoring frameworks in `/pm:definition`. Tracking the experiments as risks: `/pm:risks`.

## How you can tell it worked

- Ideas come from at least three viewpoints and the shortlist states why each was chosen.
- Every experiment names an assumption, a behavioral metric and a threshold set before running.
- At least one experiment requires a commitment from the participant, not only an opinion.
