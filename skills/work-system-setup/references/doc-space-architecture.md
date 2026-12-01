# Documentation space architecture

Patterns for dividing documents into spaces, shaping the page tree, naming, labeling, linking, archiving and permissions, scaled to organization size. Extends `references/documentation-space.md`.

Use it when: you choose how many spaces a project or organization needs, pages cannot be found, or a space is outgrowing its structure. Page building blocks are in `references/doc-components.md`.

## Three ways to split spaces

| Pattern | Layout | Strengths | Weaknesses | Best for |
|---|---|---|---|---|
| By team | One space per team or function | Clear ownership, natural permission edges | Duplicated cross-team content, silos, hard to see a project end to end | Stable teams with clear departments |
| By project | One space per project or product | Everything in one place, easy onboarding, clean archive when done | Team knowledge scattered, space sprawl, unclear home for ongoing work | Project-based organizations, agencies |
| Hybrid | Shared wiki, team standards, product specs, cross-team project spaces, archive | Balances both, shared knowledge has a home, clear archive path | More setup, needs governance, some placement doubt | Growing organizations with several concurrent projects |

## Page tree

- Maximum four levels; three is ideal. Use labels beyond that.
- Standard tree:

```
Space home (purpose, quick links, recent updates)
  Getting started   (onboarding, tool setup, key contacts)
  Projects          (one branch per project: overview, requirements, design, meeting notes)
  Processes         (workflow, release process, on-call runbook)
  References        (decisions, interface docs, glossary)
  Archive           (closed projects, deprecated processes)
```

- `scripts/space_structure_generator.py` proposes a tree, labels and permission suggestions from a team description (`references/scripts.md`).

## Home page

1. Purpose in one paragraph.
2. Five to seven quick links.
3. A recently-updated list for the space.
4. A getting-started link.
5. Space owner and contributors.

## Naming

Clear descriptive titles, no abbreviations; a date for time-bound pages ("2026-Q1 planning"); dated prefix for meetings; one casing style; no characters that break links. The compact file-name form is in `references/documentation-space.md`.

## Label taxonomy

| Category | Examples |
|---|---|
| Content type | meeting-notes, decision, specification, runbook, retrospective |
| Status | draft, in-review, approved, deprecated, archived |
| Team | team-engineering, team-product, team-design |
| Project | project-alpha, project-beta |
| Priority | high-priority, p1, critical |

Rules: lowercase with hyphens; a documented vocabulary; three to five labels per page; audit quarterly and remove unused or inconsistent ones. Combine labels with space queries, for example all pages with label meeting-notes in a space, approved specifications, or decisions modified in the last 30 days.

## Linking

| Situation | Do |
|---|---|
| One source of truth | Link to it |
| Content must show in several places | Embed the whole page |
| Only part of a page is needed elsewhere | Embed a marked excerpt |

Use full titles in links, say why a link matters, make every page reachable from navigation, and end content pages with a related-pages list.

## Archive

Archive when a project closed more than 90 days ago, a process is deprecated, a page was not updated for 12 months, or a newer page replaces it.

1. Add the archived label.
2. Move it to the archive section or a dedicated archive space.
3. Add a note at the top: archived on a date, replaced by a link.
4. Fix incoming links.
5. Do not delete; archived pages hold history.

A dedicated archive space works well: move whole project trees at close, set it read only, review yearly for content that can finally go.

## Permission patterns

| Pattern | Rule | Best for |
|---|---|---|
| Open by default | Everyone reads, members edit, owners administer | Transparency-focused organizations |
| Restricted by default | Named groups only, access by request | Regulated or confidential work |
| Tiered | Public tier (shared wiki), team tier, restricted tier (people, finance, legal) | Most organizations |

Use groups, align them with identity-system groups, audit quarterly, write the model on the home page, and use page-level restrictions sparingly because they break inheritance and are hard to audit (`references/access-and-permissions.md`).

## Scale

| Organization size | Spaces | Pattern | Governance |
|---|---|---|---|
| Under 50 | 3 to 5 | By team | Light |
| 50 to 200 | 10 to 20 | Hybrid | Label taxonomy, quarterly content reviews |
| Over 200 | 20 to 50 or more | Full hybrid | Space owners, content stewards, automated archival, yearly structure review |

## How you can tell it worked

- Each space states its purpose and owner on its home page, and the tree is at most four levels deep.
- A new member finds the current plan, latest decision and onboarding page in two minutes without asking.
- Archived pages carry the label, the date and a link to the replacement.
