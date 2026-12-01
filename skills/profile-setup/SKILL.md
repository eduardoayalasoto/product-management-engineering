---
name: profile-setup
description: "Use when starting the plugin on a new product or project, or when the project profile is missing or out of date. Runs a short interview in five batches (product and stage, team and cadence, client and governance, rules and limits, voice and tone) and creates <project>/.pm/profile.json and <project>/.pm/profile.md, which every other pm skill reads. Can scaffold a folder structure for a new product."
---

# Project profile

A profile is what makes the plugin specific to one product. It lives in the project and has two files:

- **`<project>/.pm/profile.json`**: data the diagnosis reads (paths, stage, milestones, calendar, horizons).
- **`<project>/.pm/profile.md`**: project-specific rules that are read and applied (client governance, voice, folder limits, specific ceremonies, derived pieces to regenerate).

A profile does not repeat the method; it only adjusts or completes it. Where the profile and a skill differ, the profile wins.

## Start mode: create the profile

Short interview, at most four questions per batch. Do not ask what is already in the conversation or in files.

**Batch 1 · Product and stage:** name; who it is for; current stage (`/pm:discovery`, `/pm:definition`); final milestone date and who confirms it; size (small, medium, large).

**Batch 2 · Team and cadence:** areas or roles; ceremony days; tool for tasks and for meeting notes; calendar (holidays, breaks); where progress is reported (`/pm:cadence`).

**Batch 3 · Client and governance:** is there a client or infrastructure owned by someone else? If so, ask the eight questions in `/pm:client-governance`. Contractual deadlines.

**Batch 4 · Rules and limits:** folders where writing is allowed; what is never touched; documentation voice and communication voice; whether people's names are allowed; which documents already exist (plan, registers, indexes) so nothing is duplicated.

**Batch 5 · Voice and tone:** run the voice and tone interview of `/pm:writing`: languages and locale per audience, then the internal team, the product and stakeholders. Record the result in `.pm/voice.md` and the locales in `languages`.

Then:

1. Create `.pm/profile.json` and `.pm/profile.md` from `assets/profile.example.json` and `assets/profile.md`.
2. Propose a folder structure or map the documents that already exist; move nothing without approval. For a new product, `/pm:profile-setup` may scaffold a folder structure with `scripts/scaffold.py`.
3. Seed the registers (risks, dependencies, assumptions, decisions, changes) with what is already known, citing sources; mark what is missing as pending (`/pm:records`).
4. Read the profile back and confirm it parses and the paths resolve.

## `profile.json` fields

| Field | Use |
|---|---|
| `name`, `product` | Identification |
| `current_stage`, `parallel_stages` | Starting point of the diagnosis |
| `anticipation_horizon_days` | Window for "approaching" (default 14) |
| `paths.risks`, `.dependencies`, `.assumptions`, `.changes`, `.decisions` | Living registers, relative to the product root |
| `paths.plan`, `.ssot`, `.hours_log` | Base documents |
| `paths.meetings_dir` | Folder of meeting notes (Markdown or text) |
| `paths.progress_boards` | List of paths of Markdown or CSV tables with a status column |
| `paths.deliverables_matrix` | Markdown or CSV table of deliverables |
| `paths.budget` | Budget register (`/pm:budget`); read by `budget_summary` and the diagnosis |
| `paths.sprints` | Sprint register (capacity, committed, completed); read by `sprint_metrics` |
| `paths.impediments` | Impediment register; the diagnosis flags open ones without escalation |
| `paths.voice` | Voice and tone guide (`/pm:writing`); default `.pm/voice.md` |
| `languages` | `{internal, product, stakeholders}` locale codes, such as `en-US` or `es-MX` |
| `paths.queue` | Run queue of the orchestrator (`/pm:orchestration`); read by `queue_next` and `audit_queue` |
| `orchestration` | `{wip_limit, stale_days}`: items allowed Running at once (default 3) and days before a Running item is flagged stale (default 3) |
| `paths.raci` | RACI matrix and contact directory; read by `raci_check` and `raci_who` |
| `timeline` | `{start, end, currency}`: project dates and currency, used to compare spend with elapsed time |
| `ceremonies.planning_dir`, `.review_dir`, `.index`, `.extra_indexes` | Where ceremonies live and their indexes |
| `ceremonies.planning_day`, `.review_day` | Weekday numbers (0 = Monday) |
| `ceremonies.sprint_weeks` | 1 or 2; the diagnosis expects a planning only in the first week of a sprint and a review only in its last week. Weeks before `timeline.start` are ignored |
| `ceremonies.planning_pattern`, `.review_pattern` | Regular expression with the date group |
| `calendar.holidays` | List of `YYYY-MM-DD` dates |
| `calendar.breaks` | List of `{name, start, end}` |
| `milestones` | List of `{name, date, confirms, done}` |
| `limits.writable_paths` | Where writing is allowed |

Dates are `YYYY-MM-DD`. Paths are relative to the product root. Unknown values are left empty or `null`, never invented.

## How you can tell it worked

- `.pm/profile.json` parses and every path in it either exists or is flagged as to be created.
- `.pm/profile.md` does not repeat what the skills already say.
- Every existing project document is mapped to a register or a folder.
- Nothing was moved or written outside `limits.writable_paths`.
