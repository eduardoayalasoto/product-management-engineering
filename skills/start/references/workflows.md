# Workflow catalogue

Purpose: a menu of end-to-end flows that chain several `/pm:` skills into one run with checkpoints and a saved output. Each flow has its own file with steps, templates and gates.
Use it when: the user asks for a whole piece of product work (a discovery cycle, a requirements document, a launch plan) rather than one register or ceremony, or you need to pick the right flow.

## Catalogue

| Flow | What it chains | `/pm:` skills | Typical output | Run it when |
|---|---|---|---|---|
| discover (`references/workflow-discover.md`) | Context, ideas from three views, assumptions, assumption ranking, experiments, plan; brainstorm-only variant | discovery, definition, records | Discovery plan with experiments and decision rules | You must decide what to build, kill or test and demand is unvalidated |
| research-users (`references/workflow-research-users.md`) | Interview script, interview summary, personas, segments, journey map | discovery, market-research, records | Script, summary, or research report | You are about to talk to users, just did, or hold research data |
| analyze-feedback (`references/workflow-analyze-feedback.md`) | Sentiment and themes at volume; request clustering, scoring, grouping | market-research, definition, analytics | Feedback report or triage report with four priority groups | You hold reviews, tickets, survey or request lists |
| strategy (`references/workflow-strategy.md`) | Nine-section canvas, value proposition, business-model canvases, macro scan | strategy, market-research, records | Strategy document, canvas, or scan report | Starting a product, planning the year, changing direction |
| competitive-analysis (`references/workflow-competitive-analysis.md`) | Competitor identification, analysis, differentiation, one-page battlecard | market-research, go-to-market | Landscape analysis, battlecard | Positioning, sales enablement, a rival keeps appearing |
| write-prd (`references/workflow-write-prd.md`) | Gap questions, lean requirements document, red-team of the plan | definition, discovery, records | Requirements document, ranked kill-assumptions | Scope must be agreed, or a plan needs a hard second look |
| write-stories (`references/workflow-write-stories.md`) | Story decomposition, test scenarios, synthetic data | definition, quality-launch, analytics | Backlog, scenarios with coverage matrix, data and generator | Feature agreed and the team needs sprint-sized items |
| plan-roadmap (`references/workflow-plan-roadmap.md`) | Feature roadmap to outcome roadmap; team goals with key results | definition, dependencies, stakeholders | Now/Next/Later outcomes, goal sets | Stakeholders ask for dates on features; planning a period |
| sprint (`references/workflow-sprint.md`) | Capacity planning, retrospective, release notes | cadence, capacity-changes, definition, quality-launch | Sprint plan, retro summary, release notes | Sprint starts, ends, or something shipped |
| plan-launch (`references/workflow-plan-launch.md`) | Beachhead, customer profile, strategy; pricing; growth loops; marketing assets | go-to-market, quality-launch, risks | Go-to-market plan, pricing recommendation, growth plan | A launch, pricing change or growth stall |
| setup-metrics (`references/workflow-setup-metrics.md`) | Business game, north star, inputs, health, counter-metrics, thresholds | measure-operate, analytics, records | Metrics dashboard spec | Pre-launch, post-launch, or a metric feels wrong |
| analyze-data (`references/workflow-analyze-data.md`) | Query writing; cohort analysis; experiment verdict | analytics, definition | Query, cohort report, ship/extend/stop decision | You hold usage data or experiment results |
| stakeholder-map (`references/workflow-stakeholder-map.md`) | Stakeholder identification, grid, communication plan; meeting notes | stakeholders, records, cadence | Map and plan; minutes with decisions and actions | Initiative starts or changes phase; a meeting needs minutes |
| pre-mortem (`references/workflow-pre-mortem.md`) | Failure causes, tiger classification, register entries, go or no-go list | risks, dependencies, quality-launch | Pre-mortem report and checklist | Plan about 80% done or just before launch |
| pm-loop (`references/workflow-pm-loop.md`) | Goal, plan gate, bounded execution steps with evidence, verified close | project-management, risks, records | A closed or honestly stopped delivery loop with evidence | You have a delivery goal rather than a question |
| project-health (`references/workflow-project-health.md`) | Evidence on schedule, budget, scope, quality and risk; reported versus evidenced status; dated decisions | project-management, budget, risks, stakeholders | Health score and a short executive report | A status looks greener than the evidence, or before a steering meeting |
| grill-pm (`references/workflow-grill-pm.md`) | One decision at a time with a recommended answer until outcome, measures, owners, risk and limits are fixed | project-management, risks | A fixed delivery plan ready to run | A plan or goal is fuzzy |
| sprint-health (`references/workflow-sprint-health.md`) | Records, sprint score, forecast, retro follow-through, one to three actions | scrum, cadence, analytics | Sprint health note with actions | A sprint just closed or delivery feels unpredictable |

Delegating any step to another person or an AI agent: see `/pm:delegation`. Setting up the project profile first: `/pm:profile-setup`.

## How every flow runs

1. **Resolve the profile and read the registers** as in `/pm:start`. Where the profile and a flow differ, the profile wins (voice, paths, limits).
2. **Ask the minimum.** Ask the most critical question first, accept files and pasted text, answer what research can answer instead of asking, and mark gaps as assumptions or `[pending: confirm with <role>]`.
3. **Respect checkpoints.** Where a flow has one, stop and let the user choose; record the choice.
4. **Cite sources.** Figures and external facts carry a source and date; evidence levels follow `/pm:records`.
5. **Save to the living document** named in the profile; do not create a new file per request. Everything stays a draft: nothing is sent, published or created in shared tools without approval.
6. **Offer next steps** from the flow's Next section; chain flows only when the user agrees.
7. **Propagate:** if a flow changes a plan, register or decision, update the derived pieces (`/pm:records`).

## Source flows that are not included

Flows unrelated to product management (contract and policy drafting, text proofreading, career documents) are out of scope, as are code-audit flows that belong to engineering tooling.

## How you can tell it worked

- The user is pointed to one flow (or a short chain) with a reason, and the flow file is opened before work starts.
- The output lands in the profile's living document, drafted, with sources and pending marks instead of invented facts.
- Each flow's own checks in its file are satisfied before the result is called done.
