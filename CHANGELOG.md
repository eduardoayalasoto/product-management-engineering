# Changelog

## 0.1.0

First release.

- Plugin `pm` with 29 skills: `start` (entry point) plus `discovery`, `definition`, `strategy`, `market-research`, `go-to-market`, `analytics`, `cadence`, `risks`, `dependencies`, `stakeholders`, `client-governance`, `quality-launch`, `measure-operate`, `records`, `capacity-changes`, `profile-setup`, `delegation`, `ui-design`, `writing`, `legal-privacy`, `app-lifecycle`, `access-control`, `ai-in-product`, `product-mcp`, `project-management`, `scrum`, `budget`, `work-system-setup`.
- About 360 method files under each skill's `references/`, 44 tested vendor-neutral scripts, 38 templates, and 18 end-to-end flows under `skills/start/references/`.
- `PROVENANCE.md` maps each part to the upstream material it draws on.
- `pm-registry` MCP server (standard library only): `pm_diagnose`, `registry_list`, `registry_add`, `registry_update`, `log_append`, `meetings_scan`, `meetings_read`, `meetings_log`, `progress_read`, `matrix_read`, `weekly_data`. Writes preview by default.
- Agents `pm-operator`, `senior-pm`, `scrum-master`, `tracker-admin`, `docs-curator`, `access-admin` and `template-librarian`, with a handoff package between roles.
- Registers for budget, sprints, impediments and the RACI matrix; MCP tools `budget_summary`, `sprint_metrics`, `raci_check` and `raci_who`.
- `tests/test_scenario.py`: an 8-week feature-launch scenario run end to end with the plugin's own tools.
- Optional `adapters/` for connecting a tracker or documentation tool.
- Spanish translation of every skill under `es/`.
- Project profile in `.pm/profile.json` and `.pm/profile.md`; fictional example in `examples/acme-orders`.
- `scripts/validate.py`, `scripts/scaffold.py`, `scripts/pm_diagnose.py`, and unit tests.
