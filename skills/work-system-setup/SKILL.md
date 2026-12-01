---
name: work-system-setup
description: "Use when a project is about to start sprinting and needs its work system set up, or when the tracker, documentation space, permissions or templates are messy: designing workflow states with entry and exit rules, issue types, required fields, boards, automation and dashboards; structuring a documentation space; defining roles, least-privilege access, contractor onboarding and offboarding; building a templates library; connecting integrations. Tool-agnostic: everything works on plain Markdown files, and any tracker, documentation tool or identity system is an optional adapter described generically."
---

# Work system setup

A team moves faster when the tracker, the documents, the access and the templates are ready before the first sprint. This skill sets them up without depending on any platform: the default is plain Markdown files, and a tool is an adapter on top.

## Roles in the setup

One person can hold several roles.

| Role | Does |
|---|---|
| Tracker expert | Workflow, issue types, fields, board, automation, dashboards |
| Documentation expert | Space structure, naming, links to the tracker |
| Access administrator | Groups, onboarding, offboarding, identity checklist |
| Template author | Templates library, deployed and tested |
| Project lead | Provides the handoff, approves, receives the "system ready" confirmation |

## Flow

1. Receive the handoff (`assets/handoff-package.md`): scope, team, cadence.
2. Access first, so people can work (`references/access-and-permissions.md`).
3. Tracker (`references/tracker-design.md`) and documentation space (`references/documentation-space.md`) in parallel.
4. Templates (`references/templates-library.md`) once both exist.
5. Integrations and a dry run (`references/setup-checklist.md`).
6. Hand over to whoever runs the sprints (`/pm:cadence`).

Before building, lint the design with the scripts in `scripts/` (`references/scripts.md`): workflow, space tree, permission scheme. After the first quarter, audit content and permissions and review templates (`references/doc-content-governance.md`, `references/permission-schemes.md`, `references/template-governance.md`).

Each step ends with a short confirmation, "ready", that names what was done and where.

## Rules

- Files are the source of truth unless the team names a tool as the system of record; never keep two competing copies (`references/adapters.md`).
- Least privilege, groups not individuals, end dates for contractors.
- Never write secrets or personal data in tickets or pages.
- Writes to a shared tool need the user's approval; drafts stay drafts.
- Do not name a vendor in project documents; say "your tracker", "your documentation space".

## References

| File | Use it when |
|---|---|
| `references/setup-checklist.md` | Running the full setup in order, with a dry run |
| `references/tracker-design.md` | Designing states, types, fields, board, automation, dashboards |
| `references/documentation-space.md` | Structuring pages, naming, ownership and links to the tracker |
| `references/access-and-permissions.md` | Roles, groups, onboarding, offboarding, identity checklist, review |
| `references/templates-library.md` | Choosing, deploying and maintaining templates |
| `references/adapters.md` | Mapping each generic operation to a tool, or to plain files |
| `references/workflow-patterns.md` | State machine rules: transitions, conditions, validators, post-actions |
| `references/fields-and-forms.md` | Work item types, fields, forms, links, privacy levels, project creation |
| `references/automation-rules.md` | Trigger, condition, action structure, dynamic values, safety |
| `references/automation-recipes.md` | Ready rule recipes by purpose |
| `references/filter-expressions.md` | Neutral filter syntax, functions, performance, bulk change |
| `references/filter-examples.md` | Filters by question, reports and saved filters |
| `references/boards-and-dashboards.md` | Board columns, limits, dashboard catalog, report starters |
| `references/doc-space-architecture.md` | Space patterns, page tree, labels, linking, archive, scale |
| `references/doc-components.md` | Reusable doc components with plain Markdown fallbacks |
| `references/doc-content-governance.md` | Content health, review cycles, audit |
| `references/template-design-patterns.md` | Placeholders, sections, shared blocks, versioning, catalog |
| `references/template-governance.md` | Template owners, approval, deprecation, usage thresholds |
| `references/user-lifecycle.md` | Onboarding, role templates, offboarding windows, access review |
| `references/permission-schemes.md` | Roles, permission catalog, scheme document, audit rules |
| `references/security-hardening.md` | Sign-in, tokens, audit log, data, devices, apps, schedule |
| `references/admin-operations.md` | Groups, single sign-on, apps, performance, recovery, incidents |
| `references/scripts.md` | Six offline checkers and generators and how to run them |
| `assets/user-story.md`, `assets/bug-report.md`, `assets/spike.md` | Item templates |
| `assets/sprint-planning.md`, `assets/sprint-retrospective.md` | Sprint page templates |
| `assets/technical-design-doc.md`, `assets/api-integration-guide.md` | Technical page templates |
| `assets/meeting-notes.md`, `assets/handoff-package.md` | Meeting and handoff templates |
| `assets/impediment-register.md`, `assets/sprint-register.md` | Living registers for blockers and sprints |
| `assets/epic.md`, `assets/requirements-document.md` | Group-of-stories and requirements templates |
| `assets/decision-record.md`, `assets/runbook.md`, `assets/project-kickoff.md`, `assets/how-to-guide.md`, `assets/status-report.md` | More page templates |
| `assets/samples/` | Sample inputs for the scripts and a permission scheme document |

## Related skills

`/pm:cadence` for sprint planning, daily and retro, `/pm:analytics` for delivery metrics, `/pm:access-control` for product-level access design, `/pm:records` for registers and decisions, `/pm:start` for the charter that feeds the handoff.

## How you can tell it worked

- A sample item moves through every workflow state and a sample impediment is logged and closed without workarounds, or, with a plain-file tracker, the state rules and the impediment register template are in place.
- Every person on the team has the right group, and contractors have end dates.
- The record system is named once, and the first sprint planning needs no further setup.
