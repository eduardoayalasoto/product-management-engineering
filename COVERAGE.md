# Coverage of the upstream project

This matrix checks every skill and command of the MIT-licensed upstream product-management collection (72 skills in 9 packs, 42 commands) against this plugin. Each row was checked by reading the upstream item and then finding the same method, fields and templates in this repository.

Status legend

- **Covered**: same method, same templates and fields, no capability lost. Names of tools, brands and example companies were dropped on purpose (vendor-free wording).
- **Partial**: something concrete was missing when checked. Every Partial was closed in this pass; the note says what was added.
- **Missing**: no equivalent. None found.
- **Out of scope**: not product management.

Paths are relative to `skills/`. "Flow" files are in `start/references/`.

## Pack: product discovery (13 skills, 5 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| analyze-feature-requests | skill | `discovery/references/feature-requests.md` | Covered | Themes, top three, alternatives, risky assumptions, cheap tests |
| brainstorm-experiments-existing | skill | `discovery/references/ideas-and-experiments.md` | Covered | Methods list, four-field experiment table |
| brainstorm-experiments-new | skill | `discovery/references/ideas-and-experiments.md` | Covered | Was Partial: the time window of the hypothesis was missing; added |
| brainstorm-ideas-existing | skill | `discovery/references/ideas-and-experiments.md` | Covered | Three viewpoints, top five |
| brainstorm-ideas-new | skill | `discovery/references/ideas-and-experiments.md` | Covered | Initial versus continuous discovery stated |
| identify-assumptions-existing | skill | `discovery/references/assumptions.md` | Covered | Four risk areas, confidence, test |
| identify-assumptions-new | skill | `discovery/references/assumptions.md` | Covered | All eight risk categories |
| interview-script | skill | `discovery/references/interviews.md` | Covered | Sections, timings, probing, rules, note template |
| metrics-dashboard | skill | `analytics/references/metrics-dashboard.md`, `discovery/references/discovery-metrics.md` | Covered | Four criteria, metric types, five actions, layout, cadence, alerts |
| opportunity-solution-tree | skill | `discovery/references/opportunity-solution-tree.md` | Covered | Four levels, principles, process |
| prioritize-assumptions | skill | `discovery/references/assumptions.md` | Covered | Impact and risk quadrants with the same decisions |
| prioritize-features | skill | `discovery/references/feature-requests.md`, `definition/references/prioritization-frameworks.md` | Covered | Top five with trade-offs and what was deprioritized |
| summarize-interview | skill | `discovery/references/interviews.md` | Covered | Template fields plus stated-versus-observed rule |
| brainstorm | command | `discovery/references/discovery-flows.md` | Covered | Was Partial: the hypothesis time window (shared with the skill) was missing; added |
| discover | command | `start/references/workflow-discover.md`, `discovery/references/discovery-flows.md` | Covered | Checkpoints, plan template, decision framework |
| interview | command | `start/references/workflow-research-users.md`, `discovery/references/interviews.md` | Covered | Prep and summarize modes, red flags |
| setup-metrics | command | `start/references/workflow-setup-metrics.md`, `discovery/references/discovery-metrics.md` | Covered | Thresholds, metrics tree, counter-metrics, cadence |
| triage-requests | command | `start/references/workflow-analyze-feedback.md`, `discovery/references/feature-requests.md` | Covered | Four priority groups, 50-plus rule, enriched file |

## Pack: product strategy (12 skills, 5 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| ansoff-matrix | skill | `strategy/references/industry-and-growth.md` | Covered | Four quadrants, risk, horizon, procedure |
| business-model | skill | `strategy/references/business-model-and-canvases.md` | Covered | Nine blocks and when to use which canvas |
| lean-canvas | skill | `strategy/references/business-model-and-canvases.md` | Covered | |
| monetization-strategy | skill | `strategy/references/pricing-and-monetization.md` | Covered | Seven fields per strategy, model table |
| pestle-analysis | skill | `strategy/references/situation-analysis.md` | Covered | Six factors, impact and probability |
| porters-five-forces | skill | `strategy/references/industry-and-growth.md` | Covered | High and low conditions per force |
| pricing-strategy | skill | `strategy/references/pricing-and-monetization.md` | Covered | Models, tiers, value metric, price sensitivity survey, experiments |
| product-strategy | skill | `strategy/references/vision-and-strategy.md` | Covered | Nine sections, coherence check |
| product-vision | skill | `strategy/references/vision-and-strategy.md` | Covered | Three to five options |
| startup-canvas | skill | `strategy/references/business-model-and-canvases.md` | Covered | Strategy plus business model, defensibility test |
| swot-analysis | skill | `strategy/references/situation-analysis.md` | Covered | Cross-reference actions |
| value-proposition | skill | `strategy/references/value-proposition.md` | Covered | Six parts, one segment per pass |
| business-model | command | `strategy/references/strategy-flow.md`, `start/references/workflow-strategy.md` | Covered | Flow B |
| market-scan | command | `strategy/references/strategy-flow.md`, `strategy/references/situation-analysis.md` | Covered | Flow C with synthesis and monitoring plan |
| pricing | command | `strategy/references/strategy-flow.md`, `strategy/references/pricing-and-monetization.md` | Covered | Flow D with migration plan |
| strategy | command | `strategy/references/strategy-flow.md`, `strategy/references/vision-and-strategy.md` | Covered | Flow A |
| value-proposition | command | `strategy/references/strategy-flow.md`, `strategy/references/value-proposition.md` | Covered | Flow E with reusable variants |

