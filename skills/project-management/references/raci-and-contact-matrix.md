# RACI matrix and "who to address for what" directory

Purpose: a template that answers two questions in one place: who is responsible and accountable for each deliverable, decision and event (RACI), and whom to address, in which order, for each kind of topic (contact directory and escalation path).
Use it when: starting a project, adding a deliverable or a new team, resolving "whose call is this?", or preparing an escalation.

Roles are written as roles (sponsor, delivery lead). Put names in your own copy of the template, never in a shared one. Stakeholder analysis, maps and communication plans: `/pm:stakeholders`.

## 1. Codes and rules

| Code | Meaning | Rule |
|---|---|---|
| R | Responsible: does the work | At least one per row |
| A | Accountable: answers for the result and decides | Exactly one per row |
| C | Consulted: gives input before the decision, two-way | Keep few; each C slows the row |
| I | Informed: told after, one-way | Only who truly needs to know |

Validation checklist (run when the matrix changes):
- Every row has exactly one A and at least one R.
- The A of a row can actually decide (budget, scope or technical authority matches the row).
- No role holds A on more rows than it can handle; no role is R on everything.
- C and I columns are minimal; a blank cell is a decision, not an omission.
- Escalation path is realistic in time, and each level has an alternate when the person is away.

## 2. Role register (stakeholder register)

| Role | Group | Decision authority | Availability | Interest | Influence | Contact channel | Alternate |
|---|---|---|---|---|---|---|---|
| Sponsor | Executive | Budget, strategic direction | | High | High | | |
| Business owner | Business | Requirements, acceptance, benefits | | High | High | | |
| Technical owner | Engineering | Architecture, standards | | | | | |
| Project manager | Delivery | Plan, reporting, change within tolerance | | | | | |
| Product owner | Product | Backlog order, scope trade-offs | | | | | |
| Technical lead | Engineering | Technical design, code quality | | | | | |
| Quality lead | Quality | Test strategy, release readiness | | | | | |
| Design lead | Design | Experience and interface design | | | | | |
| Operations or support | Operations | Run, monitoring, support | | | | | |
| External provider | Third party | Their deliverables | | | | | |

Add columns for time zone and working hours if teams are spread out. Interest and influence feed the stakeholder map in `/pm:stakeholders`.

## 3. RACI by deliverable and phase

One row per deliverable or activity from the WBS (`references/schedule-and-critical-path.md`); one column per role. Example rows by phase (adapt the columns):

| Phase | Deliverable or activity | Sponsor | Business owner | Project manager | Product owner | Technical lead | Quality lead |
|---|---|---|---|---|---|---|---|
| Initiation | Business case | A | R | R | C | C | I |
| Initiation | Charter | A | C | R | C | C | I |
| Initiation | Stakeholder register | I | C | A/R | C | I | I |
| Planning | Scope baseline | C | A | R | R | C | C |
| Planning | Schedule and critical path | I | C | A/R | C | R | C |
| Planning | Risk register | C | C | A | C | R | C |
| Execution | Requirements and stories | I | C | C | A/R | C | C |
| Execution | Technical design | I | I | C | C | A/R | C |
| Execution | Build and review | I | I | I | C | A/R | C |
| Execution | Test plan and execution | I | C | C | C | R | A/R |
| Monitoring | Status report | I | I | A/R | C | C | C |
| Monitoring | Change request decision | A | R | R | C | C | C |
| Closure | Acceptance sign-off | I | A | R | R | C | R |
| Closure | Handover pack | I | C | A | C | R | C |
| Closure | Lessons learned | I | C | A/R | R | R | R |

A/R means one role holds both. Decisions can be rows too:

| Decision | Sponsor | Business owner | Project manager | Technical owner |
|---|---|---|---|---|
| Budget change above 10 percent | A | C | R | C |
| Major scope change | A | R | R | C |
| Schedule change above 2 weeks | A | R | R | C |
| Technology change | C | C | R | A |
| Go or no-go | A | R | R | R |
| Resource reallocation | A | C | R | C |

### Meetings and artifacts

| Meeting or artifact | Frequency | Project manager | Team | Stakeholders | Sponsor |
|---|---|---|---|---|---|
| Daily check | Daily | A | R | I | I |
| Iteration planning | Per iteration | A | R | C | I |
| Iteration review | Per iteration | R | R | A | C |
| Stakeholder update | Weekly | A/R | C | R | A |
| Steering meeting | Monthly | R | I | C | A |

| Artifact | Creator (R) | Approver (A) | Reviewers (C) | Recipients (I) |
|---|---|---|---|---|
| Status report | Project manager | Business owner | Team leads | All stakeholders |
| Risk register | Project manager | Sponsor | Risk owners | Steering group |
| Change request | Requester | Business owner | Project manager | Affected teams |
| Decision log | Project manager | Decision maker | Consulted parties | All stakeholders |

## 4. Who to address for what (directory)

| Topic | Address first | Then | Inform | Channel and expected reply time |
|---|---|---|---|---|
| Scope question or change | Product owner | Project manager, then business owner | Sponsor if beyond tolerance | |
| Technical blocker | Technical lead | Technical owner | Project manager | |
| Date or dependency slip | Project manager | Sponsor | Business owner | |
| Budget or resourcing | Project manager | Sponsor | Finance contact | |
| Quality or acceptance | Quality lead | Business owner | Project manager | |
| Access, security or privacy | Technical owner | Security contact | Project manager | |
| Operations or support | Operations contact | Technical lead | Project manager | |
| Conflict between teams | Project manager | Sponsor | Both leads | |
| Contract or vendor | Project manager | Sponsor | Procurement contact | |

## 5. Escalation path

| Level | Scope | Resolver | Escalate to | Time box |
|---|---|---|---|---|
| 1 | Task or technical | Team member, then technical lead | Product owner | 24 hours |
| 2 | Sprint or feature | Technical lead and product owner | Project manager | 48 hours |
| 3 | Project impact (budget, timeline) | Project manager with business owner | Sponsor | 72 hours |
| 4 | Strategic | Sponsor | Steering group | Next meeting, at most 1 week |

Rules: say who was told within 4 hours of an escalation; communicate the decision to everyone affected within 24 hours; log the escalation and result in `/pm:records`. An escalation message states the cause, the effect, the decision asked and the deadline; send it only with the user's approval.

Risk and issue ownership by severity: critical issues are owned by the project manager and resolved by the technical lead with the sponsor informed; high by the technical lead; medium by the team lead; low by the member.

## 6. Maintenance

Review the matrix at every gate or monthly, and whenever people, scope or authority change. Changes need the project manager and sponsor; tell everyone within 48 hours. Track health: decision speed (routine decisions under 48 hours), escalation rate (under 10 percent of issues), role clarity (over 90 percent in a quick survey), conflict resolution time (under 72 hours).

## How you can tell it worked

- Every deliverable and decision row has exactly one A and at least one R, and the checklist in section 1 passes.
- A newcomer can find, in under a minute, whom to address first, next and for information on any topic in section 4.
- The last three escalations followed the path, within the time boxes, and each is logged with its outcome.
