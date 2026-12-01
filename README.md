# Product Management Engineering

*Español: [README.es.md](README.es.md)*

> **Languages.** English (`skills/`) is the source. Spanish lives in `locales/es/` and covers every skill. Any other language is a folder in `locales/` and needs no code change: see `/pm:localization`.

A Claude Code plugin (`pm`) that runs product management from idea to operation, for any product, team or client. One command, `/pm:start`, tells you **where the product stands, what is next, and what is coming at you**. Thirty-one skills cover the rest, and an MCP server reads your registers, meetings and boards so the answers rest on files, not on memory.

It is not tied to a company, a tool or a person. Everything specific to a project lives in a small **profile** inside that project.

## What you get

| Skill | Use it to |
|---|---|
| `/pm:start` | Diagnose the stage, list next actions, reports due and what is coming; route to the others |
| `/pm:discovery` | Interviews, opportunity trees, assumptions, strategy options, red team |
| `/pm:definition` | Scope, success criteria, stories, definition of done, milestones, prioritization, outcome roadmap |
| `/pm:cadence` | Planning, daily, review, weekly report with traffic light, retro, handover |
| `/pm:risks` | Risk register, scoring (P × I), early signals, countdown alerts, pre-mortem, escalation |
| `/pm:dependencies` | What other teams owe you: commitments, original date, moves, escalation |
| `/pm:stakeholders` | Power × interest map, interview prep, communication plan, executive report |
| `/pm:client-governance` | Rules imposed by a client or host organization: standards, reviews, hours, access, approvals |
| `/pm:quality-launch` | Intended-versus-implemented audit, QA checklist, approvals, launch gate |
| `/pm:measure-operate` | Guiding metric, adoption, support, incidents, handover to operations |
| `/pm:records` | Single source of truth, living registers, evidence levels, versions, change propagation |
| `/pm:capacity-changes` | Availability and calendar, assumptions, scope change control, contradictions, decision debt |
| `/pm:profile-setup` | Interview that creates the project profile |
| `/pm:strategy` | Vision, strategy, value proposition and value curve, business model and canvases, pricing, situation analysis, strategy session, decision rights |
| `/pm:market-research` | Competitors, segments, personas, journey maps, market sizing, surveys, sentiment, research synthesis, voice of customer |
| `/pm:go-to-market` | Beachhead and ideal customer, positioning, message house, launch plan and metrics, channels, growth loops, activation and retention, battlecards |
| `/pm:analytics` | Metrics dashboards, cohorts, A/B tests, experiment design, SaaS metrics, usage investigations, SQL, metric definitions |
| `/pm:delegation` | Briefing and reviewing work delegated to people or AI agents; project instructions; guardrails for risky actions |
| `/pm:ui-design` | Specifying, reviewing and auditing screens: kit method, controls and content, checklists, hardening |
| `/pm:writing` | Reports, PRDs and updates that read as written by a person: the tells to remove and PM genres |
| `/pm:legal-privacy` | Privacy, terms and cookie statements kept consistent with what the product does (a drafting aid, not legal advice) |
| `/pm:app-lifecycle` | Environments, production readiness for data, identity and email, changes, backups and recovery |
| `/pm:access-control` | Roles, permissions, entitlements, tenant isolation, threat classes, permission docs and tests |
| `/pm:ai-in-product` | AI agents inside a product: the agent card, tool boundary, limits and confirm step |
| `/pm:product-mcp` | Exposing a product to AI agents through a server: tools, anonymous surface, distribution, platform review |
| `/pm:project-management` | Project life cycle with gates and milestones, charter, WBS and critical path, RAID, **RACI and contact matrix**, portfolio KPIs, business case, health reviews, flow forecasting, the PM loop, governance when agents contribute |
| `/pm:scrum` | Scrum theory, roles, every event, artifacts, estimation, velocity forecasting, retro formats, team dynamics and health, product-owner craft |
| `/pm:budget` | Planned, committed, spent and forecast by phase, variance, spend against timeline, simple earned value, budget in the executive report |
| `/pm:work-system-setup` | Tracker workflow and fields, automation rules, filters, boards, documentation space, access and permissions, templates, governance; works on plain files, with optional adapters |
| `/pm:orchestration` | Your PM and auditor: a run queue that decides which skill to invoke, in what order, closes each item against that skill's own closing criteria, and audits compliance |
| `/pm:localization` | Skills and messages in any language: locale folders, glossary, batch translation, checks, install a localized skills folder |

An agent, `pm-operator`, runs the routine end to end. `/pm:start` also carries **18 end-to-end flows** (discover, research users, strategy, write a PRD, plan a roadmap, sprint, plan a launch, set up metrics, pre-mortem and more) that chain these skills with a defined output; see `skills/start/references/workflows.md`.

Each skill keeps its detail in `references/` (about 370 method files, 44 tested scripts and 38 templates: opportunity trees, PRD, OKRs, prioritization, pre-mortem, release gate, retrospectives, end of life, and so on), so only what you need is loaded.

## Install

```bash
claude plugin marketplace add eduardoayalasoto/product-management-engineering
claude plugin install pm@product-management-engineering
```

For a local checkout: `claude plugin marketplace add ./product-management-engineering`.

The MCP server needs Python 3.9+ and nothing else. If `python` is not on your path, change `command` in `.mcp.json` to `python3`.

## Quick start

1. In your product folder, run `/pm:profile-setup` (or `python scripts/scaffold.py "My Product" --dest .` for a fresh folder). It creates `.pm/profile.json` and `.pm/profile.md`.
2. Run `/pm:start`. You get a diagnosis in a fixed format: stage and gate, up to five next actions with owner and date, reports due, what is coming, contradictions and open questions, and the file changes it proposes.
3. Approve what you want applied. Nothing is written, sent or published without your approval.