## Pack: market research (8 skills, 3 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| competitor-analysis | skill | `market-research/references/competitor-analysis.md` | Covered | Was Partial: the reasons behind competitor choices and the pricing-visibility record were missing; added |
| customer-journey-map | skill | `market-research/references/customer-journey-map.md` | Covered | Stages, critical moments, table |
| market-segments | skill | `market-research/references/market-segments.md` | Covered | |
| market-sizing | skill | `market-research/references/tam-sam-som.md` | Covered | Top-down, bottom-up, reconciliation, assumptions |
| sentiment-analysis | skill | `market-research/references/sentiment-analysis.md` | Covered | Minus one to plus one scale, segment profiles |
| survey-design | skill | `market-research/references/survey-design.md` | Covered | Live-poll hand-off kept as a pointer to the cadence skill |
| user-personas | skill | `market-research/references/user-personas.md` | Covered | |
| user-segmentation | skill | `market-research/references/user-segmentation.md` | Covered | |
| analyze-feedback | command | `start/references/workflow-analyze-feedback.md`, `market-research/references/sentiment-analysis.md` | Covered | Rating-band rule, enriched file |
| competitive-analysis | command | `start/references/workflow-competitive-analysis.md`, `market-research/references/competitor-analysis.md` | Covered | Table-stakes versus differentiators, positioning map |
| research-users | command | `start/references/workflow-research-users.md`, `market-research/references/research-flow.md` | Covered | Personas, segments, journey, report |

## Pack: go to market (6 skills, 3 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| beachhead-segment | skill | `go-to-market/references/beachhead-segment.md` | Covered | Four criteria and the 90-day plan |
| competitive-battlecard | skill | `go-to-market/references/competitive-battlecard.md` | Covered | Landmines, trap questions, win and loss patterns |
| growth-loops | skill | `go-to-market/references/growth-loops.md` | Covered | Five loop types, coefficient |
| gtm-motions | skill | `go-to-market/references/gtm-motions.md` | Covered | Seven motions, scoring, stack |
| gtm-strategy | skill | `go-to-market/references/gtm-strategy.md`, `go-to-market/references/launch-plan-and-metrics.md` | Covered | |
| ideal-customer-profile | skill | `go-to-market/references/ideal-customer-profile.md` | Covered | Adds disqualifiers and a qualification table |
| battlecard | command | `start/references/workflow-competitive-analysis.md`, `go-to-market/references/competitive-battlecard.md` | Covered | |
| growth-strategy | command | `start/references/workflow-plan-launch.md`, `go-to-market/references/growth-loops.md` | Covered | 90-day plan, cost-to-value flag |
| plan-launch | command | `start/references/workflow-plan-launch.md`, `go-to-market/references/gtm-strategy.md` | Covered | |

## Pack: marketing and growth (5 skills, 2 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| marketing-ideas | skill | `go-to-market/references/marketing-ideas.md` | Covered | |
| north-star-metric | skill | `go-to-market/references/north-star-metric.md` | Covered | Business games, criteria, input metrics |
| positioning-ideas | skill | `go-to-market/references/positioning-ideas.md` | Covered | |
| product-name | skill | `go-to-market/references/product-name.md` | Covered | |
| value-prop-statements | skill | `go-to-market/references/value-prop-statements.md` | Covered | |
| market-product | command | `go-to-market/references/marketing-ideas.md`, `start/references/workflow-plan-launch.md` | Covered | Toolkit workflow lives in the marketing-ideas reference |
| north-star | command | `start/references/workflow-setup-metrics.md`, `go-to-market/references/north-star-metric.md` | Covered | |

