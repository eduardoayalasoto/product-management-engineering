# Project charter and scope baseline

Purpose: the fields of a project charter, how to freeze scope into a baseline, and the change-control loop that protects it.
Use it when: authorizing a project, writing or reviewing a charter, defining what is in and out of scope, or handling a change request.

## Charter: twelve sections

A charter is short, signed, and the reference for every later argument about scope.

| # | Section | Fields to fill |
|---|---|---|
| 1 | Identity and summary | Name, identifier, author, date, version; one sentence on what is delivered and its main value |
| 2 | Strategic alignment | The business objective or goal it serves; priority with justification; fit in the portfolio |
| 3 | Purpose and business case | Problem statement; financial impact (return, savings, revenue); strategic benefit; the cost of not acting (`references/business-case-and-roi.md`) |
| 4 | Scope | In scope, each with an acceptance criterion; out of scope, explicit (it prevents drift); deferred items and later phases; key deliverables table (deliverable, description, acceptance criterion, due date) |
| 5 | Success criteria | Three to five primary criteria with target values; KPI table (indicator, baseline, target, measurement method, review frequency); quality gates per milestone |
| 6 | Organization | Steering group (sponsor, business owner, technical owner) with responsibilities; core team with roles; extended stakeholders with interest and influence; a RACI for the key decisions (`references/raci-and-contact-matrix.md`) |
| 7 | Timeline | Phases with start, end, deliverables, dependencies; critical-path milestones; external dependencies (what, owner, date needed); resource constraints and their mitigation |
| 8 | Budget and resources | Budget by category (people, licences, infrastructure, external services) with planned, contingency and authorized amounts; resource table (role, share of time, duration, skills, confirmed or not); funding source, who may spend, reporting rhythm, budget change control |
| 9 | Risks | Category-level assessment (technical, resource, schedule, business) with likelihood, impact and score; the five biggest risks with mitigation; how risks are found, scored, answered and monitored (`/pm:risks`) |
| 10 | Communication and governance | Audience, information need, format, frequency, owner; decision types and rights; escalation path; decision log; change-control process |
| 11 | Quality | Technical, business and process standards; assurance plan (review, test strategy, gates, defect handling) |
| 12 | Assumptions and constraints | Assumptions about people, technology, dependencies and environment (register them: `/pm:capacity-changes`); constraints on time, budget, resources, technology, regulation |

Approval block: sponsor, business owner, project manager and technical owner sign. Signing means they accept scope, success criteria, resources and budget, schedule commitments, risk acceptance and the governance rules. After approval: distribute, hold the kickoff, start detailed planning, set up tracking and reporting.

Charter quality checks: the problem is stated without naming the solution; every in-scope item has an acceptance criterion; out of scope has at least as many lines as the team can imagine being asked for; each success criterion is measurable.

## Scope baseline

The scope baseline is three artifacts frozen together:

1. **Scope statement:** deliverables, acceptance criteria, exclusions, constraints, assumptions.
2. **Work breakdown structure (WBS):** the deliverable-oriented tree down to work packages (`references/schedule-and-critical-path.md`).
3. **WBS dictionary:** for each work package: description, acceptance criterion, owner, estimate, dependencies, required skills.

Rules: the 100 percent rule (the children of a node add up to exactly the parent, nothing more or less); one owner per work package; baseline only what is agreed with the accountable role.

## Prioritizing scope

Tag requirements with a must / should / could / won't scheme and watch the mix: if musts exceed about 60 percent of effort the scope is too big; if shoulds exceed about 30 percent there is creep risk; if coulds exceed about 20 percent the priorities are unclear (`references/prioritization-models.md`).

## Change control

1. **Request:** who asks, what changes, why, and what happens if it is refused.
2. **Impact assessment:** effect on scope, schedule, cost, quality, risk and dependencies; the project manager writes it, specialists review.
3. **Decision by authority:** the project manager decides within tolerance (suggest: small scope moves, up to 2 weeks, up to 10 percent budget, as the charter says); beyond that the sponsor decides; strategic changes go to the steering group.
4. **Implement and communicate:** update the baseline version, the plan, the risk register and the decision log; tell everyone affected within 24 hours.
5. **Log:** every request, approved or not, stays in the change log with its decision and date (`/pm:capacity-changes`).

Never absorb a change silently: unlogged change is the main cause of an unexplained variance.

## How you can tell it worked

- The charter has all twelve sections, a signed approval block and at least one out-of-scope line per major deliverable.
- Every deliverable has an acceptance criterion, a due date and one owner.
- Every change since the baseline appears in the change log with an impact assessment and a decision by the right authority.
