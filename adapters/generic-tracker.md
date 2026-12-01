# Generic tracker interface

The tracker operations the plugin assumes, how each is backed by plain files, and what a connector must offer to replace the files. Use it as the template for any tracker adapter.

Use it when: you connect a tracker, write an adapter for one, or need to know whether a skill's step can run with files alone.

## Data model

| Concept | In files | A connector should expose |
|---|---|---|
| Project | Folder `tracker/` with `README.md` (states, types, fields) | Project with key, lead, type |
| Item | `tracker/<ID>.md` with front matter: id, type, state, area, estimate, sprint, owner, flagged, parent, created, updated | Item with the same fields |
| State and transition | State list and allowed moves in `tracker/README.md` | Workflow with named transitions |
| Sprint | A row in the sprint register | Sprint with dates and goal |
| Filter | A saved expression in `tracker/filters.md` (`skills/work-system-setup/references/filter-expressions.md`) | Search by expression |
| Board and dashboard | Generated `dashboard.md` | Board and dashboard objects |
| Rule | A row in `tracker/automation.md` | Automation objects |
| Release version | A row in the release plan | Version with release date |

## Operations

| Generic operation | Plain-file way | Connector needs | Write? |
|---|---|---|---|
| Create project | Create folders from `skills/work-system-setup/references/setup-checklist.md` | Create project | Yes |
| Define workflow | State table in `tracker/README.md` | Edit workflow | Yes |
| List item types and required fields | Read `tracker/README.md` | Metadata for a project and type | No |
| Create item | Copy `assets/user-story.md` or a sibling to `tracker/<ID>.md` | Create item with required fields | Yes |
| Read item | Open the file | Get item | No |
| Edit item | Edit front matter or body | Update fields | Yes |
| Move item | Change `state`, set `updated`, check the entry rule | List transitions, then transition | Yes |
| Flag a blocker | Set `flagged`, add a row to the impediment register | Set flag, comment | Yes |
| Comment | Append a dated line | Add comment | Yes |
| Record effort | Add a line in the item | Add effort record | Yes |
| Link items | Add `blocks`, `relates`, `parent` front matter | Create link of a named type | Yes |
| Create sprint | Add a row to the sprint register | Create sprint | Yes |
| Move item to sprint | Set `sprint` | Update the sprint field | Yes |
| Query | Search front matter with the filter | Search by expression | No |
| Save filter | Add to `tracker/filters.md` | Create shared filter | Yes |
| Create board or dashboard | Section in `tracker/README.md`, generated `dashboard.md` | Create board or dashboard | Yes |
| Create rule | Row in `tracker/automation.md` | Create rule | Yes |
| Bulk change | Loop over a filter result, edit files | Bulk edit with preview | Yes |
| Pull metrics | Count items by state and sprint | Export or report | No |

## Running a write safely

1. Show the user the exact change: operation, target ids, fields and values.
2. Wait for approval.
3. Apply to one item first when many are involved.
4. Read the item back and show the result.
5. Record the change in the item and, for scope changes, in the change register (`/pm:capacity-changes`).

## Fallback when the connector lacks an operation

Many connectors cover item reading and writing but not project creation, sprint management, shared filters, workflow or permission editing, or automation. Say so, give the manual steps from the matching reference in `skills/work-system-setup/references/`, and keep a file note of what was done by hand and when.

## State and field mapping record

Keep a short table in the profile:

| Plugin name | Tool name |
|---|---|
| state: In progress | the tool's matching state |
| field: area | the tool's matching field |
| filter function: open_sprints() | the tool's matching function |

## How you can tell it worked

- A tracker step from any skill can be performed by the file column alone, and by the connector column where one exists.
- Each connector write was shown to the user and approved before it ran.
- The mapping table covers every state, field and filter function used in the saved filters.
