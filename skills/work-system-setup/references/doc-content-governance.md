# Documentation content governance

How to keep a documentation space healthy after it is built: strategy, article types, quality standards, review cycles, health indicators, a content audit and a documentation roadmap.

Use it when: pages are stale or duplicated, a restructure is planned, or the sponsor asks how good the documentation is. Structure is in `references/doc-space-architecture.md`.

## Documentation strategy

1. Assess what exists and who reads it.
2. Define goals and audiences.
3. Organize taxonomy and structure.
4. Create templates and guidelines (`references/templates-library.md`).
5. Migrate existing content.
6. Train teams.
7. Monitor use and adoption.
8. Report documentation health to the project lead.

## Article types

How-to guides, troubleshooting pages, frequently asked questions, reference documentation, process documentation. Pick one type per page; a page that tries to be two is split.

## Quality standards

- Clear title and a one-line description.
- Headings give structure.
- Updated date visible.
- Owner named.
- Reviewed on schedule.

Content checklist before publishing:

- [ ] Descriptive title
- [ ] Owner or author identified
- [ ] Last-updated date visible
- [ ] Labels applied
- [ ] Links work
- [ ] Formatting consistent
- [ ] No sensitive data

## Review cycles

| Class | Cadence |
|---|---|
| Critical documents (runbooks, policies, access) | Monthly |
| Standard documents | Quarterly |
| Archived documents | Yearly |

Archived content is kept for two years, then reviewed for deletion; keep an audit trail.

## Health indicators

| Indicator | Why it matters |
|---|---|
| Pages not updated recently | Stale guidance misleads |
| Pages without owners | Nobody fixes them |
| Duplicate content | Conflicting truths |
| Broken links | Lost trust |
| Empty spaces | Wasted navigation |
| Orphans (no label, not linked) | Unfindable |

Usage metrics to watch: views per space, most visited pages, search queries, contributor activity, orphaned pages.

## Content audit

Input is an inventory with one row per page: title, last modified, view count, author, labels, word count. Export it from the tool or build it from the `docs/` index.

| Check | Default threshold | Finding |
|---|---|---|
| Freshness | Stale after 90 days, outdated after 180 | Review or archive |
| Engagement | Fewer than 5 views | Merge, improve or archive |
| Organization | No labels | Label or link |
| Size | Over 5,000 words, or under 50 | Split, or expand or merge; ideal range 200 to 3,000 |
| Completeness | Missing owner or labels | Assign |

`scripts/content_audit.py` scores these (freshness 30%, engagement 25%, organization 20%, size balance 15%, completeness 10%) and lists the pages to archive and update (`references/scripts.md`). Run it before any restructure and each quarter.

Turn findings into two lists: an archive list (label, move, add note, fix links) and an update backlog with owners and dates.

## Maintenance routine

- Quarterly content audit.
- Remove duplicates; keep one source and link to it.
- Archive obsolete content on the archive rules.
- Review analytics for unused sections.

## How you can tell it worked

- The audit script runs on the current inventory and every flagged page has an owner and a decision (keep, update, archive).
- No page lacks an owner or a last-reviewed date.
- The last audit date and score are recorded in the space overview.
