---
name: start
description: "Entry point of the pm plugin, invoked as /pm:start. Use it when opening the week, asking 'where are we and what is next?', starting a product, preparing a report or launch, or when you are not sure which pm skill applies. It resolves the project profile, reads the registers (risks, dependencies, decisions, plan, meeting notes), diagnoses the product stage and gate, lists the next actions and upcoming risks, and routes to the specialist skills (risks, dependencies, cadence, discovery, definition, stakeholders, client-governance, quality-launch, measure-operate, records, capacity-changes, profile-setup). Default mode is diagnose and propose: nothing is written, sent or published without your approval."
argument-hint: "<optional mode: diagnose | today | setup | planning | daily | review | weekly | retro | handover | risks | dependencies | launch>"
---

# Start: product management entry point

One invocation answers three questions: **where are we, what is next, and what is coming at us**. The skill collection is product-agnostic. What is specific to a project lives in its **profile**, not in the skills.

## How it is invoked

```
/pm:start                  full diagnosis (default mode)
/pm:start today            the PM asks what you want to do today, or proposes up to three items
/pm:start planning         run the weekly planning (hands off to /pm:cadence)
/pm:start risks            review the risk register (hands off to /pm:risks)
/pm:start setup            interview and create the project profile (/pm:profile-setup)
```

**Default mode: diagnose and propose.** Read the real state, deliver the diagnosis and a list of proposed file changes. **Nothing is written, sent or published without the user's approval.** After approval, apply only what was approved.

## First step of every invocation

1. **Resolve the profile.** The project profile lives in `<project>/.pm/profile.json` (paths, stage, milestones, calendar, limits) and `<project>/.pm/profile.md` (project-specific rules). If both are absent, run `/pm:profile-setup` before anything else.
2. **Load it.** Where the profile and a skill differ, **the profile wins**. Its `current_stage`, `milestones` and `calendar` are a starting point, not truth: verify them.
3. **Read registers the preferred way.** If the plugin's MCP server `pm-registry` is available, use its tools:

| Tool | Use |
|---|---|
| `pm_diagnose` | Overdue, due-soon, incomplete rows, missing ceremonies, stale indexes |
| `registry_list` / `registry_add` / `registry_update` | Read and change rows in risks, dependencies, assumptions, changes, decisions |
| `meetings_scan` / `meetings_read` / `meetings_log` | Find, read and log meeting notes |
| `progress_read` / `matrix_read` | Progress boards and deliverables matrix |
| `weekly_data` | Data to draft the weekly report |

   If the server is not available, read the Markdown files named in `paths` directly. If a source cannot be read, say so in the diagnosis and continue with the rest. Never fill gaps from memory.
4. **Follow the requested mode.** With no argument, run `references/diagnostic-mode.md`.

## Skill map

