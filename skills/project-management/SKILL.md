---
name: project-management
description: "Use when you need to run a project or a portfolio end to end: set up the life cycle with gates and milestones (initiation, planning, execution, monitoring and control, closure), write a charter and scope baseline, build the work breakdown, critical path and buffers, assign who is responsible for what with a RACI matrix and a who-to-address directory, quantify risks, score project health from evidence, rank projects, compute return and cost forecasts, plan capacity, forecast delivery as a range, run repeatable PM loops, govern work that AI agents contribute to, and write status and executive reports. Ships five standard-library scripts for health, risk, capacity, flow and loop gates."
---

# Project management: life cycle, control and portfolio

Project management is the discipline of delivering an agreed scope on an agreed date and budget, with someone accountable for every deliverable. This skill covers one project from charter to closure and the portfolio view across several. It complements the product-level skills: `/pm:start` (stages and diagnosis), `/pm:risks` (the living register), `/pm:dependencies`, `/pm:stakeholders`, `/pm:cadence` (rituals), `/pm:scrum` (iteration practice).

## The life cycle at a glance

| Phase | Gate (milestone) | Core deliverables |
|---|---|---|
| Initiation | Charter approved by the sponsor | Business case, charter, stakeholder register |
| Planning | Plan baselined | Scope baseline, schedule and critical path, cost, RACI, risk register, communication plan |
| Execution | Each deliverable accepted | Deliverables, status reports, decision and issue logs |
| Monitoring and control | Decision recorded at each review | Variance, health score, forecast, corrective actions |
| Closure | Final acceptance and handover | Acceptance record, handover, lessons learned, archive |

Details, exit criteria and how to build the milestone list: `references/lifecycle-phases.md`. A gate passes on evidence, with the accountable role named.

## How to work

1. **Locate the phase.** Ask which gate was last passed with evidence; that decides the next step. If the answer is "none", start at the charter (`references/charter-and-scope-baseline.md`).
2. **Fix who decides.** Before planning, fill the RACI matrix and the who-to-address directory (`references/raci-and-contact-matrix.md`): one accountable role per deliverable and decision, an escalation path with time boxes.
3. **Freeze baselines.** Scope, schedule and cost are baselined at the planning gate and changed only through change control.
4. **Plan with ranges.** Estimates are three-point; the committed date is a high-confidence figure with a stated buffer (`references/schedule-and-critical-path.md`).
5. **Control weekly.** Measure, compare with tolerance, find the cause, decide, record (`references/monitoring-control-and-closure.md`). Derive health from evidence and compare it with the reported status (`references/health-review.md`).
6. **Report decisions, not only facts** (`references/status-and-executive-reporting.md`).
7. **Close properly:** acceptance, handover, open items owned, lessons recorded, benefits owner named.

## Rules that hold in every phase

- One accountable role per deliverable and per decision; roles, not names, in shared documents.
- Cause before effect in every risk, issue and variance statement.
- Forecasts are ranges with a confidence, never a single date.
- Nothing is marked done without evidence someone else can check.
- Anything the plan does not show (a change, a decision, an escalation) did not happen; log it (`/pm:records`).
- When an agent executes a task, a human owns it and a human reviews it (`references/agentic-delivery-governance.md`).

## References

| File | Use it when |
|---|---|
| `references/lifecycle-phases.md` | Setting up the five phases, gates, milestones and exit criteria |
| `references/charter-and-scope-baseline.md` | Writing the charter, freezing scope, handling change requests |
| `references/schedule-and-critical-path.md` | Building the work breakdown, estimating, finding the critical path, sizing buffers |
| `references/raci-and-contact-matrix.md` | Assigning R, A, C, I per deliverable and decision; building the who-to-address directory and escalation path |
| `references/monitoring-control-and-closure.md` | Running the weekly control loop, issue handling, variance measures, closure steps |
| `references/risk-quantification.md` | Putting numbers on risks: weights, expected value, schedule simulation, appetite |
| `references/raid-and-risk-governance.md` | Choosing responses by rule, risk metrics, authority by exposure, maturity path |
| `references/health-review.md` | Scoring health, deriving status, weekly, monthly and quarterly reviews |
| `references/portfolio-kpis.md` | Choosing indicators with formulas and targets |
| `references/prioritization-models.md` | Ranking with WSJF, RICE, ICE or MoSCoW; choosing a model |
| `references/prioritization-advanced.md` | Kano, multi-criteria scoring, horizons, efficient frontier, hybrids |
| `references/business-case-and-roi.md` | Business case, return, net present value, payback, cost forecast, benefits review |
| `references/capacity-and-resources.md` | Effective capacity, utilization bands, gaps, what-if staffing |
| `references/flow-forecasting.md` | Flow measures, service level expectation, Monte Carlo forecast |
| `references/pm-loop-playbook.md` | Five repeatable delivery loops with stop states |
| `references/agentic-delivery-governance.md` | Delegating to AI agents with owners, reviewers and gates |
| `references/status-and-executive-reporting.md` | Weekly status and executive portfolio report structure |
| `references/scripts.md` | Running the scripts below and reading their output |
| `scripts/project_health.py` | Health score, status and watermelon check |
| `scripts/risk_analysis.py` | Weighted risk score, expected value, schedule percentiles |
| `scripts/capacity_plan.py` | Utilization, gaps, what-if staffing |
| `scripts/flow_metrics.py` | Cycle time percentiles, item age, forecast range |
| `scripts/loop_gate.py` | Gate for delivery loops that agents join |

Guided flows that chain these steps (the PM loop, the project health review and the plan interrogation) are reached through `/pm:start`.

## How you can tell it worked

- The project shows its current phase, the last gate with a dated decision, and a RACI row with exactly one accountable role for every deliverable.
- Baselines for scope, schedule and cost exist, and every later change is in the change log with a decision by the right authority.
- Each weekly report shows derived health next to reported status, forecasts as ranges, and the decisions needed with a role and a deadline.
