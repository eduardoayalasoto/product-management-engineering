# Reusable doc components

A neutral cheat sheet of the building blocks a documentation page needs: navigation, callouts, collapsible sections, status labels, embedded live queries, content reuse, code, anchors and activity lists. Each is given as its purpose, a plain Markdown fallback and the tool feature to look for.

Use it when: you design a page template, a space home or a hub page, or must decide which block fits a need. Page structures are in `references/templates-library.md`.

## Navigation and structure

| Component | Purpose | Markdown fallback | Tips |
|---|---|---|---|
| Table of contents | Linked outline from headings | A "Contents" list of anchors | Limit to three heading levels; add when a page has four or more sections |
| Child-page list | List pages under this one | An index table with link and owner | One level for clean hubs; sort by title or modified date |
| Embed a page | Show another page inline | Link, with a one-line summary | Edits at the source show everywhere; use for headers, footers, disclaimers |
| Page metadata block | Key-value facts (owner, status, version, date) | Front matter or a two-column table | Use identical keys on every page of a type |
| Metadata report | A table gathered from children's metadata blocks | A generated index table | Makes dashboards from ordinary pages |

## Callouts and layout

| Component | Meaning | Fallback |
|---|---|---|
| Info panel | Helpful context | `> **Note:**` |
| Warning panel | Caveat, deprecation, breaking change | `> **Warning:**` |
| Reminder panel | Action or thing to watch | `> **Reminder:**` |
| Tip panel | Recommended approach | `> **Tip:**` |
| Collapsible section | Long or optional detail | `<details>` or a "Details" appendix |
| Status label | A coloured state word | `**Status: In review**` |
| Two columns / cards | Main content plus side facts; overview cards | A two-column table |
| Task list | Actions with owners | `- [ ] action, owner, due date` |
| Date and mention | A real date and a real person | ISO date and a role name |

Use each callout for one meaning on every page. Standardize status words (for example to do, in progress, done; or draft, in review, approved, deprecated) and colours (green done, yellow in progress, red blocked).

## Live content

| Component | Purpose | Fallback |
|---|---|---|
| Item query | Show items matching a filter (`references/filter-examples.md`) with chosen columns | A generated table in the page, with the filter written under it |
| Item chart | Pie, bar or trend from a filter | A small table of counts |
| Roadmap view | Timeline of epics | A dated list (`/pm:strategy`) |
| Chart from a table | Pie, bar, line, area, scatter, time series | Table only |
| Recently updated | Latest changes in the space | "Last reviewed" column in the index |
| Content by label | List pages with a label | An index table maintained by the page owner |

Choose columns deliberately: key, title, state, owner are usually enough.

## Reuse

| Component | Purpose | Rule |
|---|---|---|
| Marked excerpt | Define a canonical block (description, team info, definitions) | One source page per block |
| Excerpt include | Show that block elsewhere | Link back to the source |
| Variables | Placeholders in a template (project name, author, date, status, version, owner, reviewers) | Descriptive names, meaningful defaults, grouped together |

## Code and anchors

| Component | Purpose | Tips |
|---|---|---|
| Code block | Highlighted code, commands, configuration | Name the language; never place secrets in it |
| Anchor | Named jump point inside a long page | Pair with the contents list |

## Selection guide

| Need | Use |
|---|---|
| Page navigation | Table of contents |
| List child pages | Child-page list |
| Reuse content | Embed a page or an excerpt |
| Track status | Status label plus metadata block |
| Project dashboard | Metadata report |
| Hide optional detail | Collapsible section |
| Show tracker data | Item query |
| Visualize data | Chart |
| Document code | Code block |
| Important callouts | Info, warning, reminder, tip |

## Format caution

Tools differ in the body format they accept when a page is created programmatically; some reject informal markup and need their own structured format. Check the target tool's accepted format before generating bodies (`adapters/generic-docs.md`). Plain Markdown with the fallbacks above is always valid in a file-based setup.

## How you can tell it worked

- A page built only from components in this file renders in plain Markdown with nothing lost but live updates.
- Every template uses the same callout and status vocabulary.
- Any embedded query states its filter beside the result, so a reader can re-run it.
