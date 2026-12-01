# Adapters

The plugin works on plain Markdown files. A tracker, documentation tool or identity system is optional; this file maps each generic operation to either.
Use it when: you connect a tool, or must do an operation and are unsure how it maps.

## Principle

Files are the source of truth unless the team names a tool as the system of record. When a tool is the record, files hold exports and drafts, never a competing copy. Ask once which is the record and write it in the project profile.

## Operation map

| Generic operation | Plain-file way | Tool way |
|---|---|---|
| Create project | Create `tracker/`, `docs/`, `templates/` from `references/setup-checklist.md` | Create a project and a documentation space with the same sections |
| Define workflow | State list in `tracker/README.md` | Configure states and transitions |
| Create item | Copy a template to `tracker/<id>.md` | Create from an item template |
| Create sprint | Add a row to the sprint register | Create a sprint, set dates |
| Move an item | Edit `state` and date in front matter | Transition the item |
| Flag a blocker | Add a row to the impediment register | Set the flag and comment |
| Create page from template | Copy the template to `docs/` | Create a page from a page template |
| Add a user or group | Row in the access register | Provision in the identity system |
| Pull metrics | Count from item and register files | Dashboard or export |

## Adapter note

An adapter is a short description, kept in the profile, of how each row above is done in the user's tool: where, who may do it and what needs approval. Read-only operations may run freely; writes to a shared tool need the user's approval. Never place credentials in files.

## No tool at all

Everything in this plugin still works: states live in front matter, registers are tables, dashboards are computed from files, templates are copies. Revisit when volume makes manual updates the bottleneck.

## Switching tools

Export items to files, map states, keep ids, and note the cut-over date in the decision log (`/pm:records`).

## How you can tell it worked

- The record system is named in one place and nothing is maintained in two.
- Each generic operation has a documented way to perform it.
- With no tool connected, a sprint can still be planned, tracked and reported from files.
