# Requirements document formats and review cycle

Purpose: pick the right size of requirements document for the work (full, one page, brief, epic) and run the review so each function checks what it owns.
Use it when: the lean eight-section document in `references/create-prd.md` is too small for a cross-team build or too big for a small change, or you need a ready review checklist. Start every format with the problem, never the solution.

## Choose the format

| Format | Use for | Typical lead time | Length |
|---|---|---|---|
| Full document | Complex, cross-team work with technical and go-to-market parts | 6-8 weeks of work | Several pages |
| One page | A simple change owned by one team | 2-4 weeks | One page |
| Feature brief | Exploration, before committing | About 1 week | Half a page |
| Epic | Delivery in short iterations | Ongoing | A table plus criteria |

## Full document (sections)

1. **Executive summary:** problem (2-3 sentences), proposed solution (2-3), business impact (3 bullets), timeline in milestones, resources, 3-5 success measures.
2. **Problem definition:** who, what, when, where, why (root cause), cost of not solving; market size, growth and competing alternatives; why now; revenue potential, savings, strategic value, risk of doing nothing.
3. **Solution overview:** description, key capabilities, end-to-end flow, differentiation; **in scope** with a priority per item; **out of scope** as an explicit list plus future ideas and dependencies on other teams; **first version**: core features, what "working" means, delivery date, what it must teach.
4. **Stories and requirements:** stories with acceptance criteria (`references/user-stories.md`); a table of functional requirements (id, requirement, priority P0/P1/P2, notes); non-functional requirements for speed, growth, security, reliability, usability and accessibility, and regulation.
5. **Design and experience:** principles, key screens and flows, information structure.
6. **Technical outline (keep in an appendix if long):** architecture and integration points, interfaces (endpoints, formats, authentication, limits), data model and migration, security and handling of personal data.
7. **Launch:** soft launch and full launch, support and documentation, pricing approach, success table (metric, target, how measured).
8. **Risks:** probability, impact, mitigation; typical entries are technical debt, adoption, scope growth.
9. **Timeline:** milestone, date, deliverables, success criterion.
10. **Team and budget:** roles (not names), headcount, cost lines.
11. **Appendix:** research data, competitor analysis, diagrams, legal and compliance notes.

Also keep a **document header** (author role, status draft/in review/approved, created and updated dates, reviewers, target release), a **decision log** (decision, date, decided by role, reason) and a **change history** (version, date, change).

## One page

Problem and who has it; solution in 2-3 sentences; why now (up to three reasons); success table (metric, current, target); scope in and out; the user flow as a one-line chain; risks with a mitigation each; timeline by phase; resources; open questions.

## Feature brief

Context (why we consider it); a hypothesis in the form "We believe that [change] for [users] will [outcome]; we will know we are right when [metric moves]; we will know we are wrong when [falsifier]"; the approach in a few lines; size (XS to XL) and confidence; next steps (research, design exploration, technical spike, stakeholder review).

## Epic

Id, theme, period, status (discovery, in progress, complete); problem statement; goals; success metrics; stories (id, title, priority, size, status); dependencies; completion criteria (all top-priority stories done, performance targets met, security review passed, documentation updated).

## Review cycle

| Reviewer function | Checks |
|---|---|
| Engineering | Feasibility, effort, dependencies, operational cost |
| Design | Experience gaps, accessibility, consistency |
| Commercial teams | Market fit, pricing, messaging |
| Support and operations | Impact on tickets, training, runbooks |
| Legal and privacy | Data handling and promises (`/pm:legal-privacy`) |

Then: record trade-offs and scope changes as decisions (`/pm:records`); get sign-off from the named approver; fold the work into planning (`/pm:cadence`); announce to the wider team.

## After launch

Compare actual measures with targets; run feedback sessions; note what worked and what did not; update estimate accuracy; share learnings (`/pm:measure-operate`).

## Writing rules

Lead with the problem; put success measures up front; list out-of-scope items explicitly; use diagrams for flows; keep technical detail in the appendix; version every change.

## How you can tell it worked

- The chosen format matches the size of the work, and no section is padded.
- Out-of-scope items and the success table are present in every format.
- Each reviewing function signed off on its own checks, and trade-offs are in the decision log.