| If the user... | Go to |
|---|---|
| Asks for the diagnosis, "what is next?" | `references/diagnostic-mode.md` (this skill) |
| Asks "what do I do today?" or opens a work session | `references/today-mode.md` (this skill) |
| Asks about the product stage or the criteria to move on | `references/product-lifecycle.md` (this skill) |
| Asks how the AI should behave in this work | `references/ai-collaboration.md` (this skill) |
| Asks for a chained flow of several skills with a defined output | `references/workflows.md` (18 flows, each in `references/workflow-<name>.md`) |
| Explores a problem, validates assumptions, compares strategic options | `/pm:discovery` |
| Defines scope, success, stories, goals, milestones, prioritizes | `/pm:definition` |
| Runs planning, daily, review, weekly, retro or handover | `/pm:cadence` |
| Logs, scores, anticipates or mitigates a risk; pre-mortem | `/pm:risks` |
| Tracks something another team must deliver | `/pm:dependencies` |
| Maps stakeholders, plans communication, drafts the report | `/pm:stakeholders` |
| Deals with client reviews, permissions, hours, tickets, guidelines | `/pm:client-governance` |
| Validates a deliverable, prepares approval or a launch | `/pm:quality-launch` |
| Defines metrics, adoption, or what happens after launch | `/pm:measure-operate` |
| Updates the single source of truth, decision log, work log, versions | `/pm:records` |
| Handles capacity, holidays, assumptions or scope changes | `/pm:capacity-changes` |
| Creates or adjusts a profile | `/pm:profile-setup` |
| Sets or reviews product strategy, vision, business model, pricing, value proposition | `/pm:strategy` |
| Researches users, segments, competitors or market size | `/pm:market-research` |
| Plans positioning, launch, channels, growth, retention | `/pm:go-to-market` |
| Analyzes metrics, cohorts, experiments, or writes a metric spec | `/pm:analytics` |
| Briefs and reviews work delegated to people or AI agents | `/pm:delegation` |
| Needs the skills or messages in another language, or a translation checked | `/pm:localization` |
| Wants the whole piece of work driven and audited: which skills to run, in what order, closed against their criteria | `/pm:orchestration` and the `pm-orchestrator` agent |
| Creates, audits or tidies the product's folders; asks where something goes or how to name it | `/pm:folders` |
| Plans and controls a project end to end: life cycle, gates, charter, RACI, schedule, portfolio, health | `/pm:project-management` |
| Runs Scrum: roles, events, artifacts, estimation, velocity, retro formats, team health | `/pm:scrum` |
| Tracks budget: planned, committed, spent, forecast, variance, earned value | `/pm:budget` |
| Sets up the work system: tracker design, documentation space, access, templates, adapters | `/pm:work-system-setup` |
| Specifies, reviews or audits screens and interface | `/pm:ui-design` |
| Writes reports, PRDs or updates so they read as written by a person | `/pm:writing` |
| Drafts or checks privacy, terms and cookie statements against what the product does | `/pm:legal-privacy` |
| Sets environments, production readiness (data, identity, email) and the product's ongoing lifecycle | `/pm:app-lifecycle` |
| Specifies who can see and do what: roles, permissions, tenant isolation | `/pm:access-control` |
| Adds AI agents inside the product (tools, limits, confirm step, agent card) | `/pm:ai-in-product` |
| Exposes the product to AI agents through an MCP server | `/pm:product-mcp` |
| Wants an end-to-end flow (discover, strategy, PRD, roadmap, sprint, launch, metrics) | `references/workflows.md` (this skill) |
| Wants to see the whole plugin run through a real-world project, phase by phase | `references/scenario-walkthrough.md` (this skill) |

## Rules that never change

1. **Evidence rules.** A status that contradicts the code, the file or the meeting note is only a claim; verify it before repeating it. Every finding carries its evidence level (see `/pm:records`).
2. **Nothing is sent on its own.** Emails, messages, tickets, changes in shared tools and publications stay as drafts for the user.
3. **Interview before inventing.** If a key fact is missing (owner, date, criterion), ask or write `[pending: confirm with <role>]`. Never invent owners, dates or figures.
4. **One register per topic.** Risks, dependencies, assumptions, decisions and changes each have one living document. Before creating a file, look for where the content belongs.
5. **The work log is append-only.** Add entries; do not edit earlier ones.
6. **Cause before impact**, in risks, blockers and reports.
7. **Everything derived is regenerated.** If the plan or a register changes, update the pieces that repeat it (`/pm:records`, propagation).
8. **Profile limits belong to the user.** Writable paths (`limits.writable_paths`), forbidden tools and voice rules are not relaxed unless asked.

## Product scale

Small products (under four weeks, one or two people) can use only the lifecycle, risks, dependencies, decisions and the single source of truth. Medium ones add weekly cadence and stakeholders. Large or client-facing ones use every skill. See `references/product-lifecycle.md`.

## How you can tell it worked

- The diagnosis shows the stage, at most five actions each with a role owner and a date, the reports due and what is approaching, and every line cites its source.
- No date, owner or figure appears without a source or a pending mark.
- Open rows in the risk and dependency registers have an owner, a review date and a mitigation or plan; `pm_diagnose` (or a manual read) reports no incomplete rows.
- A plan change leaves derived pieces and the relevant index updated.
