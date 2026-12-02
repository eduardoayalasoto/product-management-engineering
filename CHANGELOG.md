# Changelog

## 0.3.0

- `folders` skill (`/pm:folders`): one folder and naming standard for a product. PARA life cycle at the top (`00-inbox`, `10-projects`, `20-areas`, `30-resources`, `90-archive`), decimal IDs below (`11.04`), folder names that say what the work is, a file naming convention, an `INDEX.md` with owner and review date, and archive rules.
- `scripts/folder_standard.py`: `plan` (previews the tree; creates only with `--apply --confirm`), `audit` (names, depth, duplicate IDs, index coverage, inbox age, stale initiatives) and `next-id`. It never moves, renames or deletes.
- `/pm:start today`: the PM asks what you want to do today or, if you do not know, proposes at most three items from the registers, the run queue and the critical path, and keeps an append-only day log (`.pm/today.md`). The diagnosis now includes the folder audit when an `INDEX.md` exists.
- Spanish translation of both.

## 0.2.1

- Proofreading in `/pm:writing` (`references/proofreading.md`): grammar, logic and flow review with targeted fixes, checked against the declared voice guide and the text's own language; covers `grammar-check` and `proofread` of `pm-skills`.

## 0.2.0

- `orchestration` skill and `pm-orchestrator` agent: your PM and auditor. It keeps a run queue (register kind `queue`), decides which skill to invoke and in what order, closes each item against that skill's own closing criteria, and audits compliance. MCP tools `skill_criteria`, `queue_next` and `audit_queue`; the diagnosis gains a queue section.
- Voice and tone interview in `/pm:writing` for three audiences (internal team, the product, stakeholders), a guide template (`.pm/voice.md`), and a fifth batch in `/pm:profile-setup`.
- `localization` skill, `translator` agent and `scripts/i18n.py` (init, status, tasks, check, stamp, install). A language is a folder `locales/<code>/` with a `runtime.json` the MCP server loads: adding a language needs no code change. Spanish moved to `locales/es` and now covers every skill.
- 18 end-to-end flows (4 more); `COVERAGE.md` maps every item of the `pm-skills` project to this plugin (105 covered, 9 out of scope).
- Validator checks that the version matches the changelog and that counts in the READMEs match the disk; CI workflow.

## 0.1.0 (first release)


- Plugin `pm` with 29 skills: `start` (entry point) plus `discovery`, `definition`, `strategy`, `market-research`, `go-to-market`, `analytics`, `cadence`, `risks`, `dependencies`, `stakeholders`, `client-governance`, `quality-launch`, `measure-operate`, `records`, `capacity-changes`, `profile-setup`, `delegation`, `ui-design`, `writing`, `legal-privacy`, `app-lifecycle`, `access-control`, `ai-in-product`, `product-mcp`, `project-management`, `scrum`, `budget`, `work-system-setup`.
- About 360 method files under each skill's `references/`, 44 tested vendor-neutral scripts, 38 templates, and 18 end-to-end flows under `skills/start/references/`.
- `PROVENANCE.md` maps each part to the upstream material it draws on.
- `pm-registry` MCP server (standard library only): `pm_diagnose`, `registry_list`, `registry_add`, `registry_update`, `log_append`, `meetings_scan`, `meetings_read`, `meetings_log`, `progress_read`, `matrix_read`, `weekly_data`. Writes preview by default.
- Agents `pm-operator`, `senior-pm`, `scrum-master`, `tracker-admin`, `docs-curator`, `access-admin` and `template-librarian`, with a handoff package between roles.
- Registers for budget, sprints, impediments and the RACI matrix; MCP tools `budget_summary`, `sprint_metrics`, `raci_check` and `raci_who`.
- `tests/test_scenario.py`: an 8-week feature-launch scenario run end to end with the plugin's own tools.
- Optional `adapters/` for connecting a tracker or documentation tool.
- Spanish translation of the first 13 skills.
- Project profile in `.pm/profile.json` and `.pm/profile.md`; fictional example in `examples/acme-orders`.
- `scripts/validate.py`, `scripts/scaffold.py`, `scripts/pm_diagnose.py`, and unit tests.
