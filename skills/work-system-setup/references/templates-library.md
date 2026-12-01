# Templates library

Keep a small set of templates so every item and page starts with the same shape.
Use it when: setting up a project, or a retro shows items arriving incomplete.

## Library

| Template | File | Used by | Stored as |
|---|---|---|---|
| User story | `assets/user-story.md` | Product, team | Item template |
| Bug report | `assets/bug-report.md` | Anyone | Item template |
| Spike | `assets/spike.md` | Team | Item template |
| Sprint planning | `assets/sprint-planning.md` | Sprint facilitator | Page template |
| Sprint retrospective | `assets/sprint-retrospective.md` | Sprint facilitator | Page template |
| Technical design | `assets/technical-design-doc.md` | Technical lead | Page template |
| Integration guide | `assets/api-integration-guide.md` | Technical lead | Page template |
| Meeting notes | `assets/meeting-notes.md` | Facilitator | Page template |
| Handoff package | `assets/handoff-package.md` | Project lead | Page template |
| Impediment register | `assets/impediment-register.md` | Sprint facilitator | One living file |
| Sprint register | `assets/sprint-register.md` | Sprint facilitator | One living file |
| Epic | `assets/epic.md` | Product | Item template |
| Requirements document | `assets/requirements-document.md` | Product | Page template |
| Decision record | `assets/decision-record.md` | Decision owner | Page template |
| Runbook | `assets/runbook.md` | Technical lead | Page template |
| Project kickoff | `assets/project-kickoff.md` | Project lead | Page template |
| How-to guide | `assets/how-to-guide.md` | Anyone | Page template |
| Status report | `assets/status-report.md` | Project lead | Page template |

Design patterns are in `references/template-design-patterns.md`, ownership and lifecycle in `references/template-governance.md`, and `scripts/template_scaffolder.py` creates a new file with the standard header.

## Rules

- Placeholders are `{{PROJECT_NAME}}` and `{{DATE}}`; fill them on creation. Templates keep their `{{PLACEHOLDERS}}` on purpose; the scaffold fills them when copying into a project.
- One owner per template; note version changes in the header.
- Change a template only after a retro or review shows a repeated gap (`/pm:cadence`).
- Items already created are not rewritten when a template changes.
- Fewer fields beat more: remove a field nobody reads.

## Deploying

With a tracker or documentation tool, load each template into the project and test it by creating one item. Without one, copy the files into `templates/` and create new items by copying.

## How you can tell it worked

- Each item type and page type has exactly one template, with an owner.
- A sample item created from each template passes the definition of ready.
- Template changes trace to a retro action.
