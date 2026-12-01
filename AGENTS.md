# Using this collection with any agent

This repository is a Claude Code plugin (`pm`), but nothing in it depends on one product.

- **Skills** are folders with a `SKILL.md` (frontmatter `name` and `description`) and optional `references/`, `assets/` and `scripts/`. Any agent that loads `SKILL.md` folders can use `skills/`. Copy the folders you want into that agent's skills directory.
- **Entry point:** `skills/start/SKILL.md`. It resolves the project profile (`.pm/profile.json` and `.pm/profile.md` in the project), diagnoses the stage, and routes to the other skills.
- **MCP server:** `mcp/pm_registry/server.py` speaks MCP over stdio and needs only Python 3.9+. Register it in your agent's MCP configuration with the project folder in the `PM_PROJECT_ROOT` environment variable. It reads and previews changes to the Markdown registers; nothing is written without `confirm: true`.
- **Roles:** `agents/*.md` are role prompts (`senior-pm`, `scrum-master`, `tracker-admin`, `docs-curator`, `access-admin`, `template-librarian`, `pm-operator`) that any agent can adopt.
- **Scripts:** every script under `skills/*/scripts/` is standard-library Python, makes no network calls, and runs with `python -I <script> --help`.

## Rules for contributors and agents working on this repository

1. Keep it vendor-neutral. Vendors may be named only in `adapters/` and `NOTICE.md`.
2. Every `SKILL.md` and every `references/*.md` file ends with a `## How you can tell it worked` section (Spanish: `## Cómo saber que funcionó`).
3. Every file under a skill's `references/` is linked from that skill's `SKILL.md`.
4. Register tables keep their exact column headers; the MCP server parses them (English and Spanish).
5. Run `python -I scripts/validate.py` and `python -I -m unittest discover -s tests` before committing.
6. Nothing sends, publishes or deletes on its own; previews first.
