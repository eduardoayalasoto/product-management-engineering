# Documentation space

Give the project one place where documents live, with a predictable structure, naming and owners.
Use it when: a project starts, pages are hard to find, or documents and tracker items disagree.

## Structure

| Section | Holds | Owner |
|---|---|---|
| Overview | Goal, scope, team, roles, links, current status | Project lead |
| Specs | Product specs, technical designs | Spec author |
| Interfaces | Integration and interface guides | Technical lead |
| Meeting notes | One page per meeting, dated | Facilitator |
| Sprints | Planning page and retrospective per sprint | Sprint facilitator |
| Decisions | One entry per decision (`/pm:records`) | Decision owner |
| Reports | Weekly and executive reports | Project lead |
| Archive | Closed material, read only | Project lead |

## Naming

`YYYY-MM-DD-topic` for dated pages (meetings, reports); `sprint-NN-planning`, `sprint-NN-retrospective`; `design-<topic>`; `guide-<integration>`. Lowercase, hyphens, no spaces.

## Ownership

Each page has one owner and a last-reviewed date in the header. Pages with no owner go to the project lead. Review living pages at every milestone.

## Links with the tracker

- Each tracker item links to its spec; each spec lists its items by id.
- Planning and retrospective pages list item ids, never copies of item text.
- Meeting actions carry the tracker id once created.
- The overview shows the current sprint and links to its board.

## Templates

Create pages from the templates in `assets/`; see `references/templates-library.md`.

## Permissions

Read for stakeholders, edit for the team, admin for the project lead only. See `references/access-and-permissions.md`.

## Plain-file version

A `docs/` folder mirroring the sections above, with an index file listing current pages and their owners.

## How you can tell it worked

- A new member finds the current sprint plan, latest decision and latest report in under two minutes.
- Every page shows owner and last-reviewed date.
- Each spec and its items link both ways.