## Pack: data analytics (3 skills, 3 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| ab-test-analysis | skill | `analytics/references/ab-test-analysis.md`, `analytics/references/experiment-statistics.md` | Covered | Sample-size formula, ratio mismatch, decision table |
| cohort-analysis | skill | `analytics/references/cohort-analysis.md` | Covered | |
| sql-queries | skill | `analytics/references/sql-queries.md` | Covered | |
| analyze-cohorts | command | `start/references/workflow-analyze-data.md` | Covered | Mode B |
| analyze-test | command | `start/references/workflow-analyze-data.md` | Covered | Mode C |
| write-query | command | `start/references/workflow-analyze-data.md` | Covered | Mode A |

## Pack: execution (18 skills, 11 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| brainstorm-okrs | skill | `definition/references/okrs.md` | Covered | Three sets, calibration, counter-metrics |
| create-prd | skill | `definition/references/create-prd.md` | Covered | Lean default, eight sections, review mode |
| dummy-dataset | skill | `definition/references/sample-data.md` | Covered | |
| job-stories | skill | `definition/references/job-stories.md` | Covered | |
| live-polls | skill | `cadence/references/anonymous-input-and-voting.md` | Covered | Was Partial: the rules for an assistant hosting the session were missing; added a section. The tool-specific call table is left out on purpose |
| live-qa | skill | `cadence/references/anonymous-input-and-voting.md` | Covered | Was Partial: same gap, same fix |
| outcome-roadmap | skill | `definition/references/outcome-roadmap.md` | Covered | |
| pre-mortem | skill | `risks/references/pre-mortem.md` | Covered | |
| prioritization-frameworks | skill | `definition/references/prioritization-frameworks.md` | Covered | Nine frameworks, three formulas |
| release-notes | skill | `cadence/references/release-notes.md` | Covered | |
| retro | skill | `cadence/references/retro.md` | Covered | Three formats, carry-over |
| sprint-plan | skill | `definition/references/sprint-plan.md` | Covered | Buffer and capacity rules |
| stakeholder-map | skill | `stakeholders/references/stakeholder-map.md` | Covered | |
| strategy-red-team | skill | `discovery/references/red-team.md` | Covered | |
| summarize-meeting | skill | `cadence/references/summarize-meeting.md` | Covered | Digest for long meetings present |
| test-scenarios | skill | `definition/references/test-scenarios.md` | Covered | |
| user-stories | skill | `definition/references/user-stories.md` | Covered | |
| wwas | skill | `definition/references/wwas.md` | Covered | |
| generate-data | command | `start/references/workflow-write-stories.md`, `definition/references/sample-data.md` | Covered | |
| meeting-notes | command | `start/references/workflow-stakeholder-map.md`, `cadence/references/summarize-meeting.md` | Covered | Part 2 of the flow |
| plan-okrs | command | `start/references/workflow-plan-roadmap.md`, `definition/references/okrs.md` | Covered | Scoring guide, alignment map, cadence |
| pre-mortem | command | `start/references/workflow-pre-mortem.md` | Covered | |
| red-team-prd | command | `start/references/workflow-write-prd.md`, `discovery/references/red-team.md` | Covered | |
| sprint | command | `start/references/workflow-sprint.md` | Covered | Plan, retro and notes modes |
| stakeholder-map | command | `start/references/workflow-stakeholder-map.md` | Covered | |
| test-scenarios | command | `start/references/workflow-write-stories.md`, `definition/references/test-scenarios.md` | Covered | |
| transform-roadmap | command | `start/references/workflow-plan-roadmap.md`, `definition/references/outcome-roadmap.md` | Covered | |
| write-prd | command | `start/references/workflow-write-prd.md`, `definition/references/create-prd.md` | Covered | |
| write-stories | command | `start/references/workflow-write-stories.md` | Covered | |

## Pack: AI shipping (3 skills, 5 commands)

In the upstream snapshot every item is a short redirect to another project; none carries method text. The equivalents here were derived from that other project and are listed for reference.

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| code-review | skill | `quality-launch/references/code-review.md` | Covered | Redirect stub upstream |
| intended-vs-implemented | skill | `quality-launch/references/intended-vs-implemented.md` | Covered | Redirect stub upstream |
| shipping-artifacts | skill | `quality-launch/references/shipping-artifacts.md` | Covered | Redirect stub upstream |
| derive-tests | command | `quality-launch/references/derive-tests.md` | Covered | Redirect stub upstream |
| document-app | command | `quality-launch/references/document-app.md` | Covered | Redirect stub upstream |
| performance-audit-static | command | `quality-launch/references/performance-audit.md` | Covered | Redirect stub upstream |
| security-audit-static | command | `quality-launch/references/security-audit.md` | Covered | Redirect stub upstream |
| ship-check | command | `quality-launch/references/ship-check.md` | Covered | Redirect stub upstream |