Try it without setting anything up: `examples/acme-orders` is a fictional project.

```bash
python scripts/pm_diagnose.py --root examples/acme-orders --today 2026-03-04
```

## The `pm-registry` MCP server

Standard library only; speaks MCP over stdio. Root = `PM_PROJECT_ROOT`, the `root` argument, or the current folder.

| Tool | Does | Writes |
|---|---|---|
| `pm_diagnose` | Overdue, coming up, escalations, critical risks, recurring dependencies, milestones, calendar, ceremonies, incomplete rows | no |
| `registry_list` | Rows of the risk, dependency, assumption or change register, with filters | no |
| `registry_add` / `registry_update` | Add a row or change one by id. Score is P × I; changing a dependency's committed date counts a move and keeps the original date | preview, then `confirm: true` |
| `log_append` | Append a dated entry to the decision log or SSOT (earlier entries are never edited) | preview, then `confirm: true` |
| `meetings_scan` / `meetings_read` / `meetings_log` | Find recent notes, read one with an extraction guide, mark it processed | `meetings_log` only, with confirm |
| `progress_read` / `matrix_read` | Summarize progress boards and the deliverables matrix (Markdown or CSV) | no |
| `weekly_data` | Raw facts for the weekly report | no |
| `skill_criteria` / `queue_next` / `audit_queue` | The closing criteria of a skill; the next runnable item of the run queue (dependencies and WIP limit respected); the mechanical audit of the queue and of stage coverage | no |
| `budget_summary` | Budget totals by phase, variance, spend against elapsed time, earned-value indices (CPI, SPI) | no |
| `sprint_metrics` | Velocity, trend, commitment accuracy, commitments above capacity, carry-over | no |
| `raci_check` / `raci_who` | Validate the RACI matrix (one Accountable per row), and answer "whom do I address for this?" | no |

Interpretation (what a meeting means, how to word the report) is the model's job, guided by the skills. The server guarantees structure, citations, no duplicates in the ledger, and no silent writes.

Register headers are matched in English and Spanish.

## Your PM: the orchestrator

`pm-orchestrator` is the entry agent. It runs the diagnosis, builds the **run queue** (`registers/queue.md`: one skill per item, with dependencies), runs or delegates one item at a time within a WIP limit, **closes each item against that skill's own "How you can tell it worked" bullets** with evidence, and finishes with a compliance audit: stale or unclosed items, closed without evidence, skipped without reason, blocked without a named blocker, and the skills the declared stage normally needs that nobody queued. It never sends or publishes anything and never invents owners, dates or figures.

## Voice and tone

`/pm:writing` runs an interview for three audiences: the internal team, the product itself, and stakeholders. The answers are saved as `.pm/voice.md`, and every skill that produces text reads it. `/pm:profile-setup` runs it as its fifth batch.

## Roles, handoffs and a real-world scenario

Six agents cover the roles of a delivery team, all working on plain Markdown files: `senior-pm`, `scrum-master`, `tracker-admin`, `docs-curator`, `access-admin` and `template-librarian`, plus `pm-operator` for the routine. They pass work with a **handoff package** (`/pm:delegation`). The scenario in `skills/start/references/scenario-walkthrough.md` follows an 8-week feature launch through its six phases (initiation, system setup, sprint execution, review and retrospective, mid-project reporting, closure), and `tests/test_scenario.py` runs it with the plugin's own tools: budget, RACI, capacity against points, a blocker escalated and resolved the same day, velocity, the week-4 executive data and the closure numbers.

## Independent of any platform

Everything runs on Markdown files. A tracker, a documentation tool or an identity system is optional: `adapters/` explains how to back the plugin's generic operations with the tool you already use through its own MCP server. The skills never require one.

## Other agents

The skills are plain `SKILL.md` folders, so any agent that reads them can use `skills/`. The MCP server speaks standard MCP over stdio. See `AGENTS.md`.

## The profile

`.pm/profile.json` (paths, stage, milestones, calendar, ceremonies, limits) and `.pm/profile.md` (project rules: client governance, voice, fixed questions, limits). See `skills/profile-setup/assets/profile.example.json`. Where the profile and a skill disagree, the profile wins.

## Principles

1. Evidence over memory. A status that contradicts a file or a note is a claim until checked.
2. Nothing is sent on its own. Emails, tickets and posts stay drafts.
3. Interview before inventing. Missing owners, dates and figures become questions, never guesses.
4. One register per topic. Search before creating a file.
5. The log is append-only.
6. Cause before impact.

## Repository layout

```
.claude-plugin/    plugin.json, marketplace.json
.mcp.json          registers the pm-registry server
skills/            31 skills (English), ~370 reference files, 44 scripts, 38 templates
locales/           one folder per language: translations, runtime.json, glossary (es today)
agents/            pm-orchestrator (your PM and auditor), pm-operator, the six project roles and the translator
adapters/          optional notes for connecting a tracker or documentation tool
mcp/pm_registry/   server.py, core.py
scripts/           validate.py, scaffold.py, pm_diagnose.py
examples/          acme-orders (fictional)
tests/             unit tests
```

## Development

```bash
python -I -m unittest discover -s tests
python -I scripts/validate.py
```

`validate.py` checks frontmatter, the "How you can tell it worked" section in every skill, cross-references, register headers, leaks (personal paths, e-mail addresses, and any names listed in an untracked `scripts/leaks.local.txt`), and that every skill has a Spanish counterpart.

## License

MIT. See [LICENSE](LICENSE), [NOTICE.md](NOTICE.md) and [PROVENANCE.md](PROVENANCE.md) (which part draws on which upstream material).