## Pack: toolkit (4 skills, 5 commands)

| Upstream item | Type | Our file(s) | Status | Note |
|---|---|---|---|---|
| draft-nda | skill | none | Out of scope | Contract drafting is legal work, not product management |
| grammar-check | skill | `writing/references/proofreading.md` | Covered | Added in 0.2.1: grammar, logic and flow review with targeted fixes, objective and tone check, minimal-change rules |
| privacy-policy | skill | `legal-privacy/SKILL.md` (related only) | Out of scope | Policy generation is legal work; the plugin ties product pages to an inventory and says it is not legal advice |
| review-resume | skill | none | Out of scope | Career document, unrelated to product work |
| draft-nda | command | none | Out of scope | As above |
| privacy-policy | command | `legal-privacy/SKILL.md` (related only) | Out of scope | As above |
| proofread | command | `writing/references/proofreading.md` | Covered | Added in 0.2.1: grammar, logic and flow review with targeted fixes, objective and tone check, minimal-change rules |
| review-resume | command | none | Out of scope | As above |
| tailor-resume | command | none | Out of scope | As above |

## Summary

| Status | Skills | Commands | Total |
|---|---|---|---|
| Covered, checked as complete | 64 | 35 | 99 |
| Partial when checked, closed in this pass (now Covered) | 4 | 2 | 6 (listed as Covered above) |
| Missing | 0 | 0 | 0 |
| Covered after the audit in 0.2.1 (`grammar-check`, `proofread`: `/pm:writing` proofreading) | 1 | 1 | 2 |
| Out of scope | 3 | 4 | 7 |
| Total | 72 | 42 | 114 |

Net: 107 Covered, 0 Partial, 0 Missing, 7 Out of scope (NDA drafting, privacy-policy generation and resume tools; `legal-privacy` covers keeping privacy statements consistent with what a product does, as a drafting aid). The 8 AI-shipping rows are Covered by equivalence only (their upstream text is a redirect).

## Added in this pass

- `skills/cadence/references/anonymous-input-and-voting.md`: new section "Hosting a session with an agent" (publish only on the host's go, agent never votes or asks, ask before hiding or closing, safe retries with a request id, share the join link only with the audience). Closes live-polls and live-qa.
- `skills/discovery/references/ideas-and-experiments.md`: the hypothesis gets a time window ("within S days"). Closes brainstorm-experiments-new and the brainstorm command.
- `skills/market-research/references/competitor-analysis.md`: two best-practice rules (explain why each competitor chose as it did; record whether pricing is public, usage-based or quote-only, with tier and read date). Closes competitor-analysis and the competitive-analysis command.

No new flow file was needed: every upstream command maps to an existing flow in `skills/start/references/workflows.md` or to a reference that holds its steps (marketing toolkit in `go-to-market/references/marketing-ideas.md`, interview, brainstorm and triage modes in `discovery/references/discovery-flows.md`).

## Differences that are by design

- Tool names, brand names and example companies are removed throughout; tool recommendations became capability descriptions.
- The call-by-call table for one vendor's poll server is not reproduced; the method and the safety rules are.
- Upstream commands are separate slash commands with argument hints and an interactive mode when arguments are missing; here the same flows run through `/pm:start` and `skills/start/references/workflows.md`, with the "ask the minimum" rule standing in for the interactive prompt.
- Rhetorical claims without a source (for example a fixed multiple for the effect of price changes) were not copied.

## Checks to consider

Comparison of the upstream quality gates (`validate_plugins.py`, `tests/`, the test workflow) with `scripts/validate.py`. We already check things upstream does not (leak scan, closing section in every reference, every reference linked from its skill, register column headers, backticked file existence, `/pm:` mentions, Spanish tree parity). We lack:

1. Manifest completeness: required and recommended fields, semantic version format, author object fields, keywords as an array, minimum description length.
2. Version and changelog consistency: manifest version equals the newest changelog heading; headings well formed, dated, unique and in descending order.
3. Headline counts: the number of skills (and commands, if added) stated in the readmes and in the marketplace description equals what is on disk.
4. Marketplace integrity: it lists exactly the plugins on disk and each source points at a matching folder (we only check that our name is listed).
5. Skill quality warnings: description minimum length, presence of trigger wording ("use when"), word-count bounds for the body.
6. Tests of the validator itself: frontmatter parser cases (none, unterminated, quoted), word counting, and a test that the whole repository validates.
7. A continuous-integration workflow that runs the validator and the unit tests on pull requests and pushes, on more than one interpreter version.
8. Command checks (only relevant if slash commands are added): frontmatter with description and argument hint, and referenced skills must exist.
